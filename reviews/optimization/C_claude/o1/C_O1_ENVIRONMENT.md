# C_O1 environment

- Reviewer ID: C (Claude, Anthropic; session model `claude-fable-5`)
- Date: 2026-07-13
- Branch: `ai/C-two-sector-optimization-below24-v01`
- Task: `reviews/optimization/tasks/C_O1_BROAD_SCREENING.md` (screening only)

## Software

- Python 3.11.15 (Linux x86_64, 4 vCPU container)
- numpy 2.4.6, scipy 1.17.1 (BLAS: scipy-openblas)
- No other dependencies; no stochastic components; bit-reproducible up to
  BLAS reduction order.

## Code provenance

Physics functions in `C_O1_SCREEN.py` are copied verbatim from the accepted
Stage 1A corrected package `reviews/stage1a/C_claude/code/core.py`
(branch `ai/C-stage1a-claude-author-response-v01`; Stage 1A decision
`PASS WITH CORRECTIONS`), including the geometric k-grid. The QCB routine is
the Stage 1A benchmark-validated implementation (normalization consistent
with the Kimi G1d correction). The frozen Stage 1A package is not modified.

## Run

```
cd reviews/optimization/C_claude/o1
python3 C_O1_SCREEN.py
```

- Wall time: ~17 minutes on this container (dominated by per-acceleration
  sector integrals; full covariance grid itself is negligible).
- Peak memory: < 1.5 GB (k-chunked Bogoliubov kernels at screening
  resolution).
- All parameters read from `C_O1_PARAMS.json`; both CSVs are written directly
  by the script; row counts are printed at the end of the run and quoted in
  `C_O1_REPORT.md`.

## Scope guard

Covariance-level objectives only (fidelity grid + QCB finalists). No
Fock-space construction or trace-distance evaluation is present in the
script, per the binding task scope.
