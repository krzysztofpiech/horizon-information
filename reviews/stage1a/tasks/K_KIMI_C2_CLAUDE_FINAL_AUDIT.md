# Kimi C2 — Independent audit of Claude's corrected Stage 1A author-response package

## Purpose

Claude has completed a corrected author-response package on branch:

`ai/C-stage1a-claude-author-response-v01`

under:

`reviews/stage1a/C_claude/`

The package reports converged nonuniform quadrature, a corrected source-detector optimum, a joint optimization over acceleration, relative magnitude and phase, and a claimed certified Fock-truncation error.

Your task is an **independent validation**, not a summary and not an extension of Claude's work.

## Work branch and output directory

Work only on:

`ai/K-stage1a-kimi-c2-claude-audit-v01`

Write only to:

`reviews/stage1a/K_kimi/c2/`

Do not edit Claude's package, prior Kimi reports or Gemini files.

## Frozen materials to audit

Read Claude's branch directly, including at minimum:

- `reviews/stage1a/C_claude/AUTHOR_RESPONSE.md`
- `reviews/stage1a/C_claude/RESULTS_SUMMARY.md`
- `reviews/stage1a/C_claude/DERIVATION_NOTES.md`
- `reviews/stage1a/C_claude/REPRODUCIBILITY.md`
- `reviews/stage1a/C_claude/code/core.py`
- `reviews/stage1a/C_claude/code/run_all.py`
- `reviews/stage1a/C_claude/code/notebook_translation.py`
- `reviews/stage1a/C_claude/code/tests.py`
- all JSON results and `SHA256SUMS.txt`.

Use the frozen source PDF and Zenodo notebook already in the project.

## C2.1 — Structural and reproducibility audit

1. Confirm that every headline number in the Markdown reports is traceable to a field in the committed JSON outputs.
2. Confirm hashes, parameter files, environment specification and commands.
3. Run the cheap tests and identify which expensive outputs were actually regenerated versus merely read from stored JSON.
4. Check that the code does not renormalize truncated density operators in a way that hides discarded tail mass.
5. Check all inequality tests, including:
   - Fuchs–van de Graaf;
   - `p_Helstrom <= Q/2`;
   - positivity/physicality;
   - trace and Hermiticity.

## C2.2 — Independent source-detector check

Using your own corrected nonuniform-grid implementation, independently evaluate the source detector near Claude's reported optimum.

Evaluate at least:

`aL = 38.4, 38.7, 39.0`

with equal weights and the same squeezing/packet parameters.

For each point report:

- overlaps and `nU`;
- both covariance matrices;
- fidelity and fidelity bounds;
- corrected QCB and `Q/2`;
- truncated-Fock trace distance and Helstrom error at at least two sufficiently large cutoffs.

Determine whether:

- the source-detector optimum is near `aL = 38.70`;
- `p_H ≈ 0.101005` is independently reproduced;
- the reported fidelity window and QCB are consistent.

## C2.3 — Independent check of the joint optimum candidate

Claude reports a candidate near:

- `aL = 28.2 ± 0.3`;
- `|cA/cB| = 1.088`;
- relative phase `0.065` radians;
- `p_H ≈ 0.086090`.

Using independent code, evaluate at minimum:

- the exact reported point;
- phase `0` at the same acceleration and magnitude;
- magnitude `1.08`, `1.088`, `1.10` at the same acceleration;
- acceleration `27.9`, `28.2`, `28.5` near the candidate;
- the earlier phase-zero candidate `(aL=34.375, cA/cB=1.10)` for comparison.

Use direct trace distance, not fidelity alone, for the final ranking.

Report separately:

1. whether the candidate is strictly better than the best source-detector configuration;
2. whether nonzero phase `0.065` produces a resolved improvement over phase `0`;
3. whether the candidate is an interior local optimum rather than a grid-boundary artifact;
4. whether the reported `14.8%` reduction is reproduced;
5. whether the search coverage is sufficient to call it a family optimum, or only the best located candidate.

Do not call an uncertainty in grid location a statistical confidence interval.

## C2.4 — Audit of the truncation certificate

This is the most important mathematical check.

Audit the exact statement and proof used to convert Fock-tail bounds into an error bound for trace distance and Helstrom error.

Explicitly verify:

- the projector and whether projected states are normalized or unnormalized;
- the definition of each tail probability;
- the generating-function or analytic tail bound for a squeezed thermal state;
- validity after phase-space rotation;
- constants in the gentle-measurement inequality;
- the final bound on `|D_infinite - D_truncated|`;
- the conversion from a trace-distance error bound to a Helstrom-probability error bound;
- whether the claimed `±0.000004` includes only Fock truncation or also quadrature, UV cutoff, floating-point and optimizer-location errors.

If the proof is valid only for the truncation component, require the result to be written as a **componentwise error budget**, not a single total certified uncertainty.

## C2.5 — Quadrature and notebook comparison

1. Compare Claude's geometric grid and `kmax=25*a` against:
   - the accepted Gemini/Kimi logarithmic result;
   - a piecewise-grid cross-check;
   - Claude's adaptive translation of the Zenodo notebook.
2. Verify the claim of agreement `<= 8e-6` over the tested range.
3. Distinguish clearly between:
   - execution of the original Mathematica notebook;
   - a Python translation of that notebook;
   - an independent numerical method.
4. Check the branch convention and x-space comparison, but do not treat agreement between two functions sharing the same formula as fully independent physical validation.

## C2.6 — Claim audit

Classify each claim as:

- `VERIFIED`;
- `VERIFIED WITH CORRECTED WORDING`;
- `PROVISIONAL`;
- `NOT VERIFIED`.

Claims to classify:

1. source-detector optimum near `aL=38.70`;
2. source-detector `p_H≈0.101005`;
3. corrected QCB upper bound near `0.17355`;
4. joint candidate near `(28.2, 1.088, 0.065)`;
5. candidate `p_H≈0.086090`;
6. approximately `14.8%` reduction;
7. fidelity and trace-distance optima occur at materially different acceleration;
8. rigorous Fock-tail certificate;
9. total uncertainty `±0.000004`;
10. global/family optimum wording.

## Required outputs

Create exactly:

- `K_C2_AUDIT_REPORT.md`
- `K_C2_INDEPENDENT_RESULTS.csv`
- `K_C2_CHECK.py`
- `K_C2_ERROR_BUDGET.md`
- `K_C2_ENVIRONMENT.md`

The script must generate the submitted CSV directly.

## Final verdict

Choose exactly one:

- `CLAUDE PACKAGE CONFIRMED`
- `CLAUDE PACKAGE CONFIRMED WITH CLAIM CORRECTIONS`
- `CLAUDE PACKAGE QUALITATIVELY CONFIRMED, NUMBERS CORRECTED`
- `CLAUDE PACKAGE NOT CONFIRMED`

Stop after writing these files. Do not begin Stage 1B or draft a manuscript.
