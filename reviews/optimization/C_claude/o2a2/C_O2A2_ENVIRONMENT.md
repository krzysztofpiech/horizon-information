# C_O2A2 environment

- Reviewer ID: C (Claude, Anthropic; session model `claude-fable-5`)
- Date: 2026-07-13
- Branch: `ai/C-two-sector-o2a2-boundary-closure-v01`
- Task: `reviews/optimization/tasks/C_O2A2_BOUNDARY_AND_SEAM_CLOSURE.md`
  (covariance-level closure test; no Fock, no trace distance)

## Software

- Python 3.11.15 (Linux x86_64, 4 vCPU container)
- numpy 2.4.6, scipy 1.17.1 (scipy-openblas)
- Deterministic; no seeds; bit-reproducible up to BLAS reduction order.

## Code provenance and audit responses

`C_O2A2_CLOSE.py` copies the physics verbatim from the accepted Stage 1A
corrected pipeline (geometric k-grid; QCB per Stage 1A / Kimi G1d).
O2a audit corrections implemented:

1. **Periodic phase everywhere:** canonical representation [−π, π);
   `wrap()` and circular distance used in refinement steps (never clipped in
   phase), profiles, deduplication and the shortlist duplicate assertion.
   The scan arc is parameterized by unwrapped θ ∈ [2.10, 2π−2.10] so the seam
   ±π is *interior* to the grid array and needs no special-casing.
2. **Joint boundary closure:** single joint scan over aL ∈ [3.0, 6.0] ×
   mag ∈ [1.50, 2.60] × the seam-crossing phase arc, plus an explicit slab
   test (aL ≤ 3.25, mag ≥ 2.50) and boundary-column trend reporting feeding
   the mandated verdict line.
3. The O2a seam/profile point is re-refined from its wrapped representation
   (4.5, 1.9781, +3.0666) as a mandatory seed.

## Run

```
cd reviews/optimization/C_claude/o2a2
python3 C_O2A2_CLOSE.py
```

- Wall time: ~12–18 minutes on this container.
- Peak memory < 1.5 GB.
- Both CSVs are generated directly by the script with hard row-count
  assertions; the script prints exactly one verdict line
  (`DOMAIN CLOSED FOR O2B` or `BOUNDARY STILL OPEN`) and a stop message.
