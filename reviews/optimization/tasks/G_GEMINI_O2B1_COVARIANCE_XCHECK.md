# Gemini G2 — independent O2b1 covariance and direct-D cross-check

## Purpose

Independently verify the O2b1 leading result without changing the frozen Claude/Kimi pipeline. This is a narrow numerical audit, not detector optimization and not a rewrite of the project.

## Work branch and output directory

Work from the imported branch:

`ai/G-o2b1-covariance-xcheck-v01`

Write new files only to:

`reviews/optimization/G_gemini/o2b1_xcheck/`

Do not modify frozen Stage 1A code, Claude's handoff package, Kimi's result files, O1/O2a/O2a2 files, or ranking CSVs.

## Required inputs

Read:

- `reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py`
- `reviews/optimization/C_claude/o2b1_handoff/points.json`
- `reviews/optimization/C_claude/o2b1_handoff/smoke_expected.json`
- `reviews/optimization/C_claude/o2b1_handoff/C_O2B1_RANKING.csv`
- `reviews/optimization/C_claude/o2b1_handoff/K_O2B1_STAGE2_DRIFT_REPORT.md`

Evaluate exactly three points at full precision from `points.json`:

- `SRC`
- `L1`
- `L2`

## G2.1 Smoke test

Using the frozen implementation, reproduce the pinned `SRC, nmax=100` smoke values with the tolerances used by `o2b1_runner.py`.

If it fails, stop and report `GEMINI SMOKE FAIL`.

## G2.2 Independent piecewise k quadrature

Implement a second `sector_integrals` routine independently. Do not call or copy the frozen `sector_integrals()` for this second routine.

Preserve exactly:

- packet definitions;
- Bogoliubov kernels;
- model parameters `N=6`, `Lambda=0.5`, `s=3`;
- linear l grid with `nl=6000`;
- `kmax = 25 * max(aL, 1)`;
- the same integration limits and normalization conventions.

Use a documented piecewise nonuniform k grid, not one global `np.geomspace()`. Resolve low k explicitly. Use two resolutions of approximately 4000 and 8000 total k nodes. Use integration weights appropriate to the actual nodes. Do not tune grid boundaries after seeing reference results.

A neutral suggested construction is four contiguous segments with duplicate endpoints removed:

1. `[Lambda, max(2*Lambda, 0.1*aL)]` — dense linear;
2. to `aL` — linear or logarithmic;
3. to `5*aL` — logarithmic;
4. to `25*aL` — logarithmic tail.

Document exact node allocations.

## G2.3 Componentwise covariance comparison

For `SRC`, `L1`, and `L2`:

1. recompute reference covariance matrices with the frozen geometric grid (`nl=6000`, `nk=4000`);
2. compute independent piecewise-grid matrices at both resolutions;
3. report full 2x2 `sigma_ent` and `sigma_sep` matrices;
4. report signed componentwise differences from the frozen geometric result;
5. report maximum absolute component difference;
6. report minimum ordinary eigenvalues and `sqrt(det sigma)`;
7. report fidelity and corrected Gaussian `QCB/2`;
8. report convergence from the lower to the higher piecewise resolution.

Do not compare only rounded fidelity values.

## G2.4 Direct-D propagation

For `SRC` and `L1` only, construct projected, unnormalized Fock matrices at `nmax=1000` using:

- frozen geometric-grid covariance;
- higher-resolution independent piecewise-grid covariance.

Use the supplied frozen Fock functions. Do not renormalize after truncation.

Report:

- retained traces;
- `D_N`;
- `p_N=(1-D_N)/2`;
- absolute difference in `p_N` between quadratures.

Define:

`xcheck_tol_p = max(abs(delta p_N) for SRC and L1)`.

This is a numerical cross-check tolerance, not a rigorous global error bound.

## G2.5 Reference comparison

Only after the independent calculations are complete, compare with:

- SRC `p_1000 = 0.10100565601651268`;
- L1 `p_1000 = 0.07812501810223471`;
- L2 `p_1000 = 0.07815715126318534`;
- L1 `p_1400 = 0.0781250049060157`.

A mismatch must be reported. Do not change the grid or formulas to force agreement.

## Required assertions

- all matrices finite, real and symmetric;
- positive definite;
- `det(sigma) >= 1`;
- phase coordinates match `points.json` canonically;
- no renormalization after Fock truncation;
- retained traces recorded;
- correct Fuchs–van de Graaf inequalities checked;
- `p_N <= QCB/2` with available truncation allowance;
- piecewise-grid convergence reported;
- all generated CSV/JSON files produced directly by the script, not assembled manually.

## Required outputs

Create exactly five files:

1. `G_GEMINI_XCHECK.py`
2. `G_GEMINI_XCHECK_RESULTS.csv`
3. `G_GEMINI_XCHECK_MATRICES.json`
4. `G_GEMINI_XCHECK_REPORT.md`
5. `G_GEMINI_XCHECK_ENVIRONMENT.md`

The report must state the computed `xcheck_tol_p` and end with exactly one verdict:

- `GEMINI XCHECK PASS`
- `GEMINI XCHECK PASS WITH NUMERICAL CAVEATS`
- `GEMINI XCHECK FAIL`
- `GEMINI COULD NOT EXECUTE`

## Stop condition

Stop after the five files. Do not evaluate L3–L5, M1, M2 or C24. Do not run `nmax=1400` except reading the published L1 reference value. Do not optimize parameters. Do not alter the frozen implementation or ranking files.