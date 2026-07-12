"""Reviewer 1 spot-check of Michalski & Dragan, PRA 114, 012420 (2026), arXiv:2512.24424v2.

Independent implementation of Eqs. (13)-(35) in units c = L = 1, with parameters
N = 6, Lambda = 1/2 as in the paper's figures. On top of the paper's fidelity
pipeline this script computes what the paper does not:

  * the Gaussian quantum Chernoff bound (Pirandola & Lloyd, PRA 78, 012331 (2008)),
  * the exact trace distance / Helstrom error via truncated-Fock diagonalization,
  * a two-parameter reweighting of the detector mode of Eq. (23), testing whether
    the paper's equal-weight ansatz is optimal within its own two-sector family.

This is a *reviewer spot-check*, not the project's independent replication
(roadmap Stage 2). Branch conventions of Eq. (30) for the left-moving sector use
the principal logarithm; agreement with the paper's Fig. 4 validates the choice.
"""

import json
import numpy as np
from scipy.special import gamma as cgamma

# ----------------------------------------------------------------------------
# Model parameters (units c = L = 1)
NPAR = 6.0          # central frequency N (paper: N = 6)
LAM = 0.5           # infrared cutoff Lambda = c/(2L)

# ----------------------------------------------------------------------------
# Eq. (29): (u_l, phi_pm(x - x0)) for l in the chosen sector, L = 1
def g_packet(l, x0, sign):
    """sign=+1 for phi_+ (Bob, right-movers l>0), sign=-1 for phi_- (Alice, left-movers l<0).
    Returns (u_l, phi_pm(x-x0)) per Eq. (29)."""
    al = np.abs(l)
    amp = (NPAR + al) / (2.0 * np.sqrt(al * NPAR * np.sqrt(2.0 * np.pi)))
    return amp * np.exp(-((l - sign * NPAR) ** 2) / 4.0) * np.exp(-1j * l * x0)


# Eq. (30) with principal branch of (l/a)^{ik/a}; nonzero only for sgn k = sgn l.
# The prefactor exp(pi k / 2a) * Gamma(1 - ik/a) overflows for |k|/a >> 1 although
# the product is bounded (~ sqrt(2 pi k / a)); combine all exponents in log space.
def w_u(k, l, a):
    """(w_Ik, u_l) for arrays k (column) and l (row) of equal sign."""
    from scipy.special import loggamma
    K = (k / a)[:, None]
    logl = np.log(np.asarray(l, dtype=complex) / a)[None, :]   # principal branch
    expo = np.pi * K / 2.0 + 1j * K * logl + loggamma(1.0 - 1j * K)
    sgn = (np.sign(k)[:, None] + np.sign(l)[None, :])  # 2 or 0
    return (1j / (4.0 * np.pi)) * sgn * np.exp(expo) \
        / np.sqrt(np.abs(k)[:, None] * np.abs(l)[None, :])


def sector_integrals(a, nl=6000, nk=4000, kmax_fac=60.0, lspan=9.0):
    """Compute, for acceleration parameter a = aL/c^2, the sector data needed for
    Eqs. (24)-(28) and the reweighted detector family.

    Right sector (Bob):  l, k > LAM.   Left sector (Alice): l, k < -LAM.
    Returns dict with I_A, I_B, J_A, J_B, U_A, U_B (see report note):
      I_B = int |A(k)|^2 dk,  A(k) = (w_Ik, phi_B)/1  (Eq. 32, with N_B included)
      J_B = int A(k)^* (w_Ik, phi_B^*) dk             (per Eqs. 25, 33)
      U_B = int sinh^2 r_{|k|/a} |A(k)|^2 dk          (per Eq. 28)
    and analogously for Alice via Eqs. (34)-(35)."""
    # --- common grids (use positive variables lam = |l|, kap = |k|)
    lmax = NPAR + lspan * np.sqrt(2.0)
    l = np.linspace(LAM, lmax, nl)
    kmax = kmax_fac * max(a, 1.0)
    k = np.linspace(LAM, kmax, nk)

    # --- normalizations N_A = N_B (Eqs. 20-21); |g| identical for the two sectors
    gB = g_packet(l, 1.0 / a, +1)            # Bob at x0 = +1/a, right-movers
    gA = g_packet(-l, -1.0 / a, -1)          # Alice at x0 = -1/a, left-movers; l -> -lam
    nrmB = np.trapezoid(np.abs(gB) ** 2, l)
    nrmA = np.trapezoid(np.abs(gA) ** 2, l)
    NB = 1.0 / np.sqrt(nrmB)
    NA = 1.0 / np.sqrt(nrmA)

    # --- Eq. (32)-(35): overlap functions of k (chunked in k to bound memory)
    exf = np.exp(-np.pi * np.abs(k) / a)      # Eq. (31) factor
    A_k = np.empty(nk, dtype=complex)
    Astar_k = np.empty(nk, dtype=complex)
    B_k = np.empty(nk, dtype=complex)
    Bstar_k = np.empty(nk, dtype=complex)
    for i0 in range(0, nk, 400):
        sl = slice(i0, min(i0 + 400, nk))
        WU_R = w_u(k[sl], l, a)               # right sector, (w_Ik, u_l), k,l > 0
        WU_L = w_u(-k[sl], -l, a)             # left sector, (w_I,-kap, u_-lam)
        A_k[sl] = NB * np.trapezoid(gB[None, :] * WU_R, l, axis=1)
        Astar_k[sl] = NB * np.trapezoid(np.conj(gB)[None, :] * WU_R, l, axis=1) * exf[sl]
        B_k[sl] = NA * np.trapezoid(gA[None, :] * WU_L, l, axis=1)
        Bstar_k[sl] = NA * np.trapezoid(np.conj(gA)[None, :] * WU_L, l, axis=1) * exf[sl]

    sh2 = 1.0 / np.expm1(np.minimum(2.0 * np.pi * np.abs(k) / a, 700.0))  # sinh^2 r_{|k|/a}

    out = dict(
        I_B=np.trapezoid(np.abs(A_k) ** 2, k),
        J_B=np.trapezoid(np.conj(A_k) * Astar_k, k),
        U_B=np.trapezoid(sh2 * np.abs(A_k) ** 2, k),
        I_A=np.trapezoid(np.abs(B_k) ** 2, k),
        J_A=np.trapezoid(np.conj(B_k) * Bstar_k, k),
        U_A=np.trapezoid(sh2 * np.abs(B_k) ** 2, k),
    )
    return out


def overlaps_from_sectors(S, cA=1.0, cB=1.0):
    """Detector mode psi_R ~ cA * (Alice-sector projection) + cB * (Bob-sector projection).
    cA = cB = 1 reproduces the paper's Eq. (23). Returns alpha, alpha', beta, beta', n_U."""
    norm2 = np.abs(cA) ** 2 * S["I_A"] + np.abs(cB) ** 2 * S["I_B"]
    n = np.sqrt(norm2)
    al = np.conj(cA) * S["I_A"] / n
    alp = np.conj(cA) * S["J_A"] / n
    be = np.conj(cB) * S["I_B"] / n
    bep = np.conj(cB) * S["J_B"] / n
    nU = (np.abs(cA) ** 2 * S["U_A"] + np.abs(cB) ** 2 * S["U_B"]) / norm2
    return al, alp, be, bep, nU


def covariance_pair(al, alp, be, bep, nU, s):
    """Eqs. (13)-(14)."""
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
    """Eq. (15), squared-overlap convention."""
    Delta = np.linalg.det(sig + sig_s)
    delta = (np.linalg.det(sig) - 1.0) * (np.linalg.det(sig_s) - 1.0)
    return 2.0 / (np.sqrt(Delta + delta) - np.sqrt(delta))


# ----------------------------------------------------------------------------
# Gaussian quantum Chernoff bound (Pirandola & Lloyd 2008), zero mean, one mode,
# vacuum convention sigma_vac = 1.
def _Gs(nu, t):
    return 2.0 ** t / ((nu + 1.0) ** t - (nu - 1.0) ** t)


def _Lams(nu, t):
    return ((nu + 1.0) ** t + (nu - 1.0) ** t) / ((nu + 1.0) ** t - (nu - 1.0) ** t)


def _williamson_1mode(sig):
    nu = np.sqrt(np.linalg.det(sig))
    evals, V = np.linalg.eigh(sig / nu)     # evals = e^{-2r}, e^{2r}
    if np.linalg.det(V) < 0:
        V[:, 0] = -V[:, 0]
    return nu, evals, V


def qcb(sig1, sig2, ngrid=2001):
    """Return min_t Tr[rho1^t rho2^{1-t}] and argmin t."""
    nu1, ev1, V1 = _williamson_1mode(sig1)
    nu2, ev2, V2 = _williamson_1mode(sig2)
    ts = np.linspace(1e-4, 1.0 - 1e-4, ngrid)
    vals = np.empty_like(ts)
    for i, t in enumerate(ts):
        Vt1 = V1 @ np.diag(_Lams(nu1, t) * ev1) @ V1.T
        Vt2 = V2 @ np.diag(_Lams(nu2, 1.0 - t) * ev2) @ V2.T
        Qt = 2.0 * _Gs(nu1, t) * _Gs(nu2, 1.0 - t) / np.sqrt(np.linalg.det(Vt1 + Vt2))
        vals[i] = Qt
    i0 = np.argmin(vals)
    return vals[i0], ts[i0]


# ----------------------------------------------------------------------------
# Exact trace distance via truncated Fock construction.
def gaussian_rho_fock(sig, nmax):
    """Zero-mean one-mode Gaussian state with covariance sig (sigma_vac = 1),
    as a density matrix on Fock space truncated at nmax."""
    from scipy.linalg import expm
    nu, evals, V = _williamson_1mode(sig)
    # V = R(theta); sig = nu * R diag(e^{-2r}, e^{2r}) R^T with evals ascending
    r = 0.5 * np.log(evals[1])              # e^{2r} = largest eval of sig/nu
    theta = np.arctan2(V[1, 0], V[0, 0])    # angle of the squeezed (e^{-2r}) axis
    dim = nmax + 1
    nvec = np.arange(dim)
    # thermal state, nu = 2 nbar + 1
    nbar = (nu - 1.0) / 2.0
    logp = nvec * np.log(nbar / (nbar + 1.0) + 1e-300) - np.log(nbar + 1.0)
    p = np.exp(logp)
    rho = np.diag(p)
    # squeeze along rotated axes: rho -> R(theta) S(r) rho S(r)^dag R(theta)^dag
    adag = np.diag(np.sqrt(nvec[1:]), -1)
    aop = adag.T
    K = 0.5 * r * (aop @ aop - adag @ adag)   # real matrix
    S = expm(K)
    rho = S @ rho @ S.T
    ph = np.exp(1j * theta * nvec)          # e^{i th n} rho e^{-i th n}; convention
    rho = (ph[:, None] * rho * np.conj(ph)[None, :])  # validated in covariance_check
    return rho


def covariance_check(rho):
    """Return covariance matrix of a Fock-basis rho for validation."""
    dim = rho.shape[0]
    nvec = np.arange(dim)
    adag = np.diag(np.sqrt(nvec[1:]), -1)
    aop = adag.T
    x = (aop + adag) / np.sqrt(2.0)
    pq = (aop - adag) / (1j * np.sqrt(2.0))
    def cv(A, B):
        return np.real(np.trace(rho @ (A @ B + B @ A)))
    return np.array([[cv(x, x), cv(x, pq)], [cv(pq, x), cv(pq, pq)]])


def exact_trace_distance(sig1, sig2, nmax):
    r1 = gaussian_rho_fock(sig1, nmax)
    r2 = gaussian_rho_fock(sig2, nmax)
    t1, t2 = np.real(np.trace(r1)), np.real(np.trace(r2))
    ev = np.linalg.eigvalsh(r1 - r2)
    D = 0.5 * np.sum(np.abs(ev))
    return D, 1.0 - min(t1, t2)   # trace distance, worst truncation deficit


# ----------------------------------------------------------------------------
if __name__ == "__main__":
    results = {}

    # ---- 1. Fidelity curves vs aL (compare with paper Fig. 4) and n_U (Fig. 5)
    aL_grid = np.array([0.1, 0.2, 0.5, 1.0, 2.0, 3.0, 5.0, 8.0, 12.0, 18.0,
                        25.0, 35.0, 50.0, 70.0, 100.0])
    fid = {s: [] for s in (1.0, 2.0, 3.0)}
    nU_curve = []
    sector_cache = {}
    for a in aL_grid:
        S = sector_integrals(a)
        sector_cache[a] = S
        al, alp, be, bep, nU = overlaps_from_sectors(S)
        nU_curve.append(nU)
        for s in fid:
            sig, sig_s = covariance_pair(al, alp, be, bep, nU, s)
            fid[s].append(fidelity(sig, sig_s))
    results["aL_grid"] = aL_grid.tolist()
    results["fidelity"] = {str(s): list(map(float, v)) for s, v in fid.items()}
    results["nU"] = list(map(float, nU_curve))

    # ---- 2. locate the s=3 sweet spot on a finer grid
    f3 = np.array(fid[3.0])
    i_min = int(np.argmin(f3))
    a_lo, a_hi = aL_grid[max(i_min - 1, 0)], aL_grid[min(i_min + 1, len(aL_grid) - 1)]
    fine = np.linspace(a_lo, a_hi, 9)
    best = (None, 2.0)
    for a in fine:
        S = sector_cache.get(a) or sector_integrals(a)
        sector_cache[a] = S
        al, alp, be, bep, nU = overlaps_from_sectors(S)
        sig, sig_s = covariance_pair(al, alp, be, bep, nU, 3.0)
        F = fidelity(sig, sig_s)
        if F < best[1]:
            best = (a, F)
    a_star, F_star = best
    results["sweet_spot"] = dict(aL=float(a_star), F=float(F_star),
                                 Fminus=float(0.5 * (1 - np.sqrt(1 - F_star))),
                                 Fplus=float(0.5 * np.sqrt(F_star)))

    # ---- 3. QCB and exact trace distance at the sweet spot (source ansatz)
    S = sector_cache[a_star]
    al, alp, be, bep, nU = overlaps_from_sectors(S)
    sig, sig_s = covariance_pair(al, alp, be, bep, nU, 3.0)
    Q, targ = qcb(sig, sig_s)
    results["sweet_spot"]["overlaps"] = dict(
        alpha=[float(np.real(al)), float(np.imag(al))],
        alpha_p=[float(np.real(alp)), float(np.imag(alp))],
        beta=[float(np.real(be)), float(np.imag(be))],
        beta_p=[float(np.real(bep)), float(np.imag(bep))],
        nU=float(nU))
    results["sweet_spot"]["qcb"] = dict(Q=float(Q), t=float(targ), p_upper=float(Q / 2))

    nmax = 1400
    D, tr_def = exact_trace_distance(sig, sig_s, nmax)
    # convergence check at a lower cutoff
    D_lo, _ = exact_trace_distance(sig, sig_s, nmax - 400)
    p_exact = 0.5 * (1.0 - D)
    results["sweet_spot"]["exact"] = dict(
        nmax=nmax, trace_distance=float(D), D_convergence=float(abs(D - D_lo)),
        truncation_deficit=float(tr_def), p_helstrom=float(p_exact))
    # covariance validation of the Fock construction
    cv = covariance_check(gaussian_rho_fock(sig, 600))
    results["sweet_spot"]["fock_cov_err"] = float(np.max(np.abs(cv - sig)))

    # ---- 4. two-sector reweighting of Eq. (23): is equal weight optimal?
    #        optimize fidelity and QCB over cA/cB (magnitude + phase); cB = 1.
    mags = np.linspace(0.1, 6.0, 60)
    phs = np.linspace(0.0, np.pi, 25)      # overall conjugation symmetry -> [0, pi)
    bestF, bestQ = (1.0, None, None), (1.0, None, None)
    for m in mags:
        for p in phs:
            cA = m * np.exp(1j * p)
            o = overlaps_from_sectors(S, cA=cA, cB=1.0)
            sg, sgs = covariance_pair(*o, 3.0)
            F = fidelity(sg, sgs)
            if F < bestF[0]:
                bestF = (F, m, p)
            Qv, _ = qcb(sg, sgs, ngrid=201)
            if Qv < bestQ[0]:
                bestQ = (Qv, m, p)
    results["reweighting"] = dict(
        F_source=float(F_star),
        F_best=float(bestF[0]), F_best_mag=float(bestF[1]), F_best_phase=float(bestF[2]),
        Q_source=float(Q),
        Q_best=float(bestQ[0]), Q_best_mag=float(bestQ[1]), Q_best_phase=float(bestQ[2]))
    # exact D at the fidelity-optimal weight
    cA = bestF[1] * np.exp(1j * bestF[2])
    o = overlaps_from_sectors(S, cA=cA, cB=1.0)
    sg, sgs = covariance_pair(*o, 3.0)
    D_opt, _ = exact_trace_distance(sg, sgs, nmax)
    results["reweighting"]["exact_D_source"] = float(D)
    results["reweighting"]["exact_D_best"] = float(D_opt)
    results["reweighting"]["p_source"] = float(0.5 * (1 - D))
    results["reweighting"]["p_best"] = float(0.5 * (1 - D_opt))

    with open("results.json", "w") as fh:
        json.dump(results, fh, indent=2)

    # ---- figures
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for s, st in zip((1.0, 2.0, 3.0), ("-", "--", ":")):
        ax[0].semilogx(aL_grid, fid[s], st, label=f"s = {int(s)}")
    ax[0].set_xlabel(r"$aL/c^2$"); ax[0].set_ylabel("F")
    ax[0].set_title("Fidelity (independent reconstruction; cf. paper Fig. 4)")
    ax[0].legend(); ax[0].set_ylim(0, 1.05)
    ax[1].loglog(aL_grid, nU_curve)
    ax[1].set_xlabel(r"$aL/c^2$"); ax[1].set_ylabel(r"$\langle \hat n\rangle_U$")
    ax[1].set_title("Unruh occupation (cf. paper Fig. 5)")
    fig.tight_layout(); fig.savefig("fidelity_check.png", dpi=150)
    print(json.dumps(results, indent=2))
