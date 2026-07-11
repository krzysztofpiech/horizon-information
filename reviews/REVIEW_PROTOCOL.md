# Review protocol

## Purpose

Prevent file collisions, ambiguous provenance and accidental rewriting of another review.

## Mandatory identity header

Every review must begin with:

- reviewer ID: C, K, G or another assigned ID;
- model/provider and exact model name if known;
- date;
- task identifier;
- source files and versions reviewed;
- whether the full source paper was available;
- tools used, including web/database/code access;
- declared limitations;
- whether the text is a new report, addendum or correction.

## File naming

Use only:

`reviews/<stage>/reviewer_<ID>_<model>_<task>_vNN.md`

Never use:

- `reviewer_1_report.md`;
- `final.md`;
- `review.md`;
- another reviewer's file.

## Branching

Each reviewer works on a distinct branch:

`review/<stage>/<ID>-<task>`

Do not commit directly to `main` or another reviewer's branch.

## Scope

A reviewer must answer only the assigned questions. Do not alter research files, code, bibliography or another review unless explicitly instructed. Corrections should be proposed in the report or as line comments.

## Evidence labels

Every material statement should be marked as one of:

- verified from source;
- derived;
- literature-supported;
- plausible hypothesis;
- uncertain;
- correction of an earlier statement.

Citations must identify an exact paper, DOI/arXiv identifier and the specific result relied on. Do not invent references.

## Output structure

1. Executive verdict.
2. Direct answers to assigned questions.
3. Fatal objections.
4. Nonfatal objections.
5. Corrections to project documents.
6. Prior-art threats.
7. Proposed tests/calculations.
8. Minimal publishable result.
9. Confidence and limitations.
10. Machine-readable action list.

## Action list format

```yaml
reviewer: C
stage: stage1
task: perturbative_theorem
verdict: proceed|reformulate|stop
actions:
  - id: C-A01
    priority: blocking|high|medium|low
    target: file-or-equation
    action: precise instruction
    reason: concise reason
```

## Versioning

Never overwrite a submitted review. Add a new version or addendum. Corrections must quote the earlier claim and state exactly what changed.
