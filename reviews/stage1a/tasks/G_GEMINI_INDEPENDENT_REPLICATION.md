# Task G — Gemini AI Studio: Independent Numerical and Visual Replication

## Role

You are the independent numerical and visualization reviewer. Your purpose is to expose numerical artefacts, cutoff dependence and misleading plots. Use a separate implementation and produce diagnostic figures that make failures visible.

## Required setup

1. Read:
   - `reviews/REVIEW_PROTOCOL.md`
   - `reviews/CHANGELOG_FOR_REVIEWERS.md`
   - `reviews/stage1a/README.md`
   - `reviews/stage1a/SPOT_CHECK_MANIFEST.md`
   - the frozen source PDF in `01_source_paper/archive/`.
2. Inspect Claude's frozen result commit only as a comparison target:
   `bd7d633d6a6c56d633fad9aa5eb2c6da58a40e14`.
3. Create/use branch: `ai/G-stage1a-gemini-independent-replication-v01`.
4. Write only under: `reviews/stage1a/G_gemini/`.

## Required work

### G1. Independent reproduction of the source curves

Using independently written code, reconstruct:

- fidelity for `s=1,2,3`;
- Unruh occupation;
- fidelity-derived error bounds.

Where available, overlay:

1. the paper/Zenodo data;
2. your independent result;
3. Claude's provisional result.

Do not compare only by visual impression. Report numerical residuals.

### G2. Numerical-convergence diagnostics

Produce separate plots showing sensitivity to:

- `nl` and `nk` integration-grid density;
- upper integration limits;
- acceleration-grid refinement;
- Fock cutoff `nmax`;
- infrared cutoff `Lambda`.

Each plot must state all fixed parameters and show whether a plateau exists.

### G3. Detector-reweighting landscape

For the two-sector family, visualize:

- fidelity as a function of magnitude and relative phase;
- QCB as a function of magnitude and relative phase;
- truncated-Fock Helstrom estimate on a smaller but explicit grid;
- one-dimensional cuts through the reported candidate near `c_A/c_B=1.1`, phase `0`.

The purpose is to determine whether the reported point is a stable basin, a grid artefact or a boundary effect.

### G4. Sanity cases

Include plots/tables for cases where the answer is known qualitatively:

- `s=0`;
- very small acceleration;
- large acceleration;
- `alpha=alpha'=0` or the Bob-only detector;
- identical state pair, for which trace distance must vanish.

### G5. Outputs

Create:

- `reviews/stage1a/G_gemini/REPLICATION_REPORT.md`
- `reviews/stage1a/G_gemini/code/`
- `reviews/stage1a/G_gemini/results/`
- `reviews/stage1a/G_gemini/figures/`

Every figure filename must be descriptive. Provide a `FIGURE_INDEX.md` explaining what each figure tests and what failure would look like.

The final verdict must be one of:

- `VISUALLY AND NUMERICALLY CONSISTENT`
- `QUALITATIVELY CONSISTENT WITH MATERIAL NUMERICAL DIFFERENCES`
- `INCONSISTENT`

## Prohibited actions

- Do not edit Claude or Kimi files.
- Do not use Claude's generated arrays as inputs to your calculation.
- Do not claim exactness from graphical agreement.
- Do not begin multi-mode or full spectral optimization.
- Do not introduce strict compact support for a positive-frequency mode; distinguish mode support from compact detector switching.
