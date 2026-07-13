# C_O2A environment

- Reviewer ID: C (Claude, Anthropic; session model `claude-fable-5`)
- Date: 2026-07-13
- Branch: `ai/C-two-sector-o2a-local-refinement-v01`
- Task: `reviews/optimization/tasks/C_O2A_LOCAL_COVARIANCE_REFINEMENT.md`
  (covariance-level only; no Fock, no trace distance)

## Software

- Python 3.11.15 (Linux x86_64, 4 vCPU container)
- numpy 2.4.6, scipy 1.17.1 (scipy-openblas)
- Deterministic (no seeds needed); bit-reproducible up to BLAS reduction
  order.

## Code provenance

`C_O2A_REFINE.py` copies the physics functions verbatim from the accepted
Stage 1A corrected pipeline (`reviews/stage1a/C_claude/code/core.py`,
geometric k-grid) and the Stage 1A benchmark-validated QCB routine
(normalization per Kimi G1d). Response to O1 audit item 6: physicality is
now asserted through **both** the symplectic eigenvalue (√det σ ≥ 1) and
positive definiteness via the minimum ordinary eigenvalue of each covariance
matrix, recorded per row. Response to audit item 7: **every** kept candidate
(not a construction-order prefix) is re-evaluated with production
quadrature.

## Run

```
cd reviews/optimization/C_claude/o2a
python3 C_O2A_REFINE.py
```

- Wall time: ~30–40 minutes on this container (dominated by per-acceleration
  sector integrals for refinement/profile accelerations and by production
  re-evaluations of every kept candidate).
- Peak memory < 1.5 GB.
- All parameters in `C_O2A_PARAMS.json`; both CSVs written directly by the
  script with hard row-count assertions; the script ends with an explicit
  stop message (no Fock/O2b work).
