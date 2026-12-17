# Task G — Gemini AI Studio: Independent Numerical and Visual Replication

## Role

You are the independent numerical and visualization reviewer. Your purpose is to expose numerical artefacts, cutoff dependence and misleading plots. Use a separate implementation and produce diagnostic figures that make failures visible.

## Access limitation

Gemini AI Studio can read files copied from GitHub to its local workspace but cannot write back to GitHub directly. Therefore:

- do not attempt to create a GitHub branch;
- do not claim that files were uploaded to the repository;
- work in a local folder named `G_gemini_stage1a/`;
- return one ZIP archive to the project owner;
- the project owner or lead assistant will upload the validated files to `reviews/stage1a/G_gemini/`.

The ZIP must preserve the directory structure specified below.

## Required setup

1. Read:
   - `reviews/REVIEW_PROTOCOL.md`
   - `reviews/CHANGELOG_FOR_REVIEWERS.md`
   - `reviews/stage1a/README.md`
   - `reviews/stage1a/SPOT_CHECK_MANIFEST.md`
   - the frozen source PDF in `01_source_paper/archive/`
   - the frozen authors' Mathematica notebook in `01_source_paper/zenodo/`.
2. Inspect Claude's frozen result commit only as a comparison target:
   `bd7d633d6a6c56d633fad9aa5eb2c6da58a40e14`.
3. Do not use Claude's arrays or generated values as input data.

## Required work

### G1. Independent reproduction of the source curves

Using independently written code, reconstruct:

- fidelity for `s=1,2,3`;
- Unruh occupation;
- fidelity-derived error bounds.

Where available, overlay:

1. the authors' Mathematica/Zenodo output or values reconstructed from that notebook;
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

### G5. Required ZIP structure

Return exactly one archive named:

`G_gemini_stage1a_v01.zip`

with:

```text
G_gemini_stage1a/
  REPLICATION_REPORT.md
  ENVIRONMENT.md
  RUN_INSTRUCTIONS.md
  code/
  results/
  figures/
  FIGURE_INDEX.md
  SHA256SUMS.txt
```

`ENVIRONMENT.md` must identify the exact model, date, software, numerical libraries and limitations. `RUN_INSTRUCTIONS.md` must make the computation reproducible. `SHA256SUMS.txt` must cover all files in the archive except itself.

The final verdict must be one of:

- `VISUALLY AND NUMERICALLY CONSISTENT`
- `QUALITATIVELY CONSISTENT WITH MATERIAL NUMERICAL DIFFERENCES`
- `INCONSISTENT`

## Prohibited actions

- Do not edit or overwrite Claude or Kimi files.
- Do not use Claude's generated arrays as inputs to your calculation.
- Do not claim exactness from graphical agreement.
- Do not begin multi-mode or full spectral optimization.
- Do not introduce strict compact support for a positive-frequency mode; distinguish mode support from compact detector switching.
- Do not state that you committed or pushed files to GitHub.
