# Task A — Astra: Stage 1 formalization and critical audit of foundations

**Reviewer ID:** A (Astra). **Issue:** #3. **Written by:** reviewer C, 2026-12-17.
**Branch:** create `ai/A-stage1-critical-audit-v01` from
`claude/github-repo-access-hw6bmg`. If Astra cannot push, return a zip to the
project owner.
**Output directory:** `reviews/stage1/A_astra/`. Edit no other directory.

## Why this task exists

The numerical programme is finished and independently replicated:

| detector | p_H (Helstrom error) |
|---|---|
| source detector of Michalski & Dragan | 0.101005 |
| two-sector reweighted detector L1 | 0.078125 |

That is a 22.65 % reduction. The theory step that should have come first
(Stage 1) was never done. Your job is to attack the **foundations and the
physical interpretation**, not to recompute numbers. A well-argued
"reformulate" or "stop" is as valuable as "proceed".

## Read first

1. `00_project/PROJECT_STATUS.md` — whole-project summary.
2. `reviews/CHANGELOG_FOR_REVIEWERS.md` — newest entries.
3. `reviews/REVIEW_PROTOCOL.md` — identity header, evidence labels, action
   list format.
4. `reviews/stage1/REVIEWER_INSTRUCTIONS_FORMALIZATION.md` — the original
   Stage 1 brief.
5. The frozen source paper:
   `01_source_paper/archive/Michalski_Dragan_2026_arXiv_2512.24424v2.pdf`.
6. `reviews/optimization/C_claude/o2b2/C_O2B2_REPORT.md` and
   `reviews/optimization/O2B3_ACCEPTANCE.md` — what is established.
7. `reviews/reviewer_1_report.md` and `reviews/stage0/` — the Stage 0
   objections.

## Questions

### Part 1 — Formalization (from issue #3)

1. Define the detector classes C_alg (algebraic: positive Rindler
   frequency, region I, unit Klein–Gordon norm, energy coercivity) and C_op
   (operational: finite switching and bandwidth). Is the two-sector
   reweighting family ψ_R ∝ c_A ψ_A + c_B ψ_B a member of C_alg? Is it
   physically admissible?
2. State and justify the hierarchy
   D_ext ≥ D_k-mode ≥ D_1-mode(C) ≥ D_restricted, and say exactly which link
   the project's result concerns.
3. Assess the small-tail scaling claim (D = Θ(ε), 1 − F = Θ(ε²)) and
   conjecture C-004 in `00_project/claims_register.md`: derive, refute or
   reformulate.

### Part 2 — Critical audit of the interpretation

4. At L1 (aL ≈ 4.8), Alice's packet centre lies only ≈ 0.21 L behind the
   horizon for a packet of width L; at the source working point
   (aL ≈ 38.7) it lies 0.026 L behind. How much of Alice's packet is
   actually behind the horizon at these points? Is the "tail behind the
   horizon" narrative of the source paper, and of any project paper,
   justified? Quantify it if possible.
5. Do the stationary Rindler approximation and the neglect of packet
   propagation undermine the L1 advantage? Is the improvement physics, or
   an artefact of moving the working point?
6. The optimum valley is nearly flat: the curvature along it is about 600
   times smaller than across it (O2b2 §6). Is there a simple explanation,
   for example an invariant along which detectors are nearly equivalent?
7. Prior art and novelty, as of December 2026: has anyone published
   detector-mode optimization or exact Helstrom discrimination for this
   setting since the source paper appeared? Use verifiable citations only.

## Deliverables

- `A_ASTRA_STAGE1_REPORT.md`:
  - identity header per `REVIEW_PROTOCOL.md`;
  - executive verdict;
  - a direct answer to each question above, with evidence labels;
  - fatal and nonfatal objections;
  - the minimal publishable result as you now see it;
  - the YAML action list.
- Optional: derivations or small scripts, in the same directory.

## Verdict (end with exactly one)

- `PROCEED` — foundations and interpretation support a paper built on the
  verified result.
- `REFORMULATE` — the result stands, but its framing or detector class must
  change; say how.
- `STOP` — a fatal flaw in the foundations; state it precisely.

## Rules

- Do not change any existing file or result outside `reviews/stage1/A_astra/`.
- Do not claim an optimum.
- Make no claims about black-hole information (Page curve, unitarity,
  "information escapes").
- Distinguish established fact, derivation, plausible hypothesis and
  speculation.
