# Kimi C2b — Correction of the Claude-package audit

## Scope

Your C2 audit is not accepted in its current form. This is a focused correction task. Preserve all C2 files unchanged and write only to:

`reviews/stage1a/K_kimi/c2b/`

Work only on branch:

`ai/K-stage1a-kimi-c2b-correction-v01`

Do not begin Stage 1B.

## Blocking corrections

### 1. Retract the false purity-factor criticism

The tail bound used by Claude is the direct Markov/Chernoff inequality

`Pr[n > nmax] <= z^(-(nmax+1)) Tr[rho z^n]`.

It does not require a factor `sqrt(Tr(rho^2))`.

Your asserted inequality

`Tr(rho Pi) <= sqrt(Tr(rho^2)) ||Pi||_infty`

is false; for example take `rho=I/d` and `Pi=I`.

Re-audit Claude's tail certificate from first principles:

1. derive the photon-number generating function domain;
2. derive the Markov tail bound term by term;
3. verify the projector convention and actual unnormalized projected states;
4. verify the constants in the gentle-measurement step;
5. state separately what is rigorous and what remains conditional on covariance/quadrature inputs.

Do not introduce any purity factor unless you prove a valid alternative bound.

### 2. Fix and actually execute the fidelity-versus-trace-distance scan

The C2 script initialized minima with zero and therefore could not update them. Correct this using `np.inf`.

For the source detector, evaluate both fidelity and direct Helstrom error on the same acceleration grid:

- coarse: `aL = 20, 22, ..., 50`;
- refined: spacing `<=0.25` over the best basin.

Use identical covariance and Fock settings for every point. Report the acceleration minimizing each objective.

For the reweighted family, do not infer a full-family fidelity optimum from seven hand-picked points. At minimum perform a common-domain local grid over:

- `aL in [24, 32]` with step `<=0.5`;
- magnitude `|cA/cB| in [1.04, 1.14]` with step `<=0.01`;
- phase `in [0, 0.20]` with step `<=0.025`.

Use cheap fidelity for all points and direct trace distance at sufficient cutoff for all finalists and a dense neighborhood. State clearly whether the two objectives locate the same basin, not whether they are mathematically identical.

### 3. Extend the optimizer below the current boundary

Claude's half-step table and your own C2 result both drift to lower acceleration. Extend the direct-D search at least to `aL=24`.

Determine whether:

- the optimum remains near 28;
- it moves materially below 28;
- the phase remains nonzero after refinement;
- the 14.8% improvement remains stable.

Evaluate final contenders at at least two large Fock cutoffs. Do not call a boundary point an interior optimum.

### 4. Use one physical configuration for cutoff convergence

At the final source point and at the final reweighted candidate, compute the cutoff series with identical covariance matrices at:

`nmax = 600, 800, 1000, 1400, 1800, 2200`

Do not mix values from different accelerations or older implementations.

### 5. Generate every output directly from the submitted script

The script must write the CSV and all numerical tables. Do not manually assemble rows.

Add internal assertions for:

- physicality;
- Hermiticity;
- traces;
- Fuchs–van de Graaf bounds;
- `p_H <= Q/2`;
- finite and nonnegative objective values.

### 6. Flag Claude's metadata bug

In Claude's `run_all.py`, `coarse_grid.best` stores the coarse best `D` together with refined coordinates. Confirm this mismatch and classify its impact. Do not confuse it with the separately stored refinement/final results.

## Required outputs

Create exactly:

- `K_C2B_CORRECTION_REPORT.md`
- `K_C2B_RESULTS.csv`
- `K_C2B_CHECK.py`
- `K_C2B_ERROR_BUDGET.md`
- `K_C2B_ENVIRONMENT.md`

The Python script must generate `K_C2B_RESULTS.csv` directly.

## Final verdict

Choose exactly one:

- `CLAUDE PACKAGE CONFIRMED WITH CORRECTED AUDIT`
- `CLAUDE PACKAGE QUALITATIVELY CONFIRMED, OPTIMUM STILL PROVISIONAL`
- `CLAUDE PACKAGE NOT CONFIRMED`

Stop after writing the five files.
