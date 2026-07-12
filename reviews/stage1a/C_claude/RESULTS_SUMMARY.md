# Results Summary — Task C author package

All numbers below are *numerically converged truncated-Fock estimates with
certified truncation error* (see `DERIVATION_NOTES.md` §3–4), at
N = 6, Λ = c/2L, s = 3, units c = L = 1. Raw data: `results/*.json`
(hashes in `results/SHA256SUMS.txt`).

## Refined source-detector working point (C6.5)

Golden-section refinement of the fidelity minimum (tolerance 2×10⁻⁴ in ln aL):

- aL* = **34.2440** (provisional grid value was 34.375)
- F* = **0.1990071** (provisional: 0.1990086)
- fidelity window on p: **[0.0525090, 0.2230511]**
- Gaussian QCB: **p ≤ 0.1789024**
- overlaps: |α| = 0.50387, |α′| = 0.08150, |β| = 0.54901, |β′| = 0.08150,
  ⟨n̂⟩_U = 0.48813

## Fock-truncation convergence at the source detector (C5)

| n_max | D | p | certified |ΔD| bound | cov err (abs) | cov err (rel) |
|---|---|---|---|---|---|
| 200 | 0.76009565 | 0.11995218 | 1.15 | 3.0e+01 | 1.8e-01 |
| 400 | 0.78953507 | 0.10523247 | 3.9e-01 | 3.5e+00 | 2.1e-02 |
| 600 | 0.79099392 | 0.10450304 | 1.2e-01 | 3.7e-01 | 2.2e-03 |
| 800 | 0.79107775 | 0.10446112 | 3.7e-02 | 3.7e-02 | 2.3e-04 |
| 1000 | 0.79108304 | 0.10445848 | 1.1e-02 | 3.7e-03 | 2.2e-05 |
| 1200 | 0.79108340 | 0.10445830 | 3.3e-03 | 3.6e-04 | 2.2e-06 |
| 1400 | 0.79108342 | 0.10445829 | 9.9e-04 | 3.4e-05 | 2.1e-07 |
| 1800 | 0.79108342 | 0.10445829 | 8.7e-05 | — | — |
| 2200 | 0.79108342 | 0.10445829 | **7.6e-06** | — | — |

Notes: the certificate √ε₁+√ε₂ is rigorous and decays exponentially in n_max;
the observed inter-cutoff drift is orders of magnitude below it. Truncated
traces satisfy |1 − Tr ρ| < 10⁻¹⁴ for n_max ≥ 400. The provisional report's
"cov err 2×10⁻⁷ at n_max=1400" was the relative figure; the absolute figure
is 3.4×10⁻⁵ (both tabulated above, correcting manifest item 6).

**Certified statement:** at the refined working point the source-detector
Helstrom error is
**p = 0.104458 ± 0.000004 (truncation-certified)**,
conditional on the quadrature-level covariance inputs (sensitivity in
`results/sensitivity.json`; certified quadrature is Stage 2 scope).

## Direct truncated-Fock-D optimization in the two-sector family (C4)

*(filled from `results/optimization.json` after the optimization batch)*

## Quadrature, IR-cutoff and branch audits (C6)

*(filled from `results/sensitivity.json` and `results/xspace_check.json`)*

- Branch check headline: direct Abel-regularized x-space Klein–Gordon
  integrals reproduce the spectral overlaps to ≤ 3×10⁻⁸ relative in both
  sectors (pre-run validation; final table in `results/xspace_check.json`).
