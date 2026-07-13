# Gemini Task G1b — Numerical Convergence of the Corrected Source Pipeline

## Purpose

Validate the numerical integration in `reproduce_source_v02.py`. Do not change the physical model and do not proceed to QCB, Fock-space calculations, trace distance, detector optimization, or figure production.

## Inputs

Use:

- the frozen arXiv v2 PDF;
- the frozen Mathematica notebook;
- `reproduce_source_v02.py`;
- `source_check_v02.csv`;
- `ATTEMPT_V02_AUDIT.md`.

## Required corrections

### 1. Chunk the k calculation

Rewrite the overlap calculation so that it processes `k` in chunks and does not construct the full `Nk x Nl` matrices at once. Results must be invariant under chunk size.

### 2. Test three k-integration schemes

At each control point use the source notebook's `omega_max` cutoff and compare:

1. uniform grid;
2. logarithmic/geometric grid beginning at `omega_cut = 0.5`;
3. a piecewise grid dense near the infrared cutoff and coarser in the tail.

For every scheme use at least `Nk = 2000, 4000, 8000`.

### 3. Test l-grid convergence

At `a = 35` and `a = 100`, compare at least:

- `Nl = 2000`;
- `Nl = 4000`;
- `Nl = 8000`.

### 4. Control points

Calculate only:

- `a = 20`;
- `a = 35`;
- `a = 50`;
- `a = 100`;
- optionally `a = 150` if runtime permits.

### 5. Recorded quantities

For every grid configuration save:

- `overlapA`, `overlapB`;
- `alpha`, `beta`;
- real and imaginary parts of `alphaPrime`, `betaPrime`;
- `nU`;
- fidelity for `s = 1, 2, 3`;
- `det(sigma_sep)` and `det(sigma_ent)` for each `s`;
- runtime;
- chunk size and grid type.

### 6. Acceptance criteria

Do not declare convergence unless, between the two finest credible calculations:

- relative change in `nU` is below `5e-3`;
- absolute change in each fidelity is below `5e-4`;
- covariance physicality holds;
- results are stable under chunk-size changes.

If the criteria are not met, report `NOT CONVERGED` and identify the direction of drift.

### 7. Terminology corrections

- State explicitly that the Alice sector is evaluated after the variable change `q = -k > 0`.
- Use “minimum among sampled points,” not “absolute minimum.”
- Do not use “perfect,” “pristine,” “exact,” or “machine-precision proof.”
- Do not compare with Claude until this task is frozen.

## Output

Return exactly:

- `G1b_convergence.py`
- `G1b_convergence_results.csv`
- `G1b_CONVERGENCE_REPORT.md`

The report must include a compact convergence table and one verdict:

- `CONVERGED WITHIN ACCEPTANCE CRITERIA`
- `PARTIALLY CONVERGED`
- `NOT CONVERGED`

Stop after producing these three files.
