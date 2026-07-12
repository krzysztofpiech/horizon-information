"""
K_G1C_RECHECK.py — Kimi Stage 1A G1c Nonuniform-Grid Recheck

Nonuniform k-grid recheck of the source-paper pipeline.
Uses logarithmic and piecewise k-grids with Zenodo UV cutoffs.
Independent implementation; no code copied from Claude or Gemini.

Usage: python3 K_G1C_RECHECK.py
Requires: numpy, scipy
"""
import numpy as np
from scipy.special import loggamma as LG
from scipy.linalg import expm, eigvalsh

# ---------------------------------------------------------------------------
# Parameters
N, Lam = 6.0, 0.5  # wave-packet params (c=L=1)

# Zenodo notebook piecewise UV cutoffs
ZENODO_KMAX = {20: 400.0, 34.375: 800.0, 35: 800.0, 50: 800.0, 100: 1500.0}

# ---------------------------------------------------------------------------
# Bogoliubov kernel (Eq. 30) — principal branch
def wu(k, l, a):
    K = (k / a).reshape(-1, 1)
    logl = np.log(np.asarray(l, dtype=complex) / a)[None, :]
    ex = np.pi * K / 2.0 + 1j * K * logl + LG(1.0 - 1j * K)
    sg = (np.sign(k)[:, None] + np.sign(l)[None, :])
    return (1j / (4.0 * np.pi)) * sg * np.exp(ex) \
        / np.sqrt(np.abs(k)[:, None] * np.abs(l)[None, :])

# ---------------------------------------------------------------------------
# Spectral amplitude (Eq. 29)
def spectral_amplitude(lam):
    amp = (N + lam) / (2.0 * np.sqrt(lam * N * np.sqrt(2.0 * np.pi)))
    env = np.exp(-(lam - N)**2 / 4.0)
    return amp * env

# ---------------------------------------------------------------------------
# Nonuniform k grids
def k_grid_log(a, nk, kmax):
    return Lam * np.exp(np.linspace(0.0, np.log(kmax / Lam), nk))

def k_grid_piecewise(a, nk, kmax):
    n1 = int(0.7 * nk)
    n2 = nk - n1
    g1 = np.linspace(Lam, 10.5, n1, endpoint=False)
    g2 = np.linspace(10.5, kmax, n2)
    return np.concatenate([g1, g2])

# ---------------------------------------------------------------------------
# Sector integrals with nonuniform k-grid
def compute_sectors(a, nl=4000, nk=4000, grid_type='log', kmax=None):
    lm = np.linspace(Lam, N + 9.0 * np.sqrt(2.0), nl)
    if grid_type == 'log':
        kap = k_grid_log(a, nk, kmax)
    elif grid_type == 'piecewise':
        kap = k_grid_piecewise(a, nk, kmax)
    else:
        raise ValueError(grid_type)

    gB = spectral_amplitude(lm) * np.exp(-1j * lm / a)
    gA = spectral_amplitude(lm) * np.exp(-1j * lm / a)
    NB = 1.0 / np.sqrt(np.trapezoid(np.abs(gB)**2, lm))

    exf = np.exp(-np.pi * kap / a)
    sh2 = 1.0 / np.expm1(np.minimum(2.0 * np.pi * kap / a, 700.0))
    Ak, Ask, Bk, Bsk = [np.empty(nk, dtype=complex) for _ in range(4)]

    for i in range(0, nk, 500):
        s = slice(i, min(i + 500, nk))
        Kr = wu(kap[s], lm, a)
        Kl = wu(-kap[s], -lm, a)
        Ak[s] = NB * np.trapezoid(gB[None, :] * Kr, lm, axis=1)
        Ask[s] = NB * np.trapezoid(np.conj(gB)[None, :] * Kr, lm, axis=1) * exf[s]
        Bk[s] = NB * np.trapezoid(gA[None, :] * Kl, lm, axis=1)
        Bsk[s] = NB * np.trapezoid(np.conj(gA)[None, :] * Kl, lm, axis=1) * exf[s]

    return {
        'IA': np.trapezoid(np.abs(Bk)**2, kap),
        'IB': np.trapezoid(np.abs(Ak)**2, kap),
        'JA': np.trapezoid(np.conj(Bk) * Bsk, kap),
        'JB': np.trapezoid(np.conj(Ak) * Ask, kap),
        'UA': np.trapezoid(sh2 * np.abs(Bk)**2, kap),
        'UB': np.trapezoid(sh2 * np.abs(Ak)**2, kap),
    }

# ---------------------------------------------------------------------------
# Detector overlaps
def ovl(S, cA=1.0, cB=1.0):
    ns = np.abs(cA)**2 * S['IA'] + np.abs(cB)**2 * S['IB']
    n = np.sqrt(ns)
    return (np.conj(cA) * S['IA'] / n, np.conj(cA) * S['JA'] / n,
            np.conj(cB) * S['IB'] / n, np.conj(cB) * S['JB'] / n,
            (np.abs(cA)**2 * S['UA'] + np.abs(cB)**2 * S['UB']) / ns)

# ---------------------------------------------------------------------------
# Covariance matrices (Eqs. 13-14)
def cov(al, alp, be, bep, nU, s):
    b = (1.0 + 2.0 * nU) * np.eye(2)
    L11 = np.abs(be + np.conj(bep))**2 + np.abs(al + np.conj(alp))**2
    L22 = np.abs(be - np.conj(bep))**2 + np.abs(al - np.conj(alp))**2
    L12 = 2.0 * np.imag(be * bep + al * alp)
    X11 = -np.real((be + np.conj(bep)) * (al + np.conj(alp)))
    X22 = np.real((be - np.conj(bep)) * (al - np.conj(alp)))
    X12 = -np.imag(be * al + bep * alp)
    sig = b + 2.0 * np.sinh(s)**2 * np.array([[L11, L12], [L12, L22]]) \
          + 2.0 * np.sinh(2.0 * s) * np.array([[X11, X12], [X12, X22]])
    sig_s = b + 2.0 * np.sinh(s)**2 * np.array([[L11, L12], [L12, L22]])
    return sig, sig_s

# ---------------------------------------------------------------------------
# Gaussian fidelity (Eq. 15)
def fidl(s1, s2):
    Dl = np.linalg.det(s1 + s2)
    dl = (np.linalg.det(s1) - 1.0) * (np.linalg.det(s2) - 1.0)
    return 2.0 / (np.sqrt(Dl + dl) - np.sqrt(dl) + 1e-300)

# ---------------------------------------------------------------------------
# Williamson + helpers
def will(sig):
    nu = np.sqrt(np.linalg.det(sig))
    ev, V = np.linalg.eigh(sig / nu)
    if np.linalg.det(V) < 0:
        V[:, 0] = -V[:, 0]
    return nu, ev, V

# ---------------------------------------------------------------------------
# Fock density matrix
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
# Trace distance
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
    import time

    # Task K1
    a_vals = [20.0, 34.375, 35.0, 50.0, 100.0]
    for a in a_vals:
        km = ZENODO_KMAX[a]
        for gt in ['log', 'piecewise']:
            for nk in [4000, 8000]:
                t0 = time.time()
                S = compute_sectors(a, nl=4000, nk=nk, grid_type=gt, kmax=km)
                al, alp, be, bep, nU = ovl(S)
                sig, sig_s = cov(al, alp, be, bep, nU, 3.0)
                F = fidl(sig, sig_s)
                print(f"a={a:7.3f} {gt:10s} nk={nk:4d}  nU={nU:.6f}  F={F:.8f}  "
                      f"({time.time()-t0:.1f}s)")

    # Task K2
    a = 34.375
    S = compute_sectors(a, nl=4000, nk=8000, grid_type='log', kmax=800.0)
    al, alp, be, bep, nU = ovl(S)
    sig, sig_s = cov(al, alp, be, bep, nU, 3.0)
    F = fidl(sig, sig_s)
    Q, tq = qcb(sig, sig_s)
    print(f"\nSweet spot: F={F:.10f}  QCB={Q:.10f}  p_upper={Q/2:.10f}")
    for nm in [600, 1000, 1400]:
        D = tD(sig, sig_s, nm)
        print(f"  nmax={nm:4d}: D={D:.10f}  p={0.5*(1-D):.10f}")

    # Task K3
    print("\nReweighting (exact-D at nmax=800):")
    for m in [0.9, 1.0, 1.05, 1.10, 1.15, 1.20, 1.30]:
        al, alp, be, bep, nU = ovl(S, cA=m, cB=1.0)
        sig_r, sigs_r = cov(al, alp, be, bep, nU, 3.0)
        F_r = fidl(sig_r, sigs_r)
        if m in [1.0, 1.05, 1.10, 1.15, 1.20]:
            D_r = tD(sig_r, sigs_r, 800)
            print(f"  cA/cB={m:.2f}: F={F_r:.8f}  D={D_r:.8f}  p={0.5*(1-D_r):.6f}")
        else:
            print(f"  cA/cB={m:.2f}: F={F_r:.8f}")
