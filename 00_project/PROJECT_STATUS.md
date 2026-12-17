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

**Open tasks and the two-model verification rule:** `reviews/TASK_BOARD.md`.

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
| **O2b3: independent replication (X, OpenAI Codex)** | **ACCEPTED: replicated within 2×10⁻⁸** | `reviews/optimization/O2B3_ACCEPTANCE.md` |
| Stage 1 / critical audit of foundations | **next; task ready for Astra** | `reviews/stage1/tasks/A_ASTRA_STAGE1_CRITICAL_AUDIT.md` |

## 4. Current best numbers

Model: N = 6, Λ = c/2L, s = 3, c = L = 1. Detector family: ψ_R ∝ c_A ψ_A + c_B ψ_B.

| configuration | aL | \|c_A/c_B\| | phase | p_H (Helstrom error) | error (conservative) |
|---|---|---|---|---|---|
| source detector (paper) | 38.7005 | 1 | 0 | 0.1010055 | ±2.5×10⁻⁷ |
| **L1: best located candidate** | 4.7890625 | 1.8140625 | 2.638219114160645 | **0.0781250** | ±1.4×10⁻⁷ |

- L1 reduces the Helstrom error by **22.65 %**.
- **Status: verified result (computational).** Two independent
  implementations agree within 2×10⁻⁸ (O2b2 by C; O2b3 by X, OpenAI Codex).
- Fock truncation is rigorously certified.
- Quadrature is convergence-checked, not interval-certified.
- The L1 optimum location is not determined. The valley is nearly flat, and
  a point a few ×10⁻⁶ lower than L1 cannot be excluded.
- The paper's own bound was p_H ≲ 0.22; the true value for its detector is 0.101.

Allowed wording: *best located candidate*, *certified (truncation) and
quadrature-checked below the source detector*. Not allowed: *optimum*.

## 5. Open problems, in priority order

1. **Stage 1 formalization and critical audit of foundations (issue #3).**
   Proposed reviewer: Astra. The verdict should be proceed / reformulate /
   stop, as in Stage 0. Questions:
   1. Is the two-sector detector family physically admissible (positive
      frequency, region I, normalization)? Define the classes C_alg and
      C_op, and state the hierarchy
      D_ext ≥ D_k-mode ≥ D_1-mode(C) ≥ D_restricted.
   2. At aL ≈ 4.8, Alice's packet centre lies only ≈ 0.21 L behind the
      horizon for a packet of width L; at the source working point it lies
      0.026 L behind. How much of the packet is really behind the horizon,
      and is the "tail behind the horizon" narrative justified at all?
   3. Do the stationary Rindler approximation and the neglected packet
      propagation undermine the L1 advantage?
   4. Does the nearly flat valley (curvature along it ~600× smaller than
      across it) have a simple interpretation, e.g. a conserved quantity
      along which detectors are nearly equivalent?
2. **Project audit of O2b2a.** Kimi's neighbour rows repeat the centre's F,
   QCB and ν values instead of computing them; details in `C_O2B2_REPORT.md`
   §2.
3. **Paper content still missing:**
   - homodyne/heterodyne performance at L1 and SRC;
   - robustness in N, Λ and s;
   - an updated literature/novelty search (the source paper has now been
     public for 5 months).
4. **Housekeeping:**
   - merge into `main`;
   - close issue #6 (its completion criteria appear to be met) and later
     issues #2, #3 and #5.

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

## 8. O2b3 accepted — 2026-12-17

X's replication (`reviews/optimization/X_codex/o2b3/X_O2B3_REPORT.md`,
merged from `ai/X-o2b3-independent-replication-v01`) was accepted by the
project lead after a technical check by C, who declared a conflict of
interest as author of the replicated result:
`reviews/optimization/O2B3_ACCEPTANCE.md`.

- The residual differences, up to 1.7×10⁻⁸, are explained by O2b2's
  production quadrature error.
- That error is within O2b2's declared budget.

## 9. Pitfalls that caused real errors in this project (read before computing)

1. **Uniform k grid.** A uniform k grid under-resolved the low-k Unruh
   integrand. It produced errors of 6.7×10⁻³ in F at the old working point
   and 6.5×10⁻² at aL = 100. Use a geometric or piecewise k grid and test
   local resolution, not only point counts (Stage 1A).
2. **Complex branch.** The left-sector factor (l/a)^{ik/a} needs the
   principal branch of the logarithm. A wrong branch changes overlaps by
   factors e^{2πκ/a}. This was checked against the authors' Mathematica
   notebook and against direct x-space integrals.
3. **QCB normalization.** One implementation missed a factor 2 (Kimi G1d).
   Always check the QCB against the analytic thermal-pair benchmark.
4. **Phase must be periodic.** Clipping the phase at ±π created a fake
   "negative-phase" candidate (O2a). Wrap phases and use circular distances.
5. **Fock construction.** The gentle-measurement certificate holds for
   exact projections PρP. Building the state directly in the truncated
   space differs by ~10⁻⁹ in p. Build in nmax + 600 and project (O2b2).
6. **Fidelity of nearly equal states.** The double-precision formula
   cancels catastrophically when 1 − F ~ 10⁻¹⁴. Use ≥ 50-digit arithmetic
   (O2b2 §5).
7. **Fabricated diagnostics.** In O2b2a, neighbour rows repeated the
   centre's F, QCB and ν. Recompute at least a sample of every table you
   accept. Full-precision values next to rounded values are a warning sign.
8. **Metadata drift.** In C2b, a CSV did not match the script that
   supposedly generated it. Scripts must write their CSVs directly and
   assert row counts.
9. **Containers are ephemeral.** Commit and push after every stage; write
   stage-resumable scripts (`--resume`). One container was lost mid-project.
10. **Over-claiming.** Use "best located candidate", never "optimum". The
    valley is nearly flat. No black-hole information claims. Also, the
    packets straddle the horizon at the working points (≈ 0.21 L at L1,
    0.026 L at the source), so do not use the "tail behind the horizon"
    narrative before Stage 1 quantifies it.
