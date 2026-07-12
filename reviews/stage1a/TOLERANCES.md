# Stage 1A Numerical Tolerances

These are provisional acceptance thresholds for the internal validation round. They do not replace publication-grade error certification.

## Source-paper pipeline

- Fidelity curves: absolute difference from Zenodo/source numerical data below `5e-3` over the tested grid, with no systematic shape mismatch.
- Unruh occupation: relative difference below `2%` away from values below `1e-10`; use absolute error there.
- Fidelity bounds: absolute difference below `5e-4` when derived from matched covariance data.

## Gaussian discrimination

- QCB upper estimate: independent implementations agree within `1e-3`.
- Truncated-Fock trace distance: two independent implementations agree within `2e-3` after each demonstrates cutoff convergence.
- Source-detector Helstrom estimate: agreement within `1e-3` is preferred; `2e-3` is acceptable with explained truncation/integration uncertainty.
- Reweighting improvement: the candidate must beat the equal-weight detector by more than the combined numerical uncertainty. A nominal change of `~0.010` should therefore be clearly resolvable.

## Optimization

- Exact-D optimum parameters must be stable under at least a twofold refinement of the magnitude and phase grids.
- The objective near the optimum must be plotted or tabulated to distinguish a stable minimum from a flat or boundary-driven feature.

Any failure of these thresholds results in `PASS WITH CORRECTIONS` or `FAIL`, depending on whether the qualitative conclusion survives.
