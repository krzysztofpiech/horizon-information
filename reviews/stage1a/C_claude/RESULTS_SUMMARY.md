# Results Summary — Task C author package (corrected numbers)

All values are *numerically converged truncated-Fock estimates with certified
truncation error* (`DERIVATION_NOTES.md` §3–4) at N = 6, Λ = c/2L, s = 3,
units c = L = 1, computed with the **audit-corrected geometric k-quadrature**
(`DERIVATION_NOTES.md` §6a; validated against the notebook-translation
adaptive-quadrature reference to ≤ 8×10⁻⁶ over aL ∈ [2, 100]). Raw data:
`results/*.json`; hashes: `results/SHA256SUMS.txt`.

**Provisional (pre-correction) values are superseded**: the uniform k-grid of
commit `bd7d633` carried a systematic quadrature error of order 5×10⁻³ in F
and D at the sweet spot (up to 6.5×10⁻² in F at aL = 100), discovered by this
package's own sensitivity audit and confirmed by the notebook-method
reference (`AUTHOR_RESPONSE.md` §C3, §C6.3).

## Preliminary reproduction of the paper's pipeline (corrected)

Grid minima: F(s=1) = 0.8210 (aL = 18), F(s=2) = 0.4204 (aL = 25),
F(s=3) = 0.1920 (aL = 35); ⟨n̂⟩_U from 6.2×10⁻²³ (aL = 0.1) to 1.22
(aL = 100). Consistent with the paper's Figs. 4–5 within figure-reading
accuracy; the paper's own aVals sample the minimum region at ΔaL = 5.

## Refined source-detector working point (C6.5)

Golden-section refinement of the fidelity minimum:

- **aL\* = 38.7005** (provisional uniform-grid value 34.375/34.244 was an
  artifact of the quadrature error; the corrected F(aL) basin is flat over
  ≈ 35–50)
- **F\* = 0.191240**
- fidelity window on p: **[0.050345, 0.218655]** (paper's p ≲ 0.22 confirmed
  as the F₊ endpoint)
- Gaussian QCB: **p ≤ 0.173550**
- overlaps: |α| = 0.506989, |β| = 0.546897, α′ = β′ = 0.082331 (the equality
  is the notebook's own symmetry statement, reproduced numerically),
  ⟨n̂⟩_U = 0.477685

## Fock-truncation convergence at the source detector, aL\* (C5)

| n_max | D | p | certified |ΔD| bound | cov err (abs) | cov err (rel) |
|---|---|---|---|---|---|
| 200 | 0.76717198 | 0.11641401 | 1.15 | 2.9e+01 | 1.8e-01 |
| 400 | 0.79644743 | 0.10177628 | 3.9e-01 | 3.4e+00 | 2.1e-02 |
| 600 | 0.79789951 | 0.10105024 | 1.2e-01 | 3.5e-01 | 2.2e-03 |
| 800 | 0.79798337 | 0.10100832 | 3.7e-02 | 3.5e-02 | 2.1e-04 |
| 1000 | 0.79798869 | 0.10100566 | 1.1e-02 | 3.4e-03 | 2.1e-05 |
| 1200 | 0.79798904 | 0.10100548 | 3.3e-03 | 3.2e-04 | 2.0e-06 |
| 1400 | 0.79798907 | 0.10100547 | 9.7e-04 | 3.0e-05 | 1.9e-07 |
| 1800 | 0.79798907 | 0.10100546 | 8.4e-05 | — | — |
| 2200 | 0.79798907 | 0.10100546 | **7.3e-06** | — | — |

**Certified statement:** at the corrected working point the source-detector
Helstrom error estimate is
**p = 0.101005 ± 0.000004 (truncation-certified)**,
conditional on covariance inputs whose quadrature is validated at the
≤ 8×10⁻⁶ level against an independent adaptive-quadrature implementation of
the authors' own integration scheme. The fidelity window at the same point
spans [0.0503, 0.2187] — a factor 4.3 — and the QCB gives 0.1736; the
truncated-Fock estimate halves the paper's headline bound.

## Direct truncated-Fock-D optimization, two-sector family (C4)

Deterministic coarse scan (31×12×6 over |c_A/c_B| × phase × aL, n_max = 400)
+ three shrinking-grid refinement rounds (n_max = 800) + final certified
evaluations (n_max = 2200):

| configuration | aL | \|c_A/c_B\| | phase | D | p |
|---|---|---|---|---|---|
| source, its own best aL (F-min) | 38.700 | 1 | 0 | 0.7979891 ± 7.2e-6 | **0.1010055 ± 3.6e-6** |
| source at the D-opt aL | 28.250 | 1 | 0 | 0.7909279 ± 8.4e-6 | 0.1045361 ± 4.2e-6 |
| **direct-D optimum** | 28.250 | 1.0875 | 0.0654 | 0.8278211 ± 8.1e-6 | **0.0860895 ± 4.1e-6** |

- **Improvement:** p drops from 0.101006 (source at its best) to 0.086090 —
  **Δp = 0.014916, a 14.8 % relative reduction**, exceeding all stated
  numerical uncertainties by more than three orders of magnitude.
  S1A-004/S1A-006 are supported with direct exact-D evidence; S1A-005 is
  **corrected**, see below.
- **The provisional candidate (c_A = 1.1, phase 0, at the F-min aL) was not
  the family optimum.** The direct-D optimum jointly moves the acceleration
  working point (aL ≈ 28.2, not ≈ 38.7) and the weights; the fidelity-minimal
  aL and the D-maximal aL differ by ΔaL ≈ 10. Fidelity is a useful but
  *misplaced* proxy for selecting the operating acceleration.
- **Optimum uncertainty (grid stability, `TOLERANCES.md`):** half-step
  neighbourhood spread in D is 3.2×10⁻⁴ with the argmax drifting one
  half-step down in aL — the aL direction is flat; declared optimum
  aL = 28.2 ± 0.3, |c_A/c_B| = 1.088 ± 0.006, phase = 0.065 ± 0.033.
  The nonzero phase is a resolved feature: D(phase 0.0654) − D(phase 0) =
  +4.1×10⁻⁴ at n_max = 1800 (certificate 8.4×10⁻⁵), a shallow but genuine
  maximum.
- Fidelity/QCB rank the same candidate region but the exact-D objective was
  optimized directly, as required; no statement relies on proxy ranking.

## Quadrature, IR-cutoff and branch audits (C6)

- Post-correction doubling audit: |ΔD| ≤ 9×10⁻⁹ under doubling of each of
  nl, nk, kmax_fac, lspan (`results/sensitivity.json`) — the k-grid error of
  the provisional code (ΔD up to 1.2×10⁻²) is eliminated.
- Λ-scan (model-parameter sensitivity, not an error bar): F(aL\*) varies
  smoothly from 0.2019 (Λ = 0.4) to 0.1839 (Λ = 0.6); D correspondingly
  0.7886 → 0.8046.
- Branch convention: authors' notebook uses Mathematica `Power` (principal
  branch) — confirmed from their code; independently confirmed by the
  Abel-regularized x-space Klein–Gordon integrals at ≤ 3.8×10⁻⁸ relative in
  both sectors (`results/xspace_check.json`).
- Notebook-translation comparison (`results/notebook_comparison.json`):
  corrected pipeline vs authors'-method reference ≤ 8×10⁻⁶ over aL ∈ [2, 100];
  pre-correction discrepancies were 6.7×10⁻³ (aL = 34.2) and 6.5×10⁻²
  (aL = 100).

## One-line correction history

bd7d633 (provisional): p_source ≈ 0.1045 at aL ≈ 34.4, candidate 0.0943 →
**this package (corrected):** p_source = 0.101006 ± 4×10⁻⁶ at aL\* = 38.70;
direct-D family optimum p = 0.086090 ± 4×10⁻⁶ at (aL 28.25, mag 1.0875,
phase 0.065). Qualitative conclusions survive; every headline number moved by
more than its provisional error bars would have suggested — which is exactly
why the Stage 1A audit was needed.
