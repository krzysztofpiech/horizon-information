# Project audit — Claude O2a2 boundary and seam closure

**Branch audited:** `ai/C-two-sector-o2a2-boundary-closure-v01`  
**Status:** **PASS — DOMAIN CLOSED FOR O2B AT THE COVARIANCE-SCREENING LEVEL**  
**Date:** 2026-07-13

## Accepted findings

1. Phase is handled periodically with canonical wrapping to `[-pi, pi)` and circular distance in refinement, profiling, deduplication and shortlist checks.
2. The seam-crossing scan is parameterized by an unwrapped angle, so `+pi/-pi` is an interior line rather than an artificial wall.
3. The joint closure domain covers `aL in [3,6]`, magnitude in `[1.5,2.6]`, and the seam-crossing family-L phase arc.
4. The reported row counts are consistent with the repository files: `62,819` data rows in `C_O2A2_ALL_RESULTS.csv` and exactly `8` shortlist rows.
5. The best located covariance-level family-L candidate in this domain is approximately
   - `aL = 4.7890625`
   - `|cA/cB| = 1.8140625`
   - `phase = 2.6382191`
   - `F = 0.14171246`
   - `QCB/2 = 0.13715261`
6. Boundary slab values and boundary-column trends move away from, rather than toward, the outer `aL=3` and magnitude `2.6` boundaries.
7. The former negative-phase seam candidate is a periodic shoulder of the same valley, not a separate physical basin.
8. Screening and production covariance quadratures agree at the refined family-L points to about `1.1e-7` in fidelity.

## Claim restriction

`DOMAIN CLOSED FOR O2B` means only that the stated covariance-level screening domain is adequate for selecting direct-trace-distance finalists. It is not a proof of a global optimum of the detector family and it does not establish that family L beats the source detector in Helstrom error.

The allowable wording remains:

- `best located covariance-level candidate in the stated closure domain`;
- `family-L candidate valley`;
- `domain closed for direct-D ranking`.

## Items to recompute in O2b

- Recompute production covariance matrices for all eight shortlist points from their coordinates; do not rely on rounded copied O2a values for the two M points and the continuity anchor.
- Include the canonical source point and the Stage 1A candidate as external controls.
- Use unnormalized projected Fock states; never renormalize after truncation.
- Report direct trace-distance estimates as `truncated-Fock direct-D estimates` until final tail certification.
- Separate ranking convergence from the later rigorous Fock-tail certificate and from covariance-quadrature uncertainty.

## Decision

Proceed to a moderate-cutoff direct-D ranking stage. Final high-cutoff certification and local direct-D refinement should be a separate task after the ranking is inspected.
