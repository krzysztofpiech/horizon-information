# Kimi Stage 1A — G1c Nonuniform-Grid Recheck

## Context

Your first audit independently reproduced Claude's fixed-uniform-grid implementation. Gemini G1b subsequently demonstrated that a fixed-size uniform `k` grid over the acceleration-dependent UV interval is not converged. Two independent nonuniform grids agree closely and produce different source covariance data, especially at high acceleration and measurably near the `s=3` sweet spot.

This task does not invalidate your formula audit. It rechecks the numerical conclusions using converged quadrature.

## Binding scope

Do not repeat the literature audit or the full Stage 1A review. Perform only the numerical recheck below.

## Required corrections

1. Replace the uniform `k=np.linspace(...)` grid with both:
   - logarithmic/geometric grid;
   - piecewise grid with 70% of points on `[0.5,10.5]` and 30% on the remaining UV tail.
2. Use the authors' piecewise UV cutoffs from the Zenodo notebook rather than `kmax=60*a` for the principal comparison.
3. Use `N_l=4000` and `N_k=4000,8000`.
4. Fix the archived executable-code error in which `tD(...)`, a scalar, is unpacked as `D14, _`.
5. Do not state that Mathematica `NIntegrate` numerically equals a Python result unless the notebook was actually executed and its numeric output recorded. Reading identical formulas is a formula audit, not a numerical comparison.

## Task K1 — source covariance recheck

At `a=20, 34.375, 35, 50, 100`, compute with both nonuniform grids:

- `I_A`, `I_B`, `J_A`, `J_B`, `U_A`, `U_B`;
- `alpha`, `alphaPrime`, `beta`, `betaPrime`, `nU`;
- covariance matrices for `s=3`;
- fidelity and Fuchs–van de Graaf bounds;
- physicality determinants.

Report the `N_k=4000 -> 8000` drift and the difference between logarithmic and piecewise grids.

## Task K2 — corrected discrimination at the sweet spot

Using the converged sector data at `a=34.375`, recompute:

- Gaussian QCB;
- truncated-Fock trace distance and Helstrom error at `nmax=600,1000,1400`;
- trace deficit and covariance-reconstruction error without renormalizing away discarded probability mass.

Call this a `numerically converged truncated-Fock estimate`, not an exact infinite-dimensional value.

## Task K3 — corrected reweighting check

At phase zero, evaluate `cA/cB` on at least:

`0.9, 1.0, 1.05, 1.10, 1.15, 1.20, 1.30`.

Use converged sector data. Compute cheap objectives for all points and direct trace distance at least at `1.0`, the best cheap-objective candidate, and its two nearest neighbours.

Report whether:

- a strictly improving point over equal weights remains;
- the optimum remains near `1.1`;
- the size of the improvement changes materially.

## Required outputs

Write only to:

`reviews/stage1a/K_kimi/g1c/`

Return:

- `K_G1C_REPORT.md`
- `K_G1C_RESULTS.csv`
- `K_G1C_RECHECK.py`
- `K_G1C_ENVIRONMENT.md`

## Verdict vocabulary

Choose one:

- `CONFIRMED AFTER NONUNIFORM RECHECK`
- `QUALITATIVELY CONFIRMED, NUMBERS CORRECTED`
- `NOT CONFIRMED`

Do not edit the original Kimi audit files; preserve them as v01 history.
