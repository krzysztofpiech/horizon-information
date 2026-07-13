# Claude O2a — Targeted local covariance refinement before Fock ranking

## Purpose

O1 identified two covariance-level candidate families but did not fully refine them and searched only the positive-phase half-plane. O2a is a small, deterministic covariance-only task that produces a defensible shortlist for later direct-Fock ranking.

Do **not** perform Fock-space construction, trace distance, Helstrom-error evaluation or manuscript drafting in this task.

## Work branch and output directory

Work only on:

`ai/C-two-sector-o2a-local-refinement-v01`

Write only to:

`reviews/optimization/C_claude/o2a/`

Read first:

- `reviews/optimization/C_claude/o1/C_O1_REPORT.md`
- `reviews/optimization/C_claude/o1/C_O1_FINALISTS.csv`
- `reviews/optimization/C_claude/o1/C_O1_PROJECT_AUDIT.md`
- GitHub issue #6

## Model and quadrature

Keep the frozen model:

- `N=6`
- `Lambda=0.5`
- `s=3`
- `cB=1`
- `cA=mag * exp(i phase)`

Use the accepted geometric-k covariance pipeline.

For local screening use at least:

- `nl=3000`
- `nk=2000`
- `kmax_fac=25`
- `lspan=9`

Re-evaluate every retained shortlist point with production quadrature:

- `nl=6000`
- `nk=4000`

## O2a.1 — Targeted signed-phase windows

Search three explicit windows. Include both endpoints and document exact grid counts.

### Window L+ — positive-phase low-acceleration family

- `aL in [4.5, 9.5]`
- `mag in [1.15, 2.20]`
- `phase in [1.0, pi]`

### Window L− — negative-phase counterpart

- `aL in [4.5, 9.5]`
- `mag in [1.15, 2.20]`
- `phase in [-pi, -1.0]`

### Window M — continuation near phase zero

- `aL in [9.0, 20.0]`
- `mag in [1.00, 1.40]`
- `phase in [-0.8, 0.8]`

Use a grid fine enough to locate basin geometry without excessive computation. Recommended initial spacings:

- `delta aL <= 0.25` in L windows and `<=0.5` in M;
- `delta mag <=0.025`;
- `delta phase <=0.05` radians.

Cache sector integrals by acceleration.

## O2a.2 — Local joint refinement

From each window retain at least five distinct grid basins after deduplication. Perform deterministic joint local refinement around them using shrinking three-dimensional grids or a documented bounded optimizer.

Mandatory seeds/checkpoints include:

- O1 basin 1 profile-improved seed near `(5.875, 1.50625, 2.2571)`;
- O1 basin 2 near `(6.0, 1.4625, 2.0126)`;
- O1 basin 11 near `(5.75, 1.59375, 2.6344)`;
- one lower-magnitude family-L point near basin 4 or 6;
- family-M points near O1 basins 3, 9 and 12;
- prior checkpoints `(24,1.11,0.05)` and `(28.25,1.0875,0.06545)` for comparison only.

Refinement must allow magnitude above `1.60`; do not clip family-L searches at the old O1 boundary.

## O2a.3 — Diagnostics

For every refined candidate:

1. compute fidelity and corrected QCB;
2. report the correct fidelity-derived Helstrom interval;
3. check positive definiteness of both covariance matrices via their minimum ordinary eigenvalues;
4. check `sqrt(det sigma) >= 1` for both states;
5. compare screening and production quadrature;
6. evaluate phase zero at the same `(aL,mag)`;
7. evaluate the phase-reflected point at the same `(aL,mag)`;
8. generate one-dimensional local profiles in all three coordinates;
9. flag exact and near-boundary points, where near-boundary means within one final refinement step.

## O2a.4 — Diversified shortlist for O2b

Produce exactly eight recommended candidates for future direct-Fock ranking:

- at least three from L+;
- at least one from L−, unless no negative-phase candidate is competitive within `Delta F <= 0.005` of the best L+ point;
- at least two from M;
- one prior `aL=24` continuity point;
- one additional diversity point selected by a clearly stated rule.

Do not select all eight solely by fidelity rank. Preserve valley and phase diversity.

## Claim restrictions

Allowed:

- `locally refined covariance-level candidate`;
- `best screening candidate in the stated window`;
- `recommended O2b shortlist`;
- `positive/negative phase window comparison`.

Forbidden:

- direct Helstrom improvement claim;
- exact/family/global optimum;
- final detector ranking;
- any Fock-derived number.

## Required outputs

Create exactly:

- `C_O2A_REFINE.py`
- `C_O2A_PARAMS.json`
- `C_O2A_ALL_RESULTS.csv`
- `C_O2A_SHORTLIST.csv`
- `C_O2A_REPORT.md`
- `C_O2A_ENVIRONMENT.md`

The script must generate both CSV files directly. Include row-count assertions and a final stop message.

## Stop condition

Stop after the six files are committed. Do not begin O2b and do not run any Fock-space calculation.
