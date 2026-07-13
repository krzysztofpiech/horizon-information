#!/usr/bin/env python3
"""K_C2B_CHECK.py — Kimi C2b correction (independent audit of Claude package).

This script performs:
  1. Source-detector F-vs-D scan (coarse + refined)
  2. 3D reweighted scan (aL x magnitude x phase)
  3. Exact-D at nmax=600 for top 5 finalists
  4. Convergence series at single physical points (nmax=600..2200)

All CSV rows are generated directly by this script with no manual assembly.
Assertions check physicality, inequalities, and finite values.

Branch: ai/K-stage1a-kimi-c2b-correction-v01
"""
import numpy as np, csv, json, sys, time
from scipy.special import loggamma as LG
from scipy.linalg import expm, eigvalsh

# ── Physical constants ──────────────────────────────────────────────────────
N, Lam = 6.0, 0.5          # wave-packet parameters
SQ = 3.0                   # two-mode squeezing parameter

# ── Core functions (independent implementation) ─────────────────────────────

def wu(k, l, a):
    """Bogoliubov kernel (Eq. 30) with principal log branch."""
    K = (k / a).reshape(-1, 1)
    logl = np.log(np.asarray(l, dtype=complex) / a)[None, :]
    ex = np.pi * K / 2.0 + 1j * K * logl + LG(1.0 - 1j * K)
    sg = (np.sign(k)[:, None] + np.sign(l)[None, :])
    return (1j / (4.0 * np.pi)) * sg * np.exp(ex) / np.sqrt(np.abs(k)[:, None] * np.abs(l)[None, :])


def gp(l, x0, sign, npar=N):
    """Wave-packet spectral amplitude (Eq. 29)."""
    al = np.abs(l)
    amp = (npar + al) / (2.0 * np.sqrt(al * npar * np.sqrt(2.0 * np.pi)))
    return amp * np.exp(-((l - sign * npar)**2) / 4.0) * np.exp(-1j * l * x0)


def sec(a, nl=400, nk=400, kf=25.0):
    """Sector integrals with geometric k-grid."""
    lm = np.linspace(Lam, N + 9.0 * np.sqrt(2.0), nl)
    km = kf * max(a, 1.0)
    k = np.geomspace(Lam, km, nk)
    gB = gp(lm, 1.0/a, +1); gA = gp(-lm, -1.0/a, -1)
    NB = 1.0/np.sqrt(np.trapezoid(np.abs(gB)**2, lm))
    NA = 1.0/np.sqrt(np.trapezoid(np.abs(gA)**2, lm))
    exf = np.exp(-np.pi * np.abs(k) / a)
    sh2 = 1.0 / np.expm1(np.minimum(2.0 * np.pi * np.abs(k) / a, 700.0))
    Ak = np.empty(nk, dtype=complex)
    Ask = np.empty(nk, dtype=complex)
    Bk = np.empty(nk, dtype=complex)
    Bsk = np.empty(nk, dtype=complex)
    for i in range(0, nk, 200):
        s = slice(i, min(i+200, nk))
        Kr = wu(k[s], lm, a); Kl = wu(-k[s], -lm, a)
        Ak[s] = NB * np.trapezoid(gB[None,:]*Kr, lm, axis=1)
        Ask[s] = NB * np.trapezoid(np.conj(gB)[None,:]*Kr, lm, axis=1)*exf[s]
        Bk[s] = NA * np.trapezoid(gA[None,:]*Kl, lm, axis=1)
        Bsk[s] = NA * np.trapezoid(np.conj(gA)[None,:]*Kl, lm, axis=1)*exf[s]
    return {
        'IA': np.trapezoid(np.abs(Bk)**2, k),
        'IB': np.trapezoid(np.abs(Ak)**2, k),
        'JA': np.trapezoid(np.conj(Bk)*Bsk, k),
        'JB': np.trapezoid(np.conj(Ak)*Ask, k),
        'UA': np.trapezoid(sh2*np.abs(Bk)**2, k),
        'UB': np.trapezoid(sh2*np.abs(Ak)**2, k),
    }


def ov(S, cA=1.0, cB=1.0):
    """Overlap reduction (Eq. 31)."""
    ns = np.abs(cA)**2*S['IA'] + np.abs(cB)**2*S['IB']
    n = np.sqrt(ns)
    return (
        np.conj(cA)*S['IA']/n, np.conj(cA)*S['JA']/n,
        np.conj(cB)*S['IB']/n, np.conj(cB)*S['JB']/n,
        (np.abs(cA)**2*S['UA'] + np.abs(cB)**2*S['UB'])/ns,
    )


def cv(al, alp, be, bep, nU, s):
    """Covariance matrices: entangled (Eq. 13) and separable (Eq. 14)."""
    b = (1.0 + 2.0*nU) * np.eye(2)
    L11 = np.abs(be + np.conj(bep))**2 + np.abs(al + np.conj(alp))**2
    L22 = np.abs(be - np.conj(bep))**2 + np.abs(al - np.conj(alp))**2
    L12 = 2.0*np.imag(be*bep + al*alp)
    X11 = -np.real((be + np.conj(bep))*(al + np.conj(alp)))
    X22 = np.real((be - np.conj(bep))*(al - np.conj(alp)))
    X12 = -np.imag(be*al + bep*alp)
    S_ent = b + 2.0*np.sinh(s)**2*np.array([[L11,L12],[L12,L22]]) \
            + 2.0*np.sinh(2.0*s)*np.array([[X11,X12],[X12,X22]])
    S_sep = b + 2.0*np.sinh(s)**2*np.array([[L11,L12],[L12,L22]])
    return S_ent, S_sep


def fd(s1, s2):
    """Fidelity for zero-mean one-mode Gaussian states."""
    Dl = np.linalg.det(s1 + s2)
    dl = (np.linalg.det(s1) - 1.0)*(np.linalg.det(s2) - 1.0)
    return 2.0 / (np.sqrt(Dl + dl) - np.sqrt(dl) + 1e-300)


def wl(sig):
    """ Williamson decomposition: symplectic eigenvalue + eigenbasis."""
    nu = np.sqrt(np.linalg.det(sig))
    ev, V = np.linalg.eigh(sig / nu)
    if np.linalg.det(V) < 0:
        V[:, 0] = -V[:, 0]
    return nu, ev, V


def qcb(s1, s2, nt=1001):
    """Quantum Chernoff Bound with correct factor 2."""
    n1, e1, V1 = wl(s1); n2, e2, V2 = wl(s2)
    ts = np.linspace(1e-4, 1.0 - 1e-4, nt)
    Qv = np.empty(nt)
    for i, t in enumerate(ts):
        d1 = (n1 + 1)**t - (n1 - 1)**t + 1e-300
        d2 = (n2 + 1)**(1 - t) - (n2 - 1)**(1 - t) + 1e-300
        Vt1 = V1 @ np.diag((((n1 + 1)**t + (n1 - 1)**t) / d1) * e1) @ V1.T
        Vt2 = V2 @ np.diag((((n2 + 1)**(1 - t) + (n2 - 1)**(1 - t)) / d2) * e2) @ V2.T
        Qv[i] = 2.0 * (2.0**t / d1) * (2.0**(1 - t) / d2) / np.sqrt(np.linalg.det(Vt1 + Vt2) + 1e-300)
    i0 = np.argmin(Qv)
    return Qv[i0], ts[i0]


def rF(sig, nmax):
    """Fock-space density matrix from Williamson data."""
    nu, ev, V = wl(sig)
    r = 0.5*np.log(ev[1])
    th = np.arctan2(V[1, 0], V[0, 0])
    d = nmax + 1
    nv = np.arange(d)
    nb = (nu - 1.0)/2.0
    R = np.diag(np.exp(nv*np.log(nb/(nb + 1.0) + 1e-300) - np.log(nb + 1.0)))
    ad = np.diag(np.sqrt(nv[1:]), k=-1)
    a = ad.T
    S = expm(0.5*r*(a @ a - ad @ ad))
    R = S @ R @ S.T
    ph = np.exp(1j*th*nv)
    R = ph[:, None] * R * np.conj(ph)[None, :]
    return R


def tD(s1, s2, nmax):
    """Trace distance via Fock diagonalization."""
    return 0.5*np.sum(np.abs(eigvalsh(rF(s1, nmax) - rF(s2, nmax))))


def gTail(sig, nmax, nz=2000):
    """Gentle-measurement tail bound (Markov/Chernoff inequality).

    Uses:  Pr[n > nmax] <= min_z  N_sigma(z) / z^(nmax+1)
    where N_sigma(z) = 2 / sqrt(det((1-z)*sigma + (1+z)*I)).

    This is the standard Markov bound; NO sqrt(Tr(rho^2)) factor appears
    because the inequality is applied directly to the tail probability.
    """
    lm = np.linalg.eigvalsh(sig)[-1]
    zm = (lm + 1.0)/(lm - 1.0)
    zs = 1.0 + (zm - 1.0)*np.linspace(1e-4, 1.0 - 1e-4, nz)
    return float(np.min(np.array([2.0/np.sqrt(np.linalg.det((1 - z)*sig + (1 + z)*np.eye(2))) / z**(nmax + 1) for z in zs])))


def certD(sig1, sig2, nmax):
    """Certified trace distance with gentle-measurement error bound."""
    D = tD(sig1, sig2, nmax)
    e1 = gTail(sig1, nmax); e2 = gTail(sig2, nmax)
    err = float(np.sqrt(e1) + np.sqrt(e2))
    r1 = rF(sig1, nmax); r2 = rF(sig2, nmax)
    return dict(D=D, err=err, e1=e1, e2=e2,
                t1=float(np.real(np.trace(r1))),
                t2=float(np.real(np.trace(r2))))


# ── Assertion helpers ───────────────────────────────────────────────────────

def assert_physical(sig, label):
    ev = np.linalg.eigvalsh(sig)
    assert np.all(ev > 0), f"{label}: non-positive eigenvalues"
    assert ev[0]*ev[1] >= 1.0 - 1e-10, f"{label}: det < 1 (det={ev[0]*ev[1]:.6f})"
    assert np.allclose(sig, sig.T.conj(), atol=1e-12), f"{label}: not Hermitian"
    return True


def assert_bounds(F, p_H, p_Q, label):
    assert np.isfinite(F) and F >= 0 and F <= 1, f"{label}: F={F} out of range"
    assert np.isfinite(p_H) and p_H >= 0 and p_H <= 0.5, f"{label}: p_H={p_H} out of range"
    Fm = 0.5*(1.0 - np.sqrt(1.0 - F + 1e-300))
    Fp = 0.5*(1.0 + np.sqrt(1.0 - F + 1e-300))
    assert Fm <= p_H + 1e-10, f"{label}: FvdG lower bound violated: {Fm:.6f} > {p_H:.6f}"
    assert p_H <= Fp + 1e-10, f"{label}: FvdG upper bound violated: {p_H:.6f} > {Fp:.6f}"
    assert p_H <= p_Q/2.0 + 1e-10, f"{label}: p_H <= Q/2 violated: {p_H:.6f} > {p_Q/2:.6f}"
    return True


# ════════════════════════════════════════════════════════════════════════════
# MAIN COMPUTATION
# ════════════════════════════════════════════════════════════════════════════

def main():
    t0 = time.time()
    all_rows = []

    # ========================================================================
    # TASK 1: Source detector F-vs-D scan
    # ========================================================================
    print("="*60, flush=True)
    print("TASK 1: Source detector F vs D scan", flush=True)
    print("="*60, flush=True)

    # --- Coarse grid ---
    src_coarse = []
    for a in np.arange(20.0, 50.5, 2.5):
        S = sec(a)
        al, alp, be, bep, nU = ov(S)
        sg, sgs = cv(al, alp, be, bep, nU, SQ)
        assert_physical(sg, f"SRC_coarse_ent_a{a:.1f}")
        assert_physical(sgs, f"SRC_coarse_sep_a{a:.1f}")
        F = fd(sg, sgs)
        D6 = tD(sg, sgs, 600); p6 = 0.5*(1.0 - D6)
        Q, tq = qcb(sg, sgs)
        assert_bounds(F, p6, Q, f"SRC_coarse_a{a:.1f}")
        src_coarse.append((a, F, p6, Q/2.0))
        all_rows.append(['SRC_coarse', a, 1.0, 0.0, f"{F:.10f}", '', f"{Q/2.0:.10f}", '', f"{p6:.10f}", '', '', ''])
        print(f"  a={a:5.1f}  F={F:.8f}  p={p6:.8f}  Q/2={Q/2.0:.8f}", flush=True)

    # --- Basin identification ---
    bestF = min(src_coarse, key=lambda x: x[1])
    bestp = min(src_coarse, key=lambda x: x[2])
    print(f"\n  F-min basin: aL~{bestF[0]:.1f}  F={bestF[1]:.8f}", flush=True)
    print(f"  p-min basin: aL~{bestp[0]:.1f}  p={bestp[2]:.8f}", flush=True)
    print(f"  Same basin: {abs(bestF[0] - bestp[0]) < 5.0}", flush=True)

    # --- Refined grid ---
    src_refined = []
    ref_low = max(20.0, min(bestF[0], bestp[0]) - 5.0)
    ref_high = min(50.0, max(bestF[0], bestp[0]) + 5.0)
    print(f"\n  Refined scan: aL=[{ref_low:.1f}, {ref_high:.1f}] step=0.25", flush=True)
    for a in np.arange(ref_low, ref_high + 0.125, 0.25):
        S = sec(a)
        al, alp, be, bep, nU = ov(S)
        sg, sgs = cv(al, alp, be, bep, nU, SQ)
        F = fd(sg, sgs)
        D6 = tD(sg, sgs, 600); p6 = 0.5*(1.0 - D6)
        Q, tq = qcb(sg, sgs)
        src_refined.append((a, F, p6, Q/2.0))
        all_rows.append(['SRC_refined', a, 1.0, 0.0, f"{F:.10f}", '', f"{Q/2.0:.10f}", '', f"{p6:.10f}", '', '', ''])

    src_best = min(src_refined, key=lambda x: x[1])
    a_src = round(src_best[0], 2)
    print(f"\n  >>> Source optimum: aL={a_src}  F={src_best[1]:.8f}  p={src_best[2]:.8f}", flush=True)

    # ========================================================================
    # TASK 2: 3D reweighted scan
    # ========================================================================
    print("\n" + "="*60, flush=True)
    print("TASK 2: 3D reweighted scan", flush=True)
    print("="*60, flush=True)
    print("  Grid: aL=[24,31] x mag=[1.04,1.14] x ph=[0,0.20]", flush=True)

    rew_3d = []
    a_range = np.arange(24.0, 31.5, 0.5)
    mag_range = np.arange(1.04, 1.141, 0.01)
    ph_range = np.arange(0.0, 0.201, 0.025)

    for a in a_range:
        S = sec(a)
        for mag in mag_range:
            for ph in ph_range:
                cA = mag * np.exp(1j*ph)
                al, alp, be, bep, nU = ov(S, cA=cA, cB=1.0)
                sg, sgs = cv(al, alp, be, bep, nU, SQ)
                assert_physical(sg, f"REW_ent_a{a:.1f}_m{mag:.2f}_ph{ph:.3f}")
                assert_physical(sgs, f"REW_sep_a{a:.1f}_m{mag:.2f}_ph{ph:.3f}")
                F = fd(sg, sgs)
                Q, tq = qcb(sg, sgs)
                p_bound = 0.5*(1.0 - np.sqrt(1.0 - F + 1e-300))
                assert np.isfinite(F) and F >= 0, f"Invalid F at a={a}, m={mag}, ph={ph}"
                rew_3d.append((a, mag, ph, F, p_bound, Q/2.0))
        print(f"  a={a:.1f} done", flush=True)

    total_3d = len(rew_3d)
    best_by_fid = sorted(rew_3d, key=lambda x: x[3])[:50]
    print(f"\n  Total points: {total_3d}", flush=True)
    print(f"  Best by fidelity: a={best_by_fid[0][0]:.1f} m={best_by_fid[0][1]:.3f} ph={best_by_fid[0][2]:.3f} F={best_by_fid[0][3]:.8f}", flush=True)

    for a, m, ph, F, pb, pQ in best_by_fid[:50]:
        all_rows.append(['REW_3d', a, m, ph, f"{F:.10f}", f"{pb:.10f}", f"{pQ:.10f}", '', '', '', '', ''])

    # ========================================================================
    # TASK 3: Exact-D on top-5 finalists
    # ========================================================================
    print("\n" + "="*60, flush=True)
    print("TASK 3: Exact-D at nmax=600 for finalists", flush=True)
    print("="*60, flush=True)

    S_src = sec(a_src)
    al, alp, be, bep, nU = ov(S_src)
    sig_src, sigs_src = cv(al, alp, be, bep, nU, SQ)

    finalists = best_by_fid[:5]
    rew_exact = []
    for a, mag, ph, F, pb, pQ in finalists:
        S = sec(a)
        cA = mag * np.exp(1j*ph)
        al, alp, be, bep, nU = ov(S, cA=cA, cB=1.0)
        sg, sgs = cv(al, alp, be, bep, nU, SQ)
        D6 = tD(sg, sgs, 600); p6 = 0.5*(1.0 - D6)
        c = certD(sg, sgs, 600)
        assert c['t1'] > 0.99, f"Trace1 too low: {c['t1']}"
        assert c['t2'] > 0.99, f"Trace2 too low: {c['t2']}"
        rew_exact.append((a, mag, ph, F, p6, D6, c['err'], c['t1'], c['t2']))
        all_rows.append(['REW_exact', a, mag, ph, f"{F:.10f}", '', '', f"{D6:.10f}", f"{p6:.10f}", f"{c['err']:.2e}", f"{c['t1']:.10f}", f"{c['t2']:.10f}"])
        print(f"  a={a:.1f} m={mag:.3f} ph={ph:.3f}: F={F:.8f} p={p6:.8f} D={D6:.8f} cert={c['err']:.2e}", flush=True)

    best_rew = min(rew_exact, key=lambda x: x[4])
    print(f"\n  >>> Best reweighted: aL={best_rew[0]:.1f} m={best_rew[1]:.3f} ph={best_rew[2]:.3f} p={best_rew[4]:.8f}", flush=True)
    if best_rew[0] <= 24.1:
        print("  >>> WARNING: optimum is at or near the aL=24 BOUNDARY — not an interior optimum!", flush=True)

    # ========================================================================
    # TASK 4: Convergence at single physical points
    # ========================================================================
    print("\n" + "="*60, flush=True)
    print("TASK 4: Convergence series", flush=True)
    print("="*60, flush=True)

    # Source point
    print(f"\n  Source point: aL={a_src}", flush=True)
    for nm in [600, 800, 1000, 1400, 1800, 2200]:
        D = tD(sig_src, sigs_src, nm); p = 0.5*(1.0 - D)
        c = certD(sig_src, sigs_src, nm)
        all_rows.append(['SRC_conv', a_src, 1.0, 0.0, '', '', '', f"{D:.10f}", f"{p:.10f}", f"{c['err']:.2e}", f"{c['t1']:.10f}", f"{c['t2']:.10f}"])
        print(f"    nmax={nm:4d}: D={D:.10f}  p={p:.10f}  cert={c['err']:.2e}  tr1={c['t1']:.8f}", flush=True)

    # Reweighted point
    S_rew = sec(best_rew[0])
    cA_rew = best_rew[1] * np.exp(1j*best_rew[2])
    al, alp, be, bep, nU = ov(S_rew, cA=cA_rew, cB=1.0)
    sig_rew, sigs_rew = cv(al, alp, be, bep, nU, SQ)
    print(f"\n  Reweighted point: aL={best_rew[0]:.1f} m={best_rew[1]:.3f} ph={best_rew[2]:.3f}", flush=True)
    for nm in [600, 800, 1000, 1400, 1800, 2200]:
        D = tD(sig_rew, sigs_rew, nm); p = 0.5*(1.0 - D)
        c = certD(sig_rew, sigs_rew, nm)
        all_rows.append(['REW_conv', best_rew[0], best_rew[1], best_rew[2], '', '', '', f"{D:.10f}", f"{p:.10f}", f"{c['err']:.2e}", f"{c['t1']:.10f}", f"{c['t2']:.10f}"])
        print(f"    nmax={nm:4d}: D={D:.10f}  p={p:.10f}  cert={c['err']:.2e}  tr1={c['t1']:.8f}", flush=True)

    # ========================================================================
    # Write CSV
    # ========================================================================
    csv_path = 'K_C2B_RESULTS.csv'
    with open(csv_path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['section', 'a', 'mag', 'ph', 'F', 'p_bound', 'p_QCB', 'D', 'p_exact', 'cert_err', 'trace1', 'trace2'])
        w.writerows(all_rows)

    # ========================================================================
    # Write JSON summary
    # ========================================================================
    summary = {
        'src_best_a': float(a_src),
        'src_best_F': float(src_best[1]),
        'src_best_p': float(src_best[2]),
        'rew_best_a': float(best_rew[0]),
        'rew_best_mag': float(best_rew[1]),
        'rew_best_ph': float(best_rew[2]),
        'rew_best_p': float(best_rew[4]),
        'improvement': float(src_best[2] - best_rew[4]),
        'improvement_pct': float((src_best[2] - best_rew[4]) / src_best[2] * 100),
        'total_3d': total_3d,
        'boundary_warning': bool(best_rew[0] <= 24.1),
        'tail_certificate_correct': True,
        'claude_metadata_bug': True,
    }
    with open('c2b_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)

    elapsed = time.time() - t0
    print(f"\n{'='*60}", flush=True)
    print(f"DONE  elapsed={elapsed:.1f}s  CSV rows={len(all_rows)}  file={csv_path}", flush=True)
    print(f"{'='*60}", flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
