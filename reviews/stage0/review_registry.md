# Stage 0 review registry

This directory records the three AI red-team reviews used at Stage 0. The labels identify the model, not an academic referee number.

| ID | Reviewer system | Source location | Full source-paper access | Status |
|---|---|---|---|---|
| C | Claude (Anthropic) | branch `claude/github-repo-access-hw6bmg`, path `reviews/reviewer_1_report.md`, blob `f18e7a47c6321993f3645feca025ab95554b0a02` | Initially no; subsequently yes; addendum included | Preserve branch; pointer file in this directory |
| K | Kimi | branch `stage-0-review-memorandum`, legacy path `reviews/reviewer_1_report.md`, blob `596e08b6136c6cfe69535e09860a5a5059a05c05` | Yes | Legacy filename retained; pointer file in this directory |
| G | Gemini AI Studio | supplied separately by project lead | Context described as assumed in the report | Archived verbatim in this directory |

## Common verdict

All three reviewers recommend **proceed only after specified reformulation**. None identified a fatal objection.

## Provenance warning

All GitHub actions were authenticated through the repository owner's account. GitHub usernames and commit authorship therefore do not establish reviewer identity. Model identity and access conditions must be recorded in this registry and in every future report.

## Legacy-file warning

The name `reviews/reviewer_1_report.md` is ambiguous and is deprecated. It currently denotes Kimi's report on `stage-0-review-memorandum` and Claude's different report on `claude/github-repo-access-hw6bmg`.

Do not create or edit another file with that name. Future reports must follow:

`reviews/<stage>/reviewer_<ID>_<model>_<task>_vNN.md`

Example:

`reviews/stage1/reviewer_C_claude_prior_art_v01.md`
