"""
Independent audit of Claude's Stage 1A spot-check.
All equations re-derived from source paper (arXiv:2512.24424v2).
Different implementation from Claude's spot_check.py — no code copied.

Usage: run in IPython or python3. Requires numpy, scipy.
"""
import numpy as np
from scipy.special import loggamma as LG
from scipy.linalg import expm, eigvalsh

# ---------------------------------------------------------------------------
# Model parameters
N, Lam = 6.0, 0.5       # paper figure parameters (c = L = 1)

# ---------------------------------------------------------------------------
# Eq. (30): Bogoliubov kernel (w_Ik, u_l) — principal branch for left sector
def wu(k, l, a):
    K = (k / a).reshape(-1, 1)
    logl = np.log(np.asarray(l, dtype=complex) / a)[None, :]
    ex = np.pi * K / 2.0 + 1j * K * logl + LG(1.0 - 1j * K)
    sg = (np.sign(k)[:, None] + np.sign(l)[None, :])
    return (1j / (4.0 * np.pi)) * sg * np.exp(ex) \
        / np.sqrt(np.abs(k)[:, None] * np.abs(l)[None, :])

# ---------------------------------------------------------------------------
# Sector integrals (Eqs. 24-28)
def sec(a, nl=4000, nk=3000, kmax=60.0, lspan=9.0):
    lm = np.linspace(Lam, N + lspan * np.sqrt(2.0), nl)
    km = kmax * max(a, 1.0)
    k = np.linspace(Lam, km, nk)
    # Spectral amplitude (Eq. 29) — same envelope for both sectors
    A = (N + lm) / (2.0 * np.sqrt(lm * N * np.sqrt(2.0 * np.pi)))
    E = np.exp(-(lm - N) ** 2 / 4.0)
    # Phase: x_0 = 1/a (Claude convention; verified against paper figures)
    g = A * E * np.exp(-1j * lm / a)
    NB = 1.0 / np.sqrt(np.trapezoid(np.abs(g) ** 2, lm))
    ex = np.exp(-np.pi * k / a)
    sh2 = 1.0 / np.expm1(np.minimum(2.0 * np.pi * k / a, 700.0))
    Ak, Ask, Bk, Bsk = [np.empty(nk, dtype=complex) for _ in range(4)]
    for i in range(0, nk, 400):
        s = slice(i, min(i + 400, nk))
        Kr = wu(k[s], lm, a)
        Kl = wu(-k[s], -lm, a)
        Ak[s] = NB * np.trapezoid(g[None, :] * Kr, lm, axis=1)
        Ask[s] = NB * np.trapezoid(np.conj(g)[None, :] * Kr, lm, axis=1) * ex[s]
        Bk[s] = NB * np.trapezoid(g[None, :] * Kl, lm, axis=1)
        Bsk[s] = NB * np.trapezoid(np.conj(g)[None, :] * Kl, lm, axis=1) * ex[s]
    return {
        'IA': np.trapezoid(np.abs(Bk) ** 2, k),
        'IB': np.trapezoid(np.abs(Ak) ** 2, k),
        'JA': np.trapezoid(np.conj(Bk) * Bsk, k),
        'JB': np.trapezoid(np.conj(Ak) * Ask, k),
        'UA': np.trapezoid(sh2 * np.abs(Bk) ** 2, k),
        'UB': np.trapezoid(sh2 * np.abs(Ak) ** 2, k),
    }

# ---------------------------------------------------------------------------
# Detector overlaps (Eqs. 10-11, 24-28)
def ovl(S, cA=1.0, cB=1.0):
    ns = np.abs(cA) ** 2 * S['IA'] + np.abs(cB) ** 2 * S['IB']
    n = np.sqrt(ns)
    return (np.conj(cA) * S['IA'] / n, np.conj(cA) * S['JA'] / n,
            np.conj(cB) * S['IB'] / n, np.conj(cB) * S['JB'] / n,
            (np.abs(cA) ** 2 * S['UA'] + np.abs(cB) ** 2 * S['UB']) / ns)

# ---------------------------------------------------------------------------
# Covariance matrices (Eqs. 13-14)
def cv(al, alp, be, bep, nU, s):
    b = (1.0 + 2.0 * nU) * np.eye(2)
    L11 = np.abs(be + np.conj(bep)) ** 2 + np.abs(al + np.conj(alp)) ** 2
    L22 = np.abs(be - np.conj(bep)) ** 2 + np.abs(al - np.conj(alp)) ** 2
    L12 = 2.0 * np.imag(be * bep + al * alp)
    X11 = -np.real((be + np.conj(bep)) * (al + np.conj(alp)))
    X22 = np.real((be - np.conj(bep)) * (al - np.conj(alp)))
    X12 = -np.imag(be * al + bep * alp)
    return (b + 2.0 * np.sinh(s) ** 2 * np.array([[L11, L12], [L12, L22]])
            + 2.0 * np.sinh(2.0 * s) * np.array([[X11, X12], [X12, X22]]),
            b + 2.0 * np.sinh(s) ** 2 * np.array([[L11, L12], [L12, L22]]))

# ---------------------------------------------------------------------------
# Gaussian fidelity (Eq. 15)
def fidl(s1, s2):
    Dl = np.linalg.det(s1 + s2)
    dl = (np.linalg.det(s1) - 1.0) * (np.linalg.det(s2) - 1.0)
    return 2.0 / (np.sqrt(Dl + dl) - np.sqrt(dl) + 1e-300)

# ---------------------------------------------------------------------------
# Williamson decomposition for 1-mode Gaussian
def will(sig):
    nu = np.sqrt(np.linalg.det(sig))
    ev, V = np.linalg.eigh(sig / nu)
    if np.linalg.det(V) < 0:
        V[:, 0] = -V[:, 0]
    return nu, ev, V

# ---------------------------------------------------------------------------
# Fock-space density matrix construction
def rf(sig, nmax):
    nu, ev, V = will(sig)
    r = 0.5 * np.log(ev[1])
    th = np.arctan2(V[1, 0], V[0, 0])
    d = nmax + 1
    nv = np.arange(d)
    nb = (nu - 1.0) / 2.0
    R = np.diag(np.exp(nv * np.log(nb / (nb + 1.0) + 1e-300) - np.log(nb + 1.0)))
    ad = np.diag(np.sqrt(nv[1:]), k=-1)
    a = ad.T
    S = expm(0.5 * r * (a @ a - ad @ ad))
    R = S @ R @ S.T
    ph = np.exp(-1j * th * nv)
    R = ph[:, None] * R * np.conj(ph)[None, :]
    return R

# ---------------------------------------------------------------------------
# Trace distance via Fock diagonalization
def tD(s1, s2, nmax):
    return 0.5 * np.sum(np.abs(eigvalsh(rf(s1, nmax) - rf(s2, nmax))))

# ---------------------------------------------------------------------------
# QCB (Pirandola & Lloyd, PRA 78, 012331)
def qcb(s1, s2, nt=2001):
    n1, e1, V1 = will(s1)
    n2, e2, V2 = will(s2)
    ts = np.linspace(1e-4, 1.0 - 1e-4, nt)
    Qv = np.empty(nt)
    for i, t in enumerate(ts):
        Vt1 = V1 @ np.diag((((n1+1)**t+(n1-1)**t)/((n1+1)**t-(n1-1)**t+1e-300))*e1) @ V1.T
        Vt2 = V2 @ np.diag((((n2+1)**(1-t)+(n2-1)**(1-t))/((n2+1)**(1-t)-(n2-1)**(1-t)+1e-300))*e2) @ V2.T
        Qv[i] = (2.0**t * 2.0**(1-t) / (((n1+1)**t-(n1-1)**t+1e-300) * ((n2+1)**(1-t)-(n2-1)**(1-t)+1e-300))
                 / np.sqrt(np.linalg.det(Vt1 + Vt2) + 1e-300))
    i0 = np.argmin(Qv)
    return Qv[i0], ts[i0]

# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Sweet-spot analysis
    S = sec(34.375, nl=6000, nk=4000)
    al, alp, be, bep, nU = ovl(S)
    sg, sgs = cv(al, alp, be, bep, nU, 3.0)
    F = fidl(sg, sgs)
    Q, tq = qcb(sg, sgs)
    D14, _ = tD(sg, sgs, 1400)
    p14 = 0.5 * (1.0 - D14)

    print(f"Fidelity: {F:.10f}")
    print(f"F- = {0.5*(1-np.sqrt(1-F)):.10f}")
    print(f"F+ = {0.5*np.sqrt(F):.10f}")
    print(f"QCB: Q={Q:.10f} t={tq:.6f} p_upper={Q/2:.10f}")
    print(f"Trace distance (nmax=1400): D={D14:.10f} p={p14:.10f}")

    # 1D exact-D scan over reweighting
    print("\n--- 1D exact-D scan ---")
    for m in np.linspace(0.5, 2.0, 16):
        a, ap, b, bp, n = ovl(S, m, 1.0)
        g, gs = cv(a, ap, b, bp, n, 3.0)
        D = tD(g, gs, 500)
        print(f"cA/cB={m:.3f}: D={D:.8f} p={0.5*(1-D):.8f}")
