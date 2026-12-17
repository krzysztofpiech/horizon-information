# Project status and handoff — read this first

**Last updated:** 2026-12-17 by reviewer C (Claude).
**Purpose:** let any AI model or person resume work without access to
earlier chat sessions. Update this file at the end of every task.

## 1. Where the work lives

All current work is on branch **`claude/github-repo-access-hw6bmg`**, which
merges every project branch up to `ai/K-o2b2a-local-direct-d-sensitivity-v01`
plus the O2b2 certification. **`main` is far behind**: it holds only the
Stage 0 basics. New work should branch from `claude/github-repo-access-hw6bmg`
until the project lead merges it into `main`.

Rules that still bind every contributor:

- `reviews/REVIEW_PROTOCOL.md`: identity header, unique IDs and file names,
  evidence labels.
- `reviews/CHANGELOG_FOR_REVIEWERS.md`: read the newest entry first.
- Prohibited claims: optimum, global or family optimum; information
  escaping a black hole; Page curve; unitarity; paradox resolution.

## 2. The research question (one paragraph)

The source paper (Michalski & Dragan, PRA 114, 012420 (2026),
arXiv:2512.24424v2, frozen in `01_source_paper/archive/`) shows that an
accelerated detector outside a Rindler horizon can distinguish an entangled
two-packet preparation from a locally equivalent separable one. The paper
uses one hand-built detector mode and only fidelity bounds. This project
asks two questions:

- what is the true minimum discrimination error (Helstrom) for that
  detector;
- how much lower can the error go with a better detector mode, in a clearly
  defined detector class?

## 3. Stage map

| Stage | Status | Key file |
|---|---|---|
| 0: concept review | done; proceed after reformulation | `reviews/reviewer_1_report.md`, `reviews/stage0/` |
| 1: formalization (issue #3) | **NOT DONE**: only instructions exist | `reviews/stage1/REVIEWER_INSTRUCTIONS_FORMALIZATION.md` |
| 1A: validation of the source pipeline | PASS WITH CORRECTIONS | `reviews/stage1a/STAGE1A_DECISION.md` |
| O1, O2a, O2a2: covariance screening | done; domain closed | `reviews/optimization/C_claude/o1`, `o2a`, `o2a2` |
| O2b1: direct-D ranking | done | `reviews/optimization/C_claude/o2b1_handoff/` |
| K3: piecewise quadrature cross-check | accepted | `reviews/optimization/K_kimi/o2b1_piecewise_xcheck/` |
| O2b2a: local sensitivity (Kimi) | verdict valid; diagnostic columns defective | `reviews/optimization/K_kimi/o2b2a_sensitivity/` |
| **O2b2: certification** | **done: L1 CERTIFIED BELOW SOURCE** | `reviews/optimization/C_claude/o2b2/C_O2B2_REPORT.md` |
| O2b3: independent replication | **next; open to another model** | `reviews/optimization/tasks/O2B3_INDEPENDENT_REPLICATION.md` |

## 4. Current best numbers

Model: N = 6, Λ = c/2L, s = 3, c = L = 1. Detector family: ψ_R ∝ c_A ψ_A + c_B ψ_B.

| configuration | aL | \|c_A/c_B\| | phase | p_H (Helstrom error) | error (conservative) |
|---|---|---|---|---|---|
| source detector (paper) | 38.7005 | 1 | 0 | 0.1010055 | ±2.5×10⁻⁷ |
| **L1: best located candidate** | 4.7890625 | 1.8140625 | 2.638219114160645 | **0.0781250** | ±1.4×10⁻⁷ |

- L1 reduces the Helstrom error by **22.65 %**.
- Fock truncation is rigorously certified.
- Quadrature is convergence-checked, not interval-certified.
- The L1 optimum location is not determined. The valley is nearly flat, and
  a point a few ×10⁻⁶ lower than L1 cannot be excluded.
- The paper's own bound was p_H ≲ 0.22; the true value for its detector is 0.101.

Allowed wording: *best located candidate*, *certified (truncation) and
quadrature-checked below the source detector*. Not allowed: *optimum*.

## 5. Open problems, in priority order

1. **O2b3: independent end-to-end replication** of L1 and SRC by a model
   other than C. Ready-to-run task:
   `reviews/optimization/tasks/O2B3_INDEPENDENT_REPLICATION.md`. It promotes
   the result from provisional to verified.
2. **Project audit of O2b2a.** Kimi's neighbour rows repeat the centre's F,
   QCB and ν values instead of computing them; details in `C_O2B2_REPORT.md`
   §2.
3. **Stage 1 formalization (issue #3).** Tasks:
   - define the detector classes C_alg and C_op;
   - state the hierarchy D_ext ≥ D_k-mode ≥ D_1-mode(C) ≥ D_restricted;
   - give the physical interpretation of the low-acceleration valley. At
     aL ≈ 4.8, Alice's packet centre is only ≈ 0.21 L behind the horizon for
     a packet of width L, so how much of the packet lies outside must be
     quantified before any "tail behind the horizon" narrative is used.
4. **Paper content still missing:**
   - homodyne/heterodyne performance at L1 and SRC;
   - robustness in N, Λ and s;
   - an updated literature/novelty search (the source paper has now been
     public for 5 months).
5. **Housekeeping:**
   - merge into `main`;
   - update `00_project/claims_register.md`;
   - close issues #2, #3, #5 and #6 when their criteria are met.

## 6. How to run the certified computation

Frozen physics: `reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py`,
SHA-256 `31c926fccb800abfea0bc466315913aa3d65531226e17c18e995539598ce26ea`.

```
pip install numpy==2.4.6 scipy==1.17.1 mpmath==1.3.0
cd reviews/optimization/C_claude/o2b2 && python3 C_O2B2_CERTIFY.py --resume
```

Expected run time: about 15 minutes on 4 CPU cores.

## 7. Contributor notes

- Gemini AI Studio cannot push to GitHub. It returns a zip, and the project
  owner uploads it.
- Kimi has pushed directly to `ai/K-…` branches.
- Do not trust any number without recomputing it. One defect of exactly this
  kind (copied diagnostic columns) was found in O2b2a.

## 8. X branch addendum — 2026-12-17

O2b3 is complete on this branch, pending project lead review. This supersedes the “next” label above for this branch only. See [X report](../reviews/optimization/X_codex/o2b3/X_O2B3_REPORT.md). All seven comparisons passed. A separate computational worker received no §5 values. The coordinator saw §5 at intake. The projected error reduction at 2200 levels was 0.0228804482. Quadrature remains convergence-tested only. No detector search or change to O2b2 results. Next suggested review is O2b2a diagnostic columns.
