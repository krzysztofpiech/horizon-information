# Task G — Gemini AI Studio: Phase A Blinded Independent Replication

## Binding instruction

This task supersedes earlier instructions requiring direct GitHub work or immediate comparison with Claude's numerical outputs.

Gemini AI Studio works locally and returns one ZIP. Do not attempt GitHub push, branch creation or repository synchronization.

## Purpose

Produce an independent numerical reconstruction before seeing another model's numerical arrays, claimed optimum or headline values.

## Required work

### A1. Source-paper reconstruction

Independently reconstruct, from the PDF and authors' Mathematica notebook:

- wave-packet normalizations;
- overlap integrals;
- covariance matrices;
- fidelity for `s = 1, 2, 3`;
- Unruh occupation;
- fidelity-derived error bounds.

Run the authors' notebook if the environment permits. If it cannot be executed, audit it cell by cell and translate it independently. State precisely which route was used.

### A2. Independent Gaussian discrimination

Using independently written code:

- compute the Gaussian quantum Chernoff bound;
- construct the two one-mode Gaussian density operators in a truncated Fock basis;
- estimate trace distance and the one-shot Helstrom error;
- test positivity, trace, covariance reconstruction and applicable inequalities;
- document cutoff convergence and distinguish diagnostics from rigorous bounds.

Do not describe a truncated result as mathematically exact.

### A3. Independent two-sector exploration

Parameterize the two orthogonal sectors of the source detector by relative magnitude and phase. Explore the landscape independently.

Do not assume in advance where an optimum or improving point lies. Report:

- best fidelity candidate found;
- best QCB candidate found;
- direct truncated-Fock trace-distance estimates on a smaller explicit grid;
- whether the equal-weight point appears stationary, near-optimal or materially improvable;
- stability under grid refinement.

### A4. Numerical diagnostics

Test sensitivity to:

- integration-grid density;
- upper integration limits;
- acceleration sampling;
- Fock cutoff;
- infrared cutoff;
- complex logarithm/branch convention in the left-moving sector.

Include sanity cases: `s=0`, small acceleration, large acceleration, Bob-only detector, and identical states.

## Required output

Return exactly one file:

`G_gemini_stage1a_phaseA_v01.zip`

with:

```text
G_gemini_stage1a_phaseA/
  REPLICATION_REPORT.md
  ENVIRONMENT.md
  RUN_INSTRUCTIONS.md
  INDEPENDENCE_STATEMENT.md
  code/
  results/
  figures/
  FIGURE_INDEX.md
  SHA256SUMS.txt
```

The report must not compare its values with Claude.

## Final Phase A verdict

Choose one:

- `INDEPENDENT PIPELINE REPRODUCED`
- `PARTIAL REPRODUCTION WITH IDENTIFIED DIFFERENCES`
- `REPRODUCTION FAILED`

## Phase B

After the project lead confirms that the Phase A archive is frozen, a separate comparison packet will be provided containing Claude's code, arrays and provisional claims.
