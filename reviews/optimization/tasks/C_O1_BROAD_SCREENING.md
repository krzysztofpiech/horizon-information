# Claude O1 — Broad screening below `aL=24`

## Purpose

Stage 1A is closed with `PASS WITH CORRECTIONS`. The source-detector result is accepted, and the existence of an improving two-sector detector is confirmed. The exact optimum over acceleration, magnitude and phase is unresolved because the best Kimi C2b candidate moved to the lower boundary `aL=24`.

This task is **screening only**. Do not perform large Fock diagonalizations or claim an optimum.

## Work branch and output location

Work only on:

`ai/C-two-sector-optimization-below24-v01`

Write only to:

`reviews/optimization/C_claude/o1/`

Do not alter the frozen Stage 1A packages.

## Read first

- `reviews/stage1a/STAGE1A_CROSS_MODEL_SYNTHESIS.md`
- `reviews/stage1a/STAGE1A_DECISION.md`
- `reviews/stage1a/K_kimi/c2b/C2B_PROJECT_AUDIT.md`
- GitHub issue #6

## Binding scope

Perform only a broad, cheap search using covariance-level objectives. Stop before direct Fock trace-distance evaluation.

### Parameter domain

Use the normalized family

`psi_R proportional to cA psi_A + cB psi_B`

with `cB=1` and `cA = magnitude * exp(i phase)`.

Initial finite screening domain:

- `aL` from `4` to `30` inclusive;
- magnitude from `0.60` to `1.60` inclusive;
- phase from `0` to `pi` inclusive.

Use a documented coarse grid fine enough to identify basins, followed by covariance-level local refinement around the best distinct basins. Preserve symmetry-related duplicates explicitly or justify their removal.

### Numerical method

1. Use geometric `k` quadrature.
2. For screening use at least:
   - `nk >= 2000`;
   - `nl >= 3000`;
   - `kmax_fac = 25`;
   - `lspan = 9`.
3. Recompute sector integrals once per acceleration and cache them.
4. Evaluate fidelity for the full grid.
5. Evaluate corrected Gaussian QCB for a diversified finalist set, not necessarily every grid point.
6. At the source point and at least five finalists, compare screening quadrature with production quadrature:
   - `nk = 4000`;
   - `nl = 6000`.
7. Include the known checkpoints:
   - source equal-weight point near `aL=38.7005` outside the screening interval;
   - Claude Stage 1A candidate near `(28.25, 1.0875, 0.06545)`;
   - Kimi C2b boundary candidate near `(24, 1.11, 0.05)`.

## Required analyses

1. Identify at least the best 20 **distinct** basins/candidates after removing near-duplicates.
2. Report whether the best candidate is on any boundary of the stated domain.
3. Report one-dimensional profiles through each leading basin in:
   - acceleration;
   - magnitude;
   - phase.
4. Compare phase-zero and phase-optimized fidelity/QCB at every leading basin.
5. Check physicality of all covariance matrices.
6. Use the correct fidelity-derived error interval:

`(1 - sqrt(1-F))/2 <= p_H <= sqrt(F)/2`.

7. Do not infer direct trace-distance ranking from fidelity or QCB ranking.

## Required outputs

Create exactly:

- `C_O1_SCREEN.py`
- `C_O1_ALL_RESULTS.csv`
- `C_O1_FINALISTS.csv`
- `C_O1_REPORT.md`
- `C_O1_PARAMS.json`
- `C_O1_ENVIRONMENT.md`

The script must generate both CSV files directly. Include explicit row counts and verify them in the report.

## Claim restrictions

Allowed wording:

- `best covariance-level screening candidate`;
- `candidate basin`;
- `boundary candidate`.

Forbidden wording:

- `exact optimum`;
- `family optimum`;
- `global optimum`;
- any final Helstrom error for a reweighted candidate.

## Stop condition

After writing the six files, stop. Do not run Fock-space direct-D evaluations. The project lead will select a small finalist set for O2.
