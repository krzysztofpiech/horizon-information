# Internal numerical tolerances for Phase A

These thresholds are internal diagnostics, not publication-grade certification.

## Source-paper pipeline

- Fidelity curves: internal grid-refinement stability better than `5e-3`.
- Unruh occupation: relative stability below `2%` away from values smaller than `1e-10`.
- Fidelity-derived bounds: numerical consistency better than `5e-4` once covariance matrices are fixed.

## Gaussian discrimination

- QCB: convergence under its internal minimization grid better than `1e-3`.
- Truncated-Fock trace distance: demonstrate convergence over at least three cutoffs.
- Any claimed improvement over equal weighting must exceed the combined numerical uncertainty.

## Optimization

- Refine magnitude and phase grids by at least a factor of two.
- Plot or tabulate the objective near the best candidate.
- Check that the candidate is not a grid-boundary artefact.
