# Task C — Claude: Computational Author Response

## Role

You are the author of the provisional computational spot-check at commit `bd7d633d6a6c56d633fad9aa5eb2c6da58a40e14`. Your role in Stage 1A is to make that calculation fully reproducible, correct its terminology and answer anticipated audit objections. You are **not** the independent validator of your own result.

## Required setup

1. Read:
   - `reviews/REVIEW_PROTOCOL.md`
   - `reviews/CHANGELOG_FOR_REVIEWERS.md`
   - `reviews/stage1a/README.md`
   - `reviews/stage1a/SPOT_CHECK_MANIFEST.md`
   - the frozen source PDF in `01_source_paper/archive/`.
2. Create/use branch: `ai/C-stage1a-claude-author-response-v01`.
3. Write only under: `reviews/stage1a/C_claude/`.
4. Do not edit Kimi/Gemini directories or the project claims register.

## Required work

### C1. Reproducibility package

Provide:

- independent environment specification (`requirements.txt` or `environment.yml`, with exact versions);
- exact run commands;
- expected runtime and memory;
- deterministic seeds where relevant;
- a machine-readable parameter file;
- hashes of generated result files.

### C2. Terminology corrections

Revise the author report so that:

- `exact Helstrom` becomes `numerically converged truncated-Fock Helstrom estimate` until a rigorous tail bound is supplied;
- `best in-family` becomes `improving candidate` unless exact D is directly optimized;
- `replication passes` becomes `preliminary reproduction agrees with the paper's figures` until Zenodo comparison is complete.

List every corrected statement in `AUTHOR_RESPONSE.md`.

### C3. Zenodo comparison

Obtain the source-paper data from DOI `10.5281/zenodo.20801173` if accessible. Compare numerical points, not only figures, for:

- fidelity curves for `s=1,2,3`;
- Unruh occupation;
- the fidelity error bounds.

Report maximum absolute and relative discrepancies. If the dataset lacks required values, state exactly what is absent.

### C4. Direct Helstrom optimization

The original code optimized fidelity/QCB and evaluated exact D only at the fidelity-optimal candidate. Correct this by directly optimizing the truncated-Fock trace distance over:

- magnitude `c_A/c_B`;
- relative phase;
- acceleration near the sweet spot.

Use a coarse global scan followed by local refinement. Report whether the exact-D optimum agrees with the fidelity/QCB optimum and provide numerical uncertainty. Do not call the result globally optimal outside the stated two-sector family.

### C5. Fock truncation control

Provide:

- traces and covariance errors for a sequence of `nmax` values;
- `D(nmax)` and `p(nmax)` convergence tables;
- an explicit mathematical upper bound on the error in trace distance based on discarded tail probabilities, with proof or a cited theorem;
- absolute and relative covariance errors separately.

If a rigorous useful bound cannot be obtained, state that the result remains uncertified.

### C6. Integration and branch-convention audit

Document:

- the derivation of the left-sector complex-power branch used in Eq. (30);
- convergence under `nl`, `nk`, `kmax_fac`, `lspan`;
- sensitivity to the IR cutoff and acceleration-grid refinement;
- why agreement with the source result is not accidental phase cancellation.

### C7. Outputs

Create:

- `reviews/stage1a/C_claude/AUTHOR_RESPONSE.md`
- `reviews/stage1a/C_claude/DERIVATION_NOTES.md`
- `reviews/stage1a/C_claude/code/`
- `reviews/stage1a/C_claude/results/`
- `reviews/stage1a/C_claude/REPRODUCIBILITY.md`

End `AUTHOR_RESPONSE.md` with a table:

| Provisional claim | Retained / corrected / withdrawn | Updated value or wording | Evidence |
|---|---|---|---|

## Prohibited actions

- Do not review or approve your own result as independent evidence.
- Do not start full spectral reshaping or multi-mode optimization.
- Do not draft a publication title or abstract around unverified numbers.
- Do not claim relevance to black-hole information recovery.
