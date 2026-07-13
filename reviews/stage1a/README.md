# Stage 1A — Independent Validation of the Claude Computational Spot-Check

## Purpose

Stage 0 validated the research concept. Claude then produced a reviewer-grade computational spot-check on branch `claude/github-repo-access-hw6bmg`, commit `bd7d633d6a6c56d633fad9aa5eb2c6da58a40e14`.

The spot-check reports three provisional findings:

1. approximate reproduction of the source paper's Figs. 4–6;
2. a truncated-Fock estimate of the one-shot Helstrom error near `0.1045` for the source detector at `s=3`;
3. a candidate detector reweighting near `c_A/c_B = 1.1` with estimated error near `0.0943`.

These are **not yet accepted project results**. Stage 1A independently tests them before any large optimization or manuscript drafting.

## Required language during Stage 1A

Use:

- `numerically converged truncated-Fock estimate`, not `exact Helstrom value`;
- `candidate improving weight`, not `exact in-family optimum`;
- `preliminary reproduction`, not `certified replication`;
- `provisional finding`, not `verified result`.

The stronger terms become permissible only after the validation criteria below are met.

## Validation criteria

A finding may be promoted from provisional to verified only if:

1. an independent implementation reproduces it without copying Claude's numerical code;
2. the source-paper pipeline is compared against the Zenodo data, not only visual readings of figures;
3. the Bogoliubov phase/branch convention and packet normalizations are independently checked;
4. the Gaussian Chernoff formula and the Fock-state construction are verified analytically or against benchmark cases;
5. the Fock cutoff error is bounded, not inferred only from two cutoffs;
6. exact-D optimization is performed directly over the reweighting parameter, rather than evaluating exact D only at a fidelity-optimal candidate;
7. sensitivity to quadrature grids, integration ranges, IR cutoff and acceleration sampling is documented;
8. all results are traceable to code, environment, parameter files and commit hashes.

## Division of labour

- **C — Claude:** computational author response, reproducibility package, self-audit and direct exact-D refinement. Claude must not act as the independent validator of its own result.
- **K — Kimi:** mathematical and code audit, including an independent derivation and an independent numerical implementation of the critical quantities.
- **G — Gemini AI Studio:** independent numerical/visual replication using a different implementation strategy, with emphasis on convergence and diagnostic plots.

## Unique branches and outputs

- Claude branch: `ai/C-stage1a-claude-author-response-v01`
- Kimi branch: `ai/K-stage1a-kimi-independent-audit-v01`
- Gemini branch: `ai/G-stage1a-gemini-independent-replication-v01`

Output directories:

- `reviews/stage1a/C_claude/`
- `reviews/stage1a/K_kimi/`
- `reviews/stage1a/G_gemini/`

No model may edit another model's output directory.

## Decision at the end of Stage 1A

Choose one:

- **PASS:** core numbers independently reproduced within declared tolerances; proceed to certified Stage 2 replication.
- **PASS WITH CORRECTIONS:** qualitative findings survive but numerical values or claims require revision.
- **FAIL:** one or more central findings depend on a code, convention or truncation error.

Large-scale detector optimization remains blocked until Stage 1A is closed.
