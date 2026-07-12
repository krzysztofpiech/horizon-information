"""Stage 1A author-response code (Task C, reviewer C - Claude).

Lineage: refactored from the frozen provisional spot-check
`reviews/reviewer_1_spot_check/spot_check.py` at commit bd7d633 (same author).
This is the AUTHOR package, not an independent validation implementation.

New relative to bd7d633:
  * rigorous photon-number tail bound from the closed-form generating function
    G(z) = Tr[rho z^{n}] = 2 / sqrt(det[(1-z) sigma + (1+z) I]),
    optimized over z in (1, z_max), z_max = (lam_max+1)/(lam_max-1);
  * certified trace-distance truncation bound via the gentle-measurement lemma;
  * direct truncated-Fock trace-distance optimization over (|c_A/c_B|, phase, aL);
  * direct x-space Klein-Gordon cross-check of the smeared Bogoliubov overlaps
    (independent of the spectral formula and of the complex-power branch);
  * parameter-file-driven execution; absolute AND relative covariance errors.

Units c = L = 1 throughout; `a` denotes the dimensionless aL/c^2.
"""

import numpy as np
from scipy.special import loggamma
from scipy.linalg import expm

# ---------------------------------------------------------------------------
# model constants (overridden by params.json via run_all.py)
NPAR = 6.0
LAM = 0.5


# ------------------------------ Eq. (29) -----------------------------------
def g_packet(l, x0, sign, npar=None):
    npar = NPAR if npar is None else npar
    al = np.abs(l)
    amp = (npar + al) / (2.0 * np.sqrt(al * npar * np.sqrt(2.0 * np.pi)))
    return amp * np.exp(-((l - sign * npar) ** 2) / 4.0) * np.exp(-1j * l * x0)


# ------------------------------ Eq. (30) -----------------------------------
# (w_Ik, u_l), nonzero only for sgn k = sgn l. exp(pi k/2a)*Gamma(1-ik/a)
# overflows separately although the product is bounded; combine in log space.
# Left sector uses the principal branch of log(l/a) (validated independently
# by the x-space check in xspace_overlap below and by the parity identity
# (w_I,-kap, u_-lam) = conj((w_I,kap, u_lam)) documented in DERIVATION_NOTES).
def w_u(k, l, a):
    K = (k / a)[:, None]
    logl = np.log(np.asarray(l, dtype=complex) / a)[None, :]
    expo = np.pi * K / 2.0 + 1j * K * logl + loggamma(1.0 - 1j * K)
    sgn = (np.sign(k)[:, None] + np.sign(l)[None, :])
    return (1j / (4.0 * np.pi)) * sgn * np.exp(expo) \
        / np.sqrt(np.abs(k)[:, None] * np.abs(l)[None, :])


# --------------------- Eqs. (20)-(28), (32)-(35) ---------------------------
def sector_integrals(a, nl=6000, nk=4000, kmax_fac=60.0, lspan=9.0,
                     k_chunk=400, lam=None, npar=None):
    lam = LAM if lam is None else lam
    npar = NPAR if npar is None else npar
    lmax = npar + lspan * np.sqrt(2.0)
    l = np.linspace(lam, lmax, nl)
    kmax = kmax_fac * max(a, 1.0)
    # geometric k-grid: the n_U integrand is peaked at k -> Lambda (weight
    # ~ a/(2 pi k)) and the overlap integrands live at k ~ N; a uniform grid
    # over [Lambda, kmax] under-resolves both at large a (Stage 1A sensitivity
    # audit: dk = 0.5 produced ~5e-3 errors in F and D via n_U). np.trapezoid
    # integrates on the non-uniform grid directly.
    k = np.geomspace(lam, kmax, nk)

    gB = g_packet(l, 1.0 / a, +1, npar)
    gA = g_packet(-l, -1.0 / a, -1, npar)
    NB = 1.0 / np.sqrt(np.trapezoid(np.abs(gB) ** 2, l))
    NA = 1.0 / np.sqrt(np.trapezoid(np.abs(gA) ** 2, l))

    exf = np.exp(-np.pi * np.abs(k) / a)
    A_k = np.empty(nk, dtype=complex); As_k = np.empty(nk, dtype=complex)
    B_k = np.empty(nk, dtype=complex); Bs_k = np.empty(nk, dtype=complex)
    for i0 in range(0, nk, k_chunk):
        sl = slice(i0, min(i0 + k_chunk, nk))
        WU_R = w_u(k[sl], l, a)
        WU_L = w_u(-k[sl], -l, a)
        A_k[sl] = NB * np.trapezoid(gB[None, :] * WU_R, l, axis=1)
        As_k[sl] = NB * np.trapezoid(np.conj(gB)[None, :] * WU_R, l, axis=1) * exf[sl]
        B_k[sl] = NA * np.trapezoid(gA[None, :] * WU_L, l, axis=1)
        Bs_k[sl] = NA * np.trapezoid(np.conj(gA)[None, :] * WU_L, l, axis=1) * exf[sl]

    sh2 = 1.0 / np.expm1(np.minimum(2.0 * np.pi * np.abs(k) / a, 700.0))
    return dict(
        I_B=np.trapezoid(np.abs(A_k) ** 2, k),
        J_B=np.trapezoid(np.conj(A_k) * As_k, k),
        U_B=np.trapezoid(sh2 * np.abs(A_k) ** 2, k),
        I_A=np.trapezoid(np.abs(B_k) ** 2, k),
        J_A=np.trapezoid(np.conj(B_k) * Bs_k, k),
        U_A=np.trapezoid(sh2 * np.abs(B_k) ** 2, k),
    )


def overlaps_from_sectors(S, cA=1.0, cB=1.0):
    norm2 = np.abs(cA) ** 2 * S["I_A"] + np.abs(cB) ** 2 * S["I_B"]
    n = np.sqrt(norm2)
    return (np.conj(cA) * S["I_A"] / n, np.conj(cA) * S["J_A"] / n,
            np.conj(cB) * S["I_B"] / n, np.conj(cB) * S["J_B"] / n,
            (np.abs(cA) ** 2 * S["U_A"] + np.abs(cB) ** 2 * S["U_B"]) / norm2)


# --------------------------- Eqs. (13)-(17) --------------------------------
def covariance_pair(al, alp, be, bep, nU, s):
    base = (1.0 + 2.0 * nU) * np.eye(2)
    loc11 = np.abs(be + np.conj(bep)) ** 2 + np.abs(al + np.conj(alp)) ** 2
    loc22 = np.abs(be - np.conj(bep)) ** 2 + np.abs(al - np.conj(alp)) ** 2
    loc12 = 2.0 * np.imag(be * bep + al * alp)
    loc = np.array([[loc11, loc12], [loc12, loc22]])
    x11 = -np.real((be + np.conj(bep)) * (al + np.conj(alp)))
    x22 = np.real((be - np.conj(bep)) * (al - np.conj(alp)))
    x12 = -np.imag(be * al + bep * alp)
    cross = np.array([[x11, x12], [x12, x22]])
    sig = base + 2.0 * np.sinh(s) ** 2 * loc + 2.0 * np.sinh(2.0 * s) * cross
    sig_s = base + 2.0 * np.sinh(s) ** 2 * loc
    return sig, sig_s


def fidelity(sig, sig_s):
    Delta = np.linalg.det(sig + sig_s)
    delta = (np.linalg.det(sig) - 1.0) * (np.linalg.det(sig_s) - 1.0)
    return 2.0 / (np.sqrt(Delta + delta) - np.sqrt(delta))


# ------------------- Gaussian QCB (Pirandola-Lloyd 2008) -------------------
def _Gs(nu, t):
    return 2.0 ** t / ((nu + 1.0) ** t - (nu - 1.0) ** t)


def _Lams(nu, t):
    return ((nu + 1.0) ** t + (nu - 1.0) ** t) / ((nu + 1.0) ** t - (nu - 1.0) ** t)


def _williamson_1mode(sig):
    nu = np.sqrt(np.linalg.det(sig))
    evals, V = np.linalg.eigh(sig / nu)
    if np.linalg.det(V) < 0:
        V[:, 0] = -V[:, 0]
    return nu, evals, V


def qcb(sig1, sig2, ngrid=2001):
    nu1, ev1, V1 = _williamson_1mode(sig1)
    nu2, ev2, V2 = _williamson_1mode(sig2)
    ts = np.linspace(1e-4, 1.0 - 1e-4, ngrid)
    vals = np.empty_like(ts)
    for i, t in enumerate(ts):
        Vt1 = V1 @ np.diag(_Lams(nu1, t) * ev1) @ V1.T
        Vt2 = V2 @ np.diag(_Lams(nu2, 1.0 - t) * ev2) @ V2.T
        vals[i] = 2.0 * _Gs(nu1, t) * _Gs(nu2, 1.0 - t) / np.sqrt(np.linalg.det(Vt1 + Vt2))
    i0 = int(np.argmin(vals))
    return vals[i0], ts[i0]


# --------------------- truncated-Fock state construction -------------------
def gaussian_rho_fock(sig, nmax):
    """Zero-mean one-mode Gaussian state, covariance sig (sigma_vac = I),
    on Fock space truncated at nmax. Convention validated in tests.py to
    machine precision on covariance reproduction."""
    nu, evals, V = _williamson_1mode(sig)
    r = 0.5 * np.log(evals[1])
    theta = np.arctan2(V[1, 0], V[0, 0])
    dim = nmax + 1
    nvec = np.arange(dim)
    nbar = (nu - 1.0) / 2.0
    logp = nvec * np.log(nbar / (nbar + 1.0) + 1e-300) - np.log(nbar + 1.0)
    rho = np.diag(np.exp(logp))
    adag = np.diag(np.sqrt(nvec[1:]), -1)
    aop = adag.T
    S = expm(0.5 * r * (aop @ aop - adag @ adag))
    rho = S @ rho @ S.T
    ph = np.exp(1j * theta * nvec)
    return ph[:, None] * rho * np.conj(ph)[None, :]


def covariance_check(rho):
    dim = rho.shape[0]
    nvec = np.arange(dim)
    adag = np.diag(np.sqrt(nvec[1:]), -1)
    aop = adag.T
    x = (aop + adag) / np.sqrt(2.0)
    p = (aop - adag) / (1j * np.sqrt(2.0))
    cv = lambda A, B: np.real(np.trace(rho @ (A @ B + B @ A)))
    return np.array([[cv(x, x), cv(x, p)], [cv(p, x), cv(p, p)]])


# ------------------- rigorous tail and truncation bounds -------------------
def number_gf(sig, z):
    """G(z) = Tr[rho z^{n}] for a zero-mean one-mode Gaussian state.
    Derivation in DERIVATION_NOTES.md; valid for 0 <= z < z_max(sig)."""
    M = (1.0 - z) * sig + (1.0 + z) * np.eye(2)
    return 2.0 / np.sqrt(np.linalg.det(M))


def tail_bound(sig, nmax, nz=4000):
    """Rigorous bound on P(n > nmax) = Tr[(1-P) rho]:
    P(n > nmax) <= z^{-(nmax+1)} G(z) for any 1 < z < z_max,
    z_max = (lam_max + 1)/(lam_max - 1), lam_max = largest eigenvalue of sig.
    Returns the bound optimized over z."""
    lam_max = np.linalg.eigvalsh(sig)[-1]
    z_max = (lam_max + 1.0) / (lam_max - 1.0)
    zs = 1.0 + (z_max - 1.0) * np.linspace(1e-4, 1.0 - 1e-4, nz)
    vals = np.array([number_gf(sig, z) / z ** (nmax + 1) for z in zs])
    return float(np.min(vals))


def certified_D(sig1, sig2, nmax):
    """Truncated-Fock trace distance with a rigorous two-sided error bound.

    Gentle-measurement lemma (Winter 1999; Wilde, Quantum Information Theory,
    2nd ed., Lemma 9.4.2): ||rho - P rho P||_1 <= 2 sqrt(eps),
    eps = Tr[(1-P) rho]. Hence
    |D(rho1, rho2) - D(P rho1 P, P rho2 P)| <= sqrt(eps1) + sqrt(eps2),
    with eps_i bounded rigorously by tail_bound()."""
    r1 = gaussian_rho_fock(sig1, nmax)
    r2 = gaussian_rho_fock(sig2, nmax)
    ev = np.linalg.eigvalsh(r1 - r2)
    D = 0.5 * float(np.sum(np.abs(ev)))
    e1 = tail_bound(sig1, nmax)
    e2 = tail_bound(sig2, nmax)
    err = float(np.sqrt(e1) + np.sqrt(e2))
    return dict(D=D, err_bound=err, eps1=e1, eps2=e2,
                trace1=float(np.real(np.trace(r1))),
                trace2=float(np.real(np.trace(r2))))


# ------------------ direct x-space Klein-Gordon cross-check ----------------
def xspace_overlap(kap, a, sector, u_min=-15.0, u_max=9.0, du=0.001,
                   u_match=-3.5, nl=6000, lam=None, npar=None,
                   window_frac=0.10):
    """(w_Ik, phi) evaluated directly as the t=0 Klein-Gordon integral over
    region I (x > 0), independently of the spectral formula Eq. (30) and of
    any complex-power branch choice.

    sector='B': k = +kap against phi_B (Bob, right-movers, centred at +1/a).
    sector='A': k = -kap against phi_A (Alice, left-movers, centred at -1/a).

    In u = ln(a x) the integrand tends, as u -> -inf, to a pure oscillation
    C exp(-i k_sgn u / a) of constant amplitude (the horizon end), which is
    handled analytically by Abel summation:
        int_{-inf}^{u1} C e^{-i k u/a} du = C e^{-i k u1/a} (i a / k_sgn).
    Below u1 = u_match only the remainder (which decays like x) is integrated
    numerically; above u1 the full integrand is integrated with a cosine taper
    over the outer window_frac of the upper end (where the packet has decayed
    and only cutoff-induced oscillatory tails remain)."""
    lam = LAM if lam is None else lam
    npar = NPAR if npar is None else npar
    nu_pts = int(round((u_max - u_min) / du)) + 1
    u = np.linspace(u_min, u_max, nu_pts)
    x = np.exp(u) / a

    lmax = npar + 9.0 * np.sqrt(2.0)
    l = np.linspace(lam, lmax, nl)
    if sector == "B":
        g = g_packet(l, 1.0 / a, +1, npar)
        lsgn = l
        ksgn = kap
    else:
        g = g_packet(-l, -1.0 / a, -1, npar)
        lsgn = -l
        ksgn = -kap
    Nrm = 1.0 / np.sqrt(np.trapezoid(np.abs(g) ** 2, l))
    pref = g / np.sqrt(4.0 * np.pi * np.abs(lsgn))
    pref_d = -1j * np.abs(lsgn) * pref
    phi = np.empty(nu_pts, dtype=complex)
    dphi = np.empty(nu_pts, dtype=complex)
    for i0 in range(0, nu_pts, 2000):
        sl = slice(i0, min(i0 + 2000, nu_pts))
        phase = np.exp(1j * np.outer(x[sl], lsgn))
        phi[sl] = Nrm * np.trapezoid(phase * pref[None, :], l, axis=1)
        dphi[sl] = Nrm * np.trapezoid(phase * pref_d[None, :], l, axis=1)
    phi0 = Nrm * np.trapezoid(pref, l)          # phi(x=0)
    # f(u) = x * integrand = i conj(w) [x dphi - i (kap/a) phi]
    wbar = np.exp(-1j * ksgn * u / a) / np.sqrt(4.0 * np.pi * kap)
    f = 1j * wbar * (x * dphi - 1j * (kap / a) * phi)
    # asymptotic pure oscillation at the horizon end
    C = (kap / a) * phi0 / np.sqrt(4.0 * np.pi * kap)
    osc = C * np.exp(-1j * ksgn * u / a)
    m1 = np.searchsorted(u, u_match)
    # (i) analytic Abel tail below u_match
    abel = C * np.exp(-1j * ksgn * u[m1] / a) * (1j * a / ksgn)
    # (ii) decaying remainder on [u_min, u_match]
    rem = np.trapezoid((f - osc)[: m1 + 1], u[: m1 + 1])
    # (iii) full integrand on [u_match, u_max] with upper cosine taper
    taper = np.ones(nu_pts - m1)
    mw = int(window_frac * (nu_pts - m1))
    taper[-mw:] = 0.5 * (1.0 + np.cos(np.pi * np.arange(mw) / mw))
    main = np.trapezoid(f[m1:] * taper, u[m1:])
    return abel + rem + main


def spectral_overlap(kap, a, sector, nl=20000, lam=None, npar=None):
    """Same quantity via the spectral formula (Eqs. 30, 32/34) for comparison."""
    lam = LAM if lam is None else lam
    npar = NPAR if npar is None else npar
    lmax = npar + 9.0 * np.sqrt(2.0)
    l = np.linspace(lam, lmax, nl)
    if sector == "B":
        g = g_packet(l, 1.0 / a, +1, npar)
        WU = w_u(np.array([kap]), l, a)
    else:
        g = g_packet(-l, -1.0 / a, -1, npar)
        WU = w_u(np.array([-kap]), -l, a)
    Nrm = 1.0 / np.sqrt(np.trapezoid(np.abs(g) ** 2, l))
    return Nrm * np.trapezoid(g * WU[0], l)
