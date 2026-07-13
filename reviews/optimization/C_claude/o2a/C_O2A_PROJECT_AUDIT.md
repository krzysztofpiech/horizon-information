# Project audit of Claude O2a

**Date:** 2026-07-13  
**Branch audited:** `ai/C-two-sector-o2a-local-refinement-v01`  
**Status:** `PASS FOR CANDIDATE GENERATION; DOMAIN CLOSURE REQUIRED BEFORE FOCK RANKING`

## Accepted findings

1. The O2a package is structurally reproducible: the script generates the two CSV files, the reported row counts are consistent with the committed files, and exactly eight shortlist rows are present.
2. The low-acceleration family-L covariance basin is real at the tested resolution. Screening and production quadrature agree at approximately `1e-7` in fidelity for all retained candidates.
3. Positive definiteness and one-mode physicality are checked separately and pass throughout the evaluated set.
4. The covariance-level leader near `(aL, mag, phase) = (4.75, 1.8266, 2.6404)` is materially better in fidelity than the Stage 1A and C2b checkpoints.
5. No Fock or direct trace-distance claim is made; the report correctly treats all points as covariance-level candidates.

## Required corrections before O2b

### 1. Phase seam was not refined periodically

The refinement routine clips phase independently to each window. For the Lminus candidate at `phase=-pi`, the committed shortlist reports a one-dimensional profile minimum at approximately `phase=-3.21659`, with lower fidelity than the seam point. This value is outside the Lminus box but is physically equivalent modulo `2*pi` to approximately `phase=+3.06659`, which lies inside the positive half-plane.

Therefore:

- `phase=-pi` is periodic with `phase=+pi`, but the surrounding neighbourhood was not treated periodically;
- the statement that the seam candidate's mirror is itself is true only at the exact seam point, not for its local neighbourhood;
- the seam candidate must be re-refined with wrapped phase arithmetic and circular phase distance.

### 2. Joint lower-boundary closure is not established

The leading point is interior, but another competitive family-L candidate lies at `aL=4.515625`, only one final refinement step above the lower window edge, while simultaneously moving toward larger magnitude and phase. One-dimensional profiles at fixed values of the other coordinates do not exclude a correlated continuation of the curved valley below `aL=4.5` with larger magnitude.

A small joint covariance scan below `aL=4.5`, with magnitude extended beyond the current local values and phase wrapped around the seam, is required before claiming that the family-L floor is interior.

### 3. Shortlist contains a periodic duplicate

The Lminus seam entry is physically a representation of the same phase seam as a positive-phase point. It should not consume a separate diversity slot unless the wrapped local refinement produces a genuinely distinct candidate under circular phase distance.

## Allowed conclusion now

`O2a locates a strong low-acceleration covariance-level candidate family, with a current leader near (4.75, 1.83, 2.64). The family is suitable for further refinement, but its joint lower-acceleration boundary and phase seam are not yet closed.`

## Next step

Run the targeted covariance-only task `C_O2A2_BOUNDARY_AND_SEAM_CLOSURE.md`. Do not begin Fock ranking until that task either finds an interior wrapped basin or explicitly reports a remaining boundary candidate.
