# Changelog for AI reviewers

This file records changes that affect reviewer instructions, file locations or scientific scope. Reviewers must read the newest entry before starting a new task.

## 2026-07-11 — Frozen source PDF committed

- The exact project copy of arXiv:2512.24424v2 is now available at:
  `01_source_paper/archive/Michalski_Dragan_2026_arXiv_2512.24424v2.pdf`.
- The file was verified against the copy supplied by the project owner.
- SHA-256:
  `87c5fa3bb6d763a613de0cf4b89f4b50e33e36d25d20cdfce0d65176aca208f1`.
- File size: 530,453 bytes; 9 pages.
- Reviewers must use this repository copy for equation-, figure- and wording-dependent work. Do not substitute a different arXiv version without an explicit project decision.

## 2026-07-11 — Stage 0 consolidation

### Repository organization

- Three AI reviewers are now identified explicitly:
  - `C` — Claude (Anthropic)
  - `K` — Kimi
  - `G` — Gemini AI Studio
- Reviewer identity must not be inferred from the GitHub account shown on commits or comments because all three models acted through the repository owner's authenticated account.
- Review provenance is recorded in `reviews/stage0/review_registry.md`.
- The combined Stage 0 assessment is in `reviews/stage0/review_synthesis.md`.

### Mandatory naming protocol

Do not create or edit `reviews/reviewer_1_report.md`.

Use only the assigned filename:

- Claude: `reviews/stage1/reviewer_C_claude_formalization_v01.md`
- Kimi: `reviews/stage1/reviewer_K_kimi_formalization_v01.md`
- Gemini: `reviews/stage1/reviewer_G_gemini_formalization_v01.md`

Read `reviews/REVIEW_PROTOCOL.md` before writing.

### Scientific scope changes

- Stage 0 decision: **proceed only after specified reformulation**.
- No fatal objection was identified.
- Paper 1 must concern one-mode discrimination in an explicitly stated detector class, not full exterior distinguishability.
- The hierarchy must be respected:
  `D_ext >= D_k-mode >= D_1-mode(C) >= D_restricted`.
- Define algebraic and operational detector classes separately.
- Do not state that the source detector is suboptimal. The source paper states only that it is not proven optimal.
- Claims about information escaping a black hole, Page curves, unitarity restoration or solving the information paradox remain prohibited.

### Source paper access

- Use the frozen repository copy in `01_source_paper/archive/`.
- Archive metadata, attribution and checksum are stored in the same directory.
- Do not review from an abstract or repository summary alone when the task depends on equations or figures.

### Current task

Use:

- `reviews/stage1/REVIEWER_INSTRUCTIONS_FORMALIZATION.md`
- issue #3: Stage 1 formalization and first calculations.

Do not begin large numerical optimization until the blocking formalization tasks in issue #3 are resolved.
