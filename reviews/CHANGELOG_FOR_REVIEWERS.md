# Changelog for AI reviewers

This file records changes that affect reviewer instructions, file locations or scientific scope. Reviewers must read the newest entry before starting a new task.

## 2026-12-17 — Two-model verification rule and task board

`reviews/TASK_BOARD.md` is the single list of open tasks. It also sets the
binding **two-model verification rule**: every computational or
mathematical result needs a producer and a blind verifier from a different
provider. A compiling Lean 4 proof counts as a verifier for a mathematical
statement.

Ready tasks:

| task | producer | verifier |
|---|---|---|
| A — Stage 1 critical audit | Astra | — |
| T1 — O2b2a fix | Kimi | — |
| T2 — homodyne/heterodyne | Kimi | GLM |
| T3 — robustness | Gemini | Kimi |
| T4 — mathematical foundations and Lean 4 | Meta AI | GLM |

## 2026-12-17 — O2b3 accepted: the L1 result is independently replicated

The independent replication by reviewer X (OpenAI Codex) agrees with O2b2
within 2×10⁻⁸ and is accepted:

- acceptance record: `reviews/optimization/O2B3_ACCEPTANCE.md`;
- replication files: `reviews/optimization/X_codex/o2b3/`.

Claims C-003 and C-005 in `00_project/claims_register.md` are now
**verified results (computational)**, with the qualifications recorded
there. The next major step is the Stage 1 formalization and critical audit
of foundations; its questions are in `00_project/PROJECT_STATUS.md` §5.

## 2026-12-17 — O2b2 certification done; project status and replication task added

Start with **`00_project/PROJECT_STATUS.md`**: it summarizes the whole project,
current numbers and open tasks, and lets you resume without earlier chats.

### Where to work

Current work is on branch `claude/github-repo-access-hw6bmg`. `main` is far
behind. Branch from `claude/github-repo-access-hw6bmg` until the project lead
merges it into `main`.

### New result

O2b2 (`reviews/optimization/C_claude/o2b2/C_O2B2_REPORT.md`):
**L1 CERTIFIED BELOW SOURCE**.

| detector | p_H | error |
|---|---|---|
| L1 | 0.0781250 | ±2×10⁻⁷ |
| source | 0.1010055 | ±3×10⁻⁷ |

L1 reduces the Helstrom error by 22.65 %. Fock truncation is certified;
quadrature is convergence-checked only. "Optimum" remains prohibited.

### Corrections recorded

- Kimi O2b2a: the F, QCB and ν columns of all neighbour rows were copied
  from the centre, not computed. The objective p and the verdict are valid.
- Fock construction: the gentle-measurement certificate requires exact
  projections PρP. The earlier direct truncated build differed from them by
  ~10⁻⁹ in p. O2b2 uses exact projections.

### Open task for a model other than Claude

`reviews/optimization/tasks/O2B3_INDEPENDENT_REPLICATION.md`: independent
end-to-end replication of L1 and the source detector, with a blind-first
protocol.

## 2026-07-12 — Zenodo notebook archived and Gemini workflow corrected

### Frozen computational supplement

The authors' Mathematica notebook from Zenodo record `20801173` is now archived on branch `stage-1a-spot-check-validation` at:

`01_source_paper/zenodo/Detection_of_quantum_entanglement_across_the_event_horizon.nb`

Verification:

- Mathematica 13.0 notebook;
- size: 51,669 bytes;
- SHA-256: `498c12b995b3f9c89e5f4b5f92e539c09b3bc43148f3958009d4e3ff246a15f6`;
- input cells are present; saved output cells are absent.

This file is the authors' computational source, not a table of already evaluated reference data. Reviewers should use it to audit formulas, conventions, integration limits and numerical settings. Any translation or execution output must be stored separately.

### Gemini access correction

Gemini AI Studio cannot write to GitHub directly. Its active task has been corrected:

- it may copy files from GitHub to its local workspace;
- it must return `G_gemini_stage1a_v01.zip` to the project owner;
- it must not claim to have committed or pushed files;
- the project owner or lead assistant will upload its validated output under `reviews/stage1a/G_gemini/`.

The earlier instruction to create a Gemini GitHub branch is superseded.

## 2026-07-12 — Stage 1A independent validation opened

### New provisional computation

Claude produced a computational spot-check on branch `claude/github-repo-access-hw6bmg`, frozen at commit `bd7d633d6a6c56d633fad9aa5eb2c6da58a40e14`.

The reported values (`p≈0.1045` for the source detector and `p≈0.0943` for a reweighted candidate) are **provisional**, not accepted project results.

### Mandatory terminology

Until independent validation and certified truncation control are complete, use:

- `numerically converged truncated-Fock estimate`, not `exact Helstrom value`;
- `improving candidate`, not `best in-family exact optimum`;
- `preliminary reproduction`, not `certified replication`.

### Active Stage 1A instructions

Read:

- `reviews/stage1a/README.md`
- `reviews/stage1a/SPOT_CHECK_MANIFEST.md`
- your assigned task under `reviews/stage1a/tasks/`.

Unique work locations are mandatory:

- Claude: `ai/C-stage1a-claude-author-response-v01` → `reviews/stage1a/C_claude/`
- Kimi: `ai/K-stage1a-kimi-independent-audit-v01` → `reviews/stage1a/K_kimi/`
- Gemini: local workspace and ZIP handoff → eventual repository path `reviews/stage1a/G_gemini/`

Do not place new work in `reviews/reviewer_1_spot_check/` and do not edit another model's directory.

Large-scale detector optimization and manuscript drafting remain blocked.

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

Stage 1 formalization remains required. Stage 1A now validates the provisional computational spot-check before it is incorporated into the main replication programme.
