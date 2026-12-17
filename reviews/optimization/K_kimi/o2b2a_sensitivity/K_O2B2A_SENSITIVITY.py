#!/usr/bin/env python3
"""K_O2B2A_SENSITIVITY.py — Local direct-D sensitivity around L1 and L2.

Evaluates a 7-point cross (center + 6 one-coordinate neighbours) for each
center at nmax=600. Total: exactly 14 direct-D evaluations.

Usage: python3 K_O2B2A_SENSITIVITY.py
Generates: K_O2B2A_RESULTS.csv, K_O2B2A_REPORT.md, K_O2B2A_ENVIRONMENT.md, K_O2B2A_RUN_LOG.txt
"""

import sys, csv, hashlib, time, io
from pathlib import Path
import numpy as np
import scipy

# --- Paths ---
O2B1_DIR = Path(__file__).resolve().parent.parent.parent / "C_claude" / "o2b1_handoff"
sys.path.insert(0, str(O2B1_DIR))
import frozen_core_s1a as core

N, LAM, S_SQ = 6.0, 0.5, 3.0

def wrap(phi):
    TWO_PI = 2.0 * np.pi
    return ((phi + np.pi) % TWO_PI) - np.pi

def compute_point(seed, label, aL, mag, phase, nmax=600):
    t0 = time.time()
    cA = mag * np.exp(1j * phase)
    S = core.sector_integrals(aL, nl=6000, nk=4000, kmax_fac=25.0, lspan=9.0)
    o = core.overlaps_from_sectors(S, cA=cA, cB=1.0)
    sig, sig_s = core.covariance_pair(*o, S_SQ)
    
    # Assertions
    assert np.allclose(sig, sig.T, atol=1e-12)
    assert np.allclose(sig_s, sig_s.T, atol=1e-12)
    assert np.all(np.isreal(sig)) and np.all(np.isreal(sig_s))
    lam_e = float(np.linalg.eigvalsh(sig)[0])
    lam_s = float(np.linalg.eigvalsh(sig_s)[0])
    assert lam_e > 0 and lam_s > 0
    nu_e = float(np.sqrt(np.linalg.det(sig)))
    nu_s = float(np.sqrt(np.linalg.det(sig_s)))
    assert nu_e >= 1.0 - 1e-12 and nu_s >= 1.0 - 1e-12
    
    F = float(core.fidelity(sig, sig_s))
    Q, _ = core.qcb(sig, sig_s)
    qcb_half = float(Q / 2.0)
    
    r1 = core.gaussian_rho_fock(sig, nmax)
    r2 = core.gaussian_rho_fock(sig_s, nmax)
    tr1 = float(np.real(np.trace(r1)))
    tr2 = float(np.real(np.trace(r2)))
    D = 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(r1 - r2))))
    p = 0.5 * (1.0 - D)
    
    eps1 = float(core.tail_bound(sig, nmax))
    eps2 = float(core.tail_bound(sig_s, nmax))
    gentle = float(np.sqrt(eps1) + np.sqrt(eps2))
    
    p_lo = 0.5 * (1.0 - np.sqrt(1.0 - F))
    p_hi = 0.5 * np.sqrt(F)
    assert p_lo <= p + 1e-12
    assert p <= p_hi + 1e-12
    assert p <= qcb_half + gentle/2.0 + 1e-12
    
    return dict(seed=seed, variation=label, aL=aL, mag=mag, phase=phase,
                F=F, qcb_half=qcb_half, D_600=D, p_600=p,
                trace_ent=tr1, trace_sep=tr2,
                tail_bound_ent=eps1, tail_bound_sep=eps2, gentle_bound=gentle,
                lam_min_ent=lam_e, lam_min_sep=lam_s, nu_ent=nu_e, nu_sep=nu_s,
                runtime_s=round(time.time()-t0, 1))

def main():
    outdir = Path(__file__).resolve().parent
    t_start = time.time()
    
    # Smoke
    print("=== Smoke test ===")
    S = core.sector_integrals(38.7005, nl=6000, nk=4000, kmax_fac=25.0, lspan=9.0)
    al, alp, be, bep, nU = core.overlaps_from_sectors(S)
    sig, sig_s = core.covariance_pair(al, alp, be, bep, nU, S_SQ)
    F = core.fidelity(sig, sig_s)
    Q, _ = core.qcb(sig, sig_s)
    r1 = core.gaussian_rho_fock(sig, 100)
    r2 = core.gaussian_rho_fock(sig_s, 100)
    t1 = float(np.real(np.trace(r1)))
    D100 = 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(r1 - r2))))
    checks = {
        'F': (F, 0.19123996601158952, 5e-6),
        'qcb_half': (Q/2, 0.17355034045988063, 5e-6),
        'D_N': (D100, 0.6505722423934468, 1e-6),
        'trace_ent': (t1, 0.9999969050949524, 1e-6),
    }
    for k, (got, want, tol) in checks.items():
        assert abs(got - want) <= tol, f"Smoke {k} failed"
        print(f"  {k}: PASS")
    print("SMOKE PASSED")
    
    # Points
    points_data = {
        'L1': {'aL': 4.7890625, 'mag': 1.8140625, 'phase': 2.638219114160645},
        'L2': {'aL': 4.6640625, 'mag': 1.8640625, 'phase': 2.711281997314977},
    }
    
    all_results = []
    for seed, coords in points_data.items():
        aL, mag, ph = coords['aL'], coords['mag'], coords['phase']
        variations = [
            ('center', aL, mag, ph),
            ('a_minus', aL - 0.0625, mag, ph),
            ('a_plus', aL + 0.0625, mag, ph),
            ('mag_minus', aL, mag - 0.0125, ph),
            ('mag_plus', aL, mag + 0.0125, ph),
            ('phase_minus', aL, mag, wrap(ph - 0.025)),
            ('phase_plus', aL, mag, wrap(ph + 0.025)),
        ]
        for label, va, vm, vp in variations:
            print(f"Computing {seed}/{label}...")
            result = compute_point(seed, label, va, vm, vp)
            all_results.append(result)
            print(f"  p_600={result['p_600']:.10f}")
    
    assert len(all_results) == 14
    assert sum(1 for r in all_results if r['seed'] == 'L1') == 7
    assert sum(1 for r in all_results if r['seed'] == 'L2') == 7
    
    # Decision
    THRESHOLD = 2e-6
    verdict_lines = []
    for seed in ['L1', 'L2']:
        rows = [r for r in all_results if r['seed'] == seed]
        center = next(r for r in rows if r['variation'] == 'center')
        neighbors = [r for r in rows if r['variation'] != 'center']
        best_n = min(neighbors, key=lambda r: r['p_600'])
        delta_p = best_n['p_600'] - center['p_600']
        verdict_lines.append(f"{seed}: center={center['p_600']:.10f} "
                            f"best_neighbor={best_n['variation']}({best_n['p_600']:.10f}) "
                            f"delta_p={delta_p:.2e}")
    
    both_stationary = all(
        min((r['p_600'] for r in all_results if r['seed'] == s and r['variation'] != 'center'),
            default=float('inf'))
        - next(r['p_600'] for r in all_results if r['seed'] == s and r['variation'] == 'center')
        > -THRESHOLD
        for s in ['L1', 'L2']
    )
    
    if both_stationary:
        verdict = "BOTH CENTERS LOCALLY STATIONARY ON TESTED CROSS"
    else:
        verdict = "LOCAL DIRECT-D DESCENT FOUND"
    
    # Write CSV
    cols = ['seed', 'variation', 'aL', 'mag', 'phase', 'F', 'qcb_half',
            'D_600', 'p_600', 'trace_ent', 'trace_sep', 'tail_bound_ent',
            'tail_bound_sep', 'gentle_bound', 'lam_min_ent', 'lam_min_sep',
            'nu_ent', 'nu_sep', 'runtime_s']
    with open(outdir / 'K_O2B2A_RESULTS.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in all_results:
            w.writerow(r)
    
    # Write REPORT
    report = f"""# K_O2B2A — Local Direct-D Sensitivity Report (Kimi)

**Date:** {time.strftime("%Y-%m-%d")}
**Scope:** 7-point cross around L1 and L2, nmax=600 only

## Results

| Seed | Variation | aL | mag | phase | p_600 | D_600 | F | QCB/2 |
|---|---|---|---|---|---|---|---|---|
"""
    for r in all_results:
        report += f"| {r['seed']} | {r['variation']} | {r['aL']:.6f} | {r['mag']:.6f} | {r['phase']:.8f} | {r['p_600']:.10f} | {r['D_600']:.10f} | {r['F']:.10f} | {r['qcb_half']:.10f} |\n"
    
    report += "\n## Decision\n\n"
    for line in verdict_lines:
        report += f"- {line}\n"
    report += f"\n**Threshold:** {THRESHOLD}\n"
    report += f"\n## Verdict\n\n{verdict}\n"
    report += "\nStopped after 5 files. No nmax=1000/1400, no diagonal points, no optimization.\n"
    
    (outdir / 'K_O2B2A_REPORT.md').write_text(report)
    
    # Write ENVIRONMENT
    env = f"""# K_O2B2A Environment

| Component | Version |
|---|---|
| Python | {sys.version.split()[0]} |
| NumPy | {np.__version__} |
| SciPy | {scipy.__version__} |

Frozen core: {O2B1_DIR / 'frozen_core_s1a.py'}
Model: N={N}, Lambda={LAM}, s={S_SQ}
Quadrature: nl=6000, nk=4000, kmax_fac=25, lspan=9
"""
    (outdir / 'K_O2B2A_ENVIRONMENT.md').write_text(env)
    
    # Write RUN_LOG
    log = f"K_O2B2A_SENSITIVITY run log\nGenerated: {time.strftime('%Y-%m-%d %H:%M:%S')}\nTotal points: {len(all_results)}\nL1: 7, L2: 7\nVerdict: {verdict}\nRuntime: {time.time()-t_start:.1f}s\n"
    (outdir / 'K_O2B2A_RUN_LOG.txt').write_text(log)
    
    print(f"\n=== {verdict} ===")
    print(f"All files in: {outdir}")

if __name__ == '__main__':
    main()
