# Claude O2a2 — boundary and periodic-seam closure

## Purpose

O2a located a strong low-acceleration covariance-level family-L valley, but two issues remain before any Fock ranking:

1. the phase refinement was clipped independently at `-pi` and `+pi` instead of treating phase periodically;
2. a competitive valley point lies very close to the lower `aL` boundary while magnitude and phase increase together, so one-dimensional profiles do not exclude a correlated continuation below `aL=4.5`.

This task is a small covariance-only closure test. Do not perform Fock construction, trace distance or Helstrom evaluation.

## Work branch and output directory

Work only on:

`ai/C-two-sector-o2a2-boundary-closure-v01`

Write only to:

`reviews/optimization/C_claude/o2a2/`

Read first:

- `reviews/optimization/C_claude/o2a/C_O2A_REPORT.md`
- `reviews/optimization/C_claude/o2a/C_O2A_SHORTLIST.csv`
- `reviews/optimization/C_claude/o2a/C_O2A_PROJECT_AUDIT.md`
- GitHub issue #6

Do not modify O1 or O2a outputs.

## Binding phase convention

Represent phase canonically in `[-pi, pi)` and use circular phase arithmetic everywhere:

- `wrap(phi) = ((phi + pi) mod (2*pi)) - pi`;
- circular distance `dphi(phi1, phi2) = abs(wrap(phi1 - phi2))`;
- refinement steps crossing `+pi` or `-pi` must wrap, not clip;
- profile points must also wrap;
- deduplication must use circular distance.

Explicitly re-refine the O2a seam/profile point equivalent to approximately:

- `(aL=4.5, mag=1.9781, phase=+3.0666)`.

The exact `phase=-pi` and `phase=+pi` representations must not be counted as distinct candidates.

## Targeted joint boundary scan

Use a single wrapped family-L closure domain large enough to test correlated continuation:

- `aL in [3.0, 6.0]`, step no larger than `0.125`;
- `magnitude in [1.50, 2.60]`, step no larger than `0.025`;
- wrapped phase arc covering both sides of the seam:
  - canonical phase in `[2.10, pi)` union `[-pi, -2.10]`;
  - angular spacing no larger than `0.04` radians.

Use geometric `k` quadrature and at least the O2a screening resolution:

- `nk >= 2000`;
- `nl >= 3000`;
- `kmax_fac = 25`;
- `lspan = 9`.

Cache sector integrals by acceleration.

## Refinement

1. Identify strict local lattice minima using periodic neighbours in the phase direction.
2. Keep at least the best 10 circularly distinct seeds.
3. Add mandatory seeds:
   - O2a leader `(4.75, 1.8265625, 2.6404351)`;
   - O2a near-boundary candidate `(4.515625, 1.9234375, 2.7649463)`;
   - wrapped seam/profile point `(4.5, 1.978125, 3.0665927)`;
   - O2a second valley candidate `(4.984375, 1.7484375, 2.5844050)`.
4. Perform at least four joint `3x3x3` shrinking-grid rounds with wrapped phase.
5. Deduplicate using circular phase distance.

## Required diagnostics

For every retained refined candidate:

1. Compute fidelity, corrected Gaussian QCB, the fidelity-derived Helstrom interval, ordinary covariance eigenvalues and symplectic eigenvalues.
2. Recompute with production quadrature (`nk=4000`, `nl=6000`).
3. Evaluate phase zero and the wrapped mirror `wrap(-phase)`.
4. Produce one-dimensional wrapped profiles in `aL`, magnitude and phase.
5. Report exact and near-boundary status for `aL` and magnitude. The phase seam is not a physical boundary.
6. Add a joint boundary test:
   - compare the best candidate with all grid/refinement candidates having `aL <= 3.25`;
   - compare with all candidates having `magnitude >= 2.50`;
   - report whether fidelity is still decreasing toward either outer boundary.
7. Verify positivity and `sqrt(det(sigma)) >= 1` for both states.

## Revised shortlist for O2b

Create exactly eight physically distinct candidates in `C_O2A2_SHORTLIST.csv`:

- four circularly distinct family-L candidates, including the best located candidate and valley diversity points;
- two family-M candidates copied with provenance from O2a;
- the continuity candidate near `aL=24` copied with provenance from O2a;
- one additional diversity candidate, chosen by an explicit rule.

Do not include both sides of the same periodic seam as separate candidates.

The canonical source detector and prior Stage 1A point are controls for O2b and should be listed in the report, but they do not need to consume the eight shortlist slots.

## Decision rule

End with exactly one status:

- `DOMAIN CLOSED FOR O2B` — the best retained family-L candidate is not exact/near the `aL` or magnitude outer boundaries, and no boundary subset shows a continuing decrease;
- `BOUNDARY STILL OPEN` — a competitive candidate remains on/near an outer boundary or the joint scan still decreases toward it.

Do not claim an exact, family or global optimum.

## Required outputs

Create exactly six files:

1. `C_O2A2_CLOSE.py`
2. `C_O2A2_ALL_RESULTS.csv`
3. `C_O2A2_SHORTLIST.csv`
4. `C_O2A2_REPORT.md`
5. `C_O2A2_PARAMS.json`
6. `C_O2A2_ENVIRONMENT.md`

The script must generate both CSV files directly and assert their row counts.

## Stop condition

After writing the six files, stop. Do not begin Fock-space O2b calculations.
