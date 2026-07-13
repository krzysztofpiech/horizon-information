# Task K — Kimi: Independent Mathematical and Code Audit

## Role

You are the independent auditor of Claude's provisional computational spot-check. Do not treat Claude's code as authoritative. Re-derive the critical formulas and implement the critical numerical path independently.

## Required setup

1. Read:
   - `reviews/REVIEW_PROTOCOL.md`
   - `reviews/CHANGELOG_FOR_REVIEWERS.md`
   - `reviews/stage1a/README.md`
   - `reviews/stage1a/SPOT_CHECK_MANIFEST.md`
   - the frozen source PDF in `01_source_paper/archive/`.
2. Inspect Claude's frozen commit only as an audit target:
   `bd7d633d6a6c56d633fad9aa5eb2c6da58a40e14`.
3. Create/use branch: `ai/K-stage1a-kimi-independent-audit-v01`.
4. Write only under: `reviews/stage1a/K_kimi/`.

## Required work

### K1. Equation audit

Verify independently:

- packet normalization from Eqs. (20)–(21) and Eq. (29);
- Bogoliubov coefficients and phase/branch convention in Eqs. (30)–(31), especially the left-moving sector;
- overlap and Unruh-noise integrals in Eqs. (24)–(28);
- covariance matrices in Eqs. (13)–(14), including every conjugation, sign and factor of two;
- fidelity convention and error bounds in Eqs. (15)–(17).

Provide a line-by-line discrepancy table against Claude's implementation.

### K2. Independent Gaussian-discrimination derivation

Derive and verify:

- the one-mode Williamson-plus-rotation normal form;
- the Gaussian Chernoff quantity used for the source state pair;
- the construction of a zero-mean one-mode Gaussian density matrix in the Fock basis;
- the relation between truncated matrices and the true trace distance.

State clearly whether a useful rigorous truncation bound follows from the available mean-energy or photon-number-tail information.

### K3. Independent numerical implementation

Write a new implementation without copying Claude's functions. You may use a different library or representation, for example QuTiP, Strawberry Fields, arbitrary-precision integration or independently written NumPy/SciPy code.

Recompute at minimum:

- fidelity and Unruh occupation at selected acceleration points;
- the source-detector result near `s=3`, `aL≈34`;
- QCB;
- Fock-truncated trace distance at several cutoffs;
- the candidate `c_A/c_B=1.1`, phase `0`.

### K4. Direct objective check

Determine whether Claude's candidate `c_A/c_B=1.1` actually improves exact D. Then directly scan or optimize exact D over the two-sector magnitude/phase family. Distinguish:

- one verified improving point;
- local optimum;
- global optimum within the finite two-sector family.

Do not infer the exact-D optimum from fidelity alone.

### K5. Error and inequality checks

Check:

- covariance physicality (`det sigma >= 1` in the adopted convention);
- trace normalization and positivity;
- Fuchs–van de Graaf bounds;
- Chernoff bound orientation and factor `1/2`;
- convergence with quadrature and Fock cutoffs;
- sensitivity to the acceleration minimum and IR cutoff.

### K6. Outputs

Create:

- `reviews/stage1a/K_kimi/AUDIT_REPORT.md`
- `reviews/stage1a/K_kimi/FORMULA_AUDIT.md`
- `reviews/stage1a/K_kimi/code/`
- `reviews/stage1a/K_kimi/results/`

The final verdict must be one of:

- `CONFIRMED WITHIN TOLERANCE`
- `QUALITATIVELY CONFIRMED, NUMBERS CORRECTED`
- `NOT CONFIRMED`

Include a comparison table for all headline quantities and explicit tolerances.

## Prohibited actions

- Do not edit Claude's files.
- Do not merely rerun Claude's script and call that independent validation.
- Do not start broader spectral or multi-mode optimization.
- Do not use `exact` for an uncertified truncation result.
