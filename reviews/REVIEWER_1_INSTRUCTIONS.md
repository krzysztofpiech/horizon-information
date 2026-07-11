# Instructions for Internal Reviewer 1

## Purpose

Please assess whether the proposed Stage 0 research direction is physically coherent, genuinely open, and worth pursuing before any substantial computation begins.

This is a **go / reformulate / stop** review. It is not a language edit and not a request for general encouragement.

## Materials to read

Please review the following files on branch `stage-0-review-memorandum` or in draft PR #2:

1. `reviews/stage_0_memorandum.md`
2. `01_source_paper/paper_map.md`
3. `00_project/preliminary_literature_matrix.md`
4. `00_project/research_question.md`
5. `00_project/assumptions_register.md`
6. `00_project/claims_register.md`
7. Source paper: arXiv:2512.24424

The central proposal is to optimize the physically admissible exterior detector mode and replace fidelity-only bounds with exact or rigorously controlled trace-distance and Helstrom-error estimates.

## Main questions

Please answer, as concretely as possible:

### A. Physical legitimacy

1. Is the proposed class of exterior detector modes physically meaningful?
2. Does the construction hide access to a nonlocal or operationally unavailable observable?
3. Is the distinction between detecting pre-existing correlations and transmitting information across a horizon stated correctly?
4. Which locality, frequency, energy, bandwidth or interaction-time constraints are indispensable?

### B. Mathematical formulation

5. Is optimization of

\[
\frac12\|\rho_{\mathrm{ent}}(\psi_R)-\rho_{\mathrm{sep}}(\psi_R)\|_1
\]

over admissible exterior modes the correct formulation?
6. Is the proposed detector class too broad, too narrow or ill defined?
7. Is there an obvious reduction to a known variational, matched-filter or generalized-eigenvalue problem?

### C. Novelty

8. Has this precise optimization or exact-discrimination problem already been solved?
9. Which primary references are missing?
10. Does the 2013 localized-detection literature already imply the main proposed result?

### D. Feasibility

11. Is exact trace distance for this one-mode Gaussian-state pair realistically obtainable analytically?
12. If not, is controlled Fock-basis truncation with certified tail error defensible?
13. Which numerical or conceptual failure mode is most likely?

### E. Scope and publication potential

14. What is the smallest result that would constitute a nontrivial paper?
15. Which current claims are overstated or should be prohibited?
16. Should the project proceed, be reformulated, or stop?

## Preferred review format

Please use one of the following:

### Option 1 — GitHub review

Leave line comments directly in draft PR #2 and finish with one top-level review containing:

- **Recommendation:** proceed / reformulate / stop
- **Fatal objections**
- **Nonfatal objections**
- **Missing literature**
- **Minimal publishable target**
- **Suggested next step**

### Option 2 — Single report file

Create:

`reviews/reviewer_1_report.md`

using `reviews/STAGE_0_REVIEW_TEMPLATE.md` as the structure.

## Review standard

Please distinguish clearly between:

- established fact;
- plausible interpretation;
- unverified conjecture;
- known prior result;
- fatal flaw;
- remediable weakness.

A short but technically decisive review is preferable to a long general discussion.

## Confidentiality and authorship

The repository is private. Please do not circulate the materials outside the agreed review group.

This review does not imply authorship. Any later authorship would depend on substantive scientific contribution and would be discussed separately.
