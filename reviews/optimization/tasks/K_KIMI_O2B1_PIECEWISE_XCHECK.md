# Kimi K3 — independent piecewise-quadrature cross-check for O2b1

## Purpose

Independently verify the covariance inputs and the leading direct-D result from O2b1 using a second k-quadrature implementation. This is not a rerun of the existing O2b1 runner and not an optimization task.

Work only on branch:

`ai/K-o2b1-independent-piecewise-xcheck-v01`

Write only to:

`reviews/optimization/K_kimi/o2b1_piecewise_xcheck/`

Do not modify any frozen Claude/Kimi O2b1 files.

## Points

Evaluate exactly:

- `SRC`
- `L1`
- `L2`

Use full-precision coordinates from:

`reviews/optimization/C_claude/o2b1_handoff/points.json`

## Inputs

Read:

- `reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py`
- `reviews/optimization/C_claude/o2b1_handoff/points.json`
- `reviews/optimization/C_claude/o2b1_handoff/smoke_expected.json`
- `reviews/optimization/C_claude/o2b1_handoff/C_O2B1_RANKING.csv`
- `reviews/optimization/C_claude/o2b1_handoff/K_O2B1_STAGE2_DRIFT_REPORT.md`

## K3.1 Smoke test

Run the supplied smoke test for `SRC, nmax=100` before any new calculation. If it fails, stop with `KIMI PIECEWISE XCHECK SMOKE FAIL`.

## K3.2 Independent sector-integral implementation

Write a new sector-integral routine. Binding rules:

1. Do not call, wrap, or copy the body of `sector_integrals()` from the frozen core.
2. Preserve the same packet definitions, Bogoliubov kernels, model parameters, l-integration interval and covariance formulas.
3. Use the same linear l grid with `nl=6000`.
4. Use `Lambda=0.5` and `kmax=25*max(aL,1)`.
5. Use a documented piecewise nonuniform k grid, not one global `np.geomspace()`.
6. Resolve low k explicitly.
7. Run two independent resolutions of approximately 4000 and 8000 total k nodes.
8. Use trapezoidal weights on the actual nonuniform nodes.
9. Fix the grid design before comparing with the reference results; do not tune it afterward.

Recommended neutral four-segment grid, with duplicated endpoints removed:

- `[Lambda, max(2*Lambda, 0.1*aL)]`: dense linear;
- to `aL`: linear or logarithmic;
- to `5*aL`: logarithmic;
- to `25*aL`: logarithmic tail.

Document node allocations exactly.

## K3.3 Covariance comparison

For SRC, L1 and L2 calculate:

- frozen geometric-grid covariance (`nl=6000, nk=4000`);
- piecewise covariance at approximately 4000 nodes;
- piecewise covariance at approximately 8000 nodes.

For both `sigma_ent` and `sigma_sep`, report:

- full 2x2 matrices;
- signed componentwise differences against the frozen result;
- maximum absolute component difference;
- minimum ordinary eigenvalue;
- `sqrt(det sigma)`;
- fidelity;
- corrected QCB/2.

Do not report only rounded fidelity.

## K3.4 Direct-D propagation

For SRC and L1 only, use the supplied frozen Fock construction on:

- frozen geometric covariance;
- higher-resolution piecewise covariance.

At `nmax=1000`, record:

- retained traces;
- D_N;
- p_N=(1-D_N)/2;
- absolute difference in p_N between the two quadratures.

Do not renormalize projected states.

The maximum of the two p differences is the proposed `xcheck_tol_p` for O2b1. State clearly that it is a numerical cross-check tolerance, not a rigorous global error bound.

## K3.5 Blind-first rule

Save the independent piecewise results to an intermediate JSON before reading or comparing the existing numerical p values in the ranking CSV. Record a SHA-256 hash of that intermediate JSON. Only then perform the reference comparison.

Reference values to compare after the blind-first save:

- SRC p_1000 = 0.10100565601651268
- L1 p_1000 = 0.07812501810223471
- L2 p_1000 = 0.07815715126318534

Do not modify the grid after this comparison.

## Required assertions

- finite real symmetric covariance matrices;
- positive definiteness;
- det(sigma) >= 1;
- convergence from lower to higher piecewise resolution;
- no post-truncation renormalization;
- retained traces recorded;
- Fuchs–van de Graaf bounds;
- p_N <= QCB/2 with available tail allowance.

## Required outputs

Create exactly six files:

1. `K_PIECEWISE_XCHECK.py`
2. `K_PIECEWISE_XCHECK_RESULTS.csv`
3. `K_PIECEWISE_XCHECK_MATRICES.json`
4. `K_PIECEWISE_XCHECK_BLIND.json`
5. `K_PIECEWISE_XCHECK_REPORT.md`
6. `K_PIECEWISE_XCHECK_ENVIRONMENT.md`

The script must directly generate all data files. Do not assemble CSV or JSON manually.

## Verdict

End the report with exactly one:

- `KIMI PIECEWISE XCHECK PASS`
- `KIMI PIECEWISE XCHECK PASS WITH NUMERICAL CAVEATS`
- `KIMI PIECEWISE XCHECK FAIL`

## Stop condition

Stop after the six files. Do not evaluate other points, run nmax=1400, optimize parameters, alter the O2b1 ranking, or begin O2b2.