# Meta AI M1 — independent covariance and direct-D cross-check

## Purpose

Independently verify the O2b1 covariance inputs and the leading direct-D result without modifying the frozen Claude/Kimi pipeline.

This is a deliberately narrow test of Meta AI. It is not a request to redesign the physics, optimize the detector family, or write a new project-wide implementation.

## Points

Evaluate exactly three points from `reviews/optimization/C_claude/o2b1_handoff/points.json`:

- `SRC`: canonical source detector;
- `L1`: best ranked O2b1 family-L candidate;
- `L2`: second ranked O2b1 family-L candidate.

Use the coordinates at full precision from `points.json`.

## Files supplied to Meta AI

1. this task file;
2. `reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py`;
3. `reviews/optimization/C_claude/o2b1_handoff/points.json`;
4. `reviews/optimization/C_claude/o2b1_handoff/smoke_expected.json`;
5. `reviews/optimization/C_claude/o2b1_handoff/C_O2B1_RANKING.csv`.

Meta AI must not edit the supplied files.

## Required stages

### M1.1 Smoke test

Run the frozen implementation for the pinned smoke point `SRC, nmax=100` and verify the values in `smoke_expected.json` within the tolerances already used by `o2b1_runner.py`.

If the smoke test fails, stop and report `SMOKE FAIL`.

### M1.2 Independent k-quadrature

Implement a second sector-integral routine independently. Do not call or copy `sector_integrals()` from the frozen core for this second routine.

Binding requirements:

- preserve the same packet definitions, Bogoliubov kernels, model parameters and integration limits;
- use the same linear `l` grid with `nl=6000`;
- use `kmax = 25 * max(aL, 1)` and `Lambda=0.5`;
- use a documented piecewise nonuniform `k` grid that is not the single `np.geomspace()` used by the frozen core;
- resolve the low-k region explicitly;
- run at two resolutions, approximately 4000 and 8000 total k nodes;
- use quadrature weights appropriate to the actual nonuniform nodes;
- do not tune grid boundaries to reproduce the reference numbers after seeing the results.

A recommended neutral construction is four contiguous segments with duplicated endpoints removed:

1. `[Lambda, max(2*Lambda, 0.1*aL)]`, dense linear grid;
2. to `aL`, mixed linear or logarithmic grid;
3. to `5*aL`, logarithmic grid;
4. to `25*aL`, logarithmic tail;

with documented node allocations and convergence under doubling. An alternative piecewise construction is allowed if fully documented.

### M1.3 Componentwise covariance comparison

For `SRC`, `L1`, and `L2`:

1. compute the reference covariances using the frozen geometric-grid implementation at `nl=6000, nk=4000`;
2. compute the independent piecewise-grid covariances at both resolutions;
3. report both 2x2 matrices `sigma_ent` and `sigma_sep`;
4. report componentwise signed differences and maximum absolute component difference;
5. report minimum ordinary eigenvalues and `sqrt(det sigma)`;
6. report fidelity and corrected Gaussian QCB/2.

Do not compare only rounded fidelity values.

### M1.4 Direct-D propagation

For `SRC` and `L1` only, construct projected, unnormalized Fock matrices at `nmax=1000` from:

- the frozen geometric-grid covariance;
- the higher-resolution independent piecewise-grid covariance.

Use the supplied frozen Fock functions. Do not renormalize after truncation.

Report:

- retained traces;
- `D_N`;
- `p_N=(1-D_N)/2`;
- absolute difference in `p_N` between the two quadratures.

This difference is the proposed covariance cross-check tolerance in p-units for O2b1. It is a numerical cross-check, not a rigorous global error bound.

### M1.5 Reference comparison

Only after all independent calculations are complete, compare against the existing O2b1 values:

- SRC `p_1000 = 0.10100565601651268`;
- L1 `p_1000 = 0.07812501810223471`;
- L2 `p_1000 = 0.07815715126318534`.

A mismatch must be reported, not hidden by changing the grid or formulas.

## Required assertions

- all matrices finite and real symmetric;
- positive definite;
- `det(sigma) >= 1`;
- no state renormalization after Fock truncation;
- retained traces recorded;
- Fuchs–van de Graaf bounds checked;
- `p_N <= QCB/2` with the available truncation allowance;
- convergence from the lower to higher piecewise resolution reported.

## Required outputs

Create exactly:

1. `M_META_XCHECK.py` — self-contained executable code;
2. `M_META_XCHECK_RESULTS.csv` — one row per point, method and resolution;
3. `M_META_XCHECK_MATRICES.json` — full covariance matrices and componentwise differences;
4. `M_META_XCHECK_REPORT.md` — methods, results, discrepancies and limitations;
5. `M_META_XCHECK_ENVIRONMENT.md` — Python, NumPy, SciPy, runtime and memory notes.

## Verdict

End the report with exactly one:

- `META XCHECK PASS`
- `META XCHECK PASS WITH NUMERICAL CAVEATS`
- `META XCHECK FAIL`
- `META COULD NOT EXECUTE`

## Stop condition

Stop after the five files. Do not evaluate L3–L5, M1–M2 or C24. Do not run `nmax=1400`. Do not optimize any parameter. Do not alter the frozen implementation or the O2b1 ranking files.