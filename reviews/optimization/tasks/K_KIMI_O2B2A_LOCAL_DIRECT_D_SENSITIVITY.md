# Kimi O2b2a — local direct-D sensitivity around L1 and L2

## Purpose

Determine whether the two best O2b1 candidates selected primarily through covariance-level fidelity are locally stationary for the actual truncated-Fock trace-distance objective.

This is a small sensitivity diagnostic, not continuous optimization and not final certification.

## Work branch

Work only on:

`ai/K-o2b2a-local-direct-d-sensitivity-v01`

Write only to:

`reviews/optimization/K_kimi/o2b2a_sensitivity/`

Do not modify the frozen O2b1 handoff, K3 cross-check, ranking or Stage 1A files.

## Inputs

Read:

- `reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py`
- `reviews/optimization/C_claude/o2b1_handoff/points.json`
- `reviews/optimization/C_claude/o2b1_handoff/C_O2B1_RANKING.csv`
- `reviews/optimization/K_kimi/o2b1_piecewise_xcheck/K3_PROJECT_AUDIT.md`

Use the exact L1 and L2 coordinates from `points.json`.

## Environment and physics

- Python 3.11;
- NumPy 2.4.6;
- SciPy 1.17.1;
- frozen core SHA-256 must equal `31c926fccb800abfea0bc466315913aa3d65531226e17c18e995539598ce26ea`;
- production geometric covariance quadrature: nl=6000, nk=4000, kmax_fac=25, lspan=9;
- projected, unnormalized Fock matrices;
- no post-truncation renormalization;
- nmax=600 only for this task.

Run the pinned smoke test first. Stop if it fails.

## Points to evaluate

For each center, L1 and L2, evaluate the center plus six one-coordinate neighbours:

1. `aL - 0.0625`
2. `aL + 0.0625`
3. `mag - 0.0125`
4. `mag + 0.0125`
5. `phase - 0.025`
6. `phase + 0.025`

Wrap phase canonically into `[-pi, pi)`.

Total: exactly 14 direct-D evaluations: seven for L1 and seven for L2.

Do not evaluate diagonal combinations. Do not launch coordinate descent or any adaptive search.

## Required calculations

For every point record:

- seed label (`L1` or `L2`);
- variation label (`center`, `a_minus`, `a_plus`, `mag_minus`, `mag_plus`, `phase_minus`, `phase_plus`);
- full coordinates;
- fidelity and QCB/2;
- retained traces;
- D_600;
- p_600=(1-D_600)/2;
- Markov tail bounds and gentle bound;
- minimum ordinary covariance eigenvalues and sqrt(det sigma).

Check:

- finite real symmetric covariance matrices;
- positive definiteness;
- det(sigma)>=1;
- Fuchs–van de Graaf interval;
- p_600 <= QCB/2 with truncation allowance;
- no renormalization.

## Decision rule

For each center calculate:

- best neighbour;
- `delta_p = p_neighbour - p_center`;
- whether the center is the best among its seven-point cross.

Use these labels:

- `LOCALLY STATIONARY ON TESTED CROSS` if no neighbour improves p by more than `2e-6`;
- `DIRECT-D DESCENT DETECTED` if at least one neighbour improves p by more than `2e-6`.

The 2e-6 threshold is a diagnostic threshold, not a final uncertainty bound.

If descent is detected, identify the improving coordinate and direction, but do not continue searching.

## Required outputs

Create exactly five files:

1. `K_O2B2A_SENSITIVITY.py`
2. `K_O2B2A_RESULTS.csv`
3. `K_O2B2A_REPORT.md`
4. `K_O2B2A_ENVIRONMENT.md`
5. `K_O2B2A_RUN_LOG.txt`

The script must generate the CSV directly. Include an assertion that there are exactly 14 data rows and exactly seven rows for each seed.

## Report verdict

End with exactly one:

- `BOTH CENTERS LOCALLY STATIONARY ON TESTED CROSS`
- `LOCAL DIRECT-D DESCENT FOUND`
- `SENSITIVITY TEST INCONCLUSIVE`

## Stop condition

Stop after the five files. Do not run nmax=1000 or 1400, do not evaluate diagonal points, do not optimize continuously, do not alter the ranking and do not begin final O2b2 certification.
