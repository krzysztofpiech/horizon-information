# C_O1 — Broad covariance-level screening report

- Reviewer ID: C (Claude, Anthropic; session model `claude-fable-5`)
- Date: 2026-07-13
- Branch: `ai/C-two-sector-optimization-below24-v01`
- Task: `reviews/optimization/tasks/C_O1_BROAD_SCREENING.md` (screening only;
  no Fock evaluations; no optimum claims)
- Inputs read: `STAGE1A_CROSS_MODEL_SYNTHESIS.md`, `STAGE1A_DECISION.md`,
  `K_kimi/c2b/C2B_PROJECT_AUDIT.md`, GitHub issue #6
- Objectives: fidelity on the full grid; corrected Gaussian QCB on finalists;
  Helstrom interval `(1−√(1−F))/2 ≤ p_H ≤ √F/2`. **No trace-distance ranking
  is inferred from fidelity or QCB ranking anywhere in this report.**

## 1. Executive summary (allowed wording only)

The screening of the two-sector family over aL ∈ [4, 30], mag ∈ [0.60, 1.60],
phase ∈ [0, π] locates a **previously unexplored low-acceleration candidate
region**: the best covariance-level screening candidates sit near
**aL ≈ 5.7–7.0 with strong Alice-sector over-weighting (mag ≈ 1.44–1.60) and
large relative phase (≈ 1.7–2.6 rad)**, reaching screening fidelity
**F ≈ 0.1442–0.1448** — substantially below both prior checkpoints
(Kimi C2b boundary candidate: F = 0.15360; Claude S1A candidate: F = 0.15844;
source detector: F = 0.19124). All leading candidates are **interior** to the
stated domain in all three coordinates. These are *candidate basins* at the
covariance level; direct trace-distance ranking is deliberately left to O2.

## 2. Method and row-count verification

Grid: 27 (aL, step 1.0) × 21 (mag, step 0.05) × 25 (phase, uniform on [0, π])
= **14 175 coarse rows**. Basin detection: strict 26-neighbourhood lattice
minima (11 found), deduplicated with radii (ΔaL ≤ 2.0, Δmag ≤ 0.1,
Δphase ≤ 0.3), topped up to 20 distinct candidates with the best
non-duplicate grid points (documented in `C_O1_FINALISTS.csv` via seed
columns). Each candidate refined by three 3×3×3 shrinking-grid
covariance-level rounds (final steps: ΔaL = 0.125, Δmag = 0.00625,
Δphase = 0.0164), clipped to the domain.

Row counts printed by `C_O1_SCREEN.py` and verified against the CSVs:

| kind | rows |
|---|---|
| coarse | 14 175 |
| refine | 1 620 |
| finalist | 20 |
| finalist_prod (production quadrature) | 6 |
| phase0 comparisons | 20 |
| mirror_negphase (finalist mirrors) | 20 |
| diag_negphase (coarse diagnostic) | 144 |
| checkpoints (3 × 2 quadratures) | 6 |
| profiles (5 basins × 3 axes × 13) | 195 |
| **total `C_O1_ALL_RESULTS.csv` data rows** | **16 206** |
| **`C_O1_FINALISTS.csv` data rows** | **20** |

Physicality: the minimum symplectic eigenvalue over **all** evaluated
covariance matrices is 10.5013 ≥ 1 — every evaluated state is physical.

## 3. Checkpoints (validation against accepted values)

| checkpoint | quadrature | F | QCB/2 |
|---|---|---|---|
| source (38.7005, 1, 0) | screen | 0.19123993 | 0.17355031 |
| source (38.7005, 1, 0) | production | 0.19123997 | 0.17355034 |
| Claude S1A (28.25, 1.0875, 0.06545) | screen | 0.15844359 | 0.14999478 |
| Claude S1A | production | 0.15844366 | 0.14999482 |
| Kimi C2b (24.0, 1.11, 0.05) | screen | 0.15360211 | 0.14637697 |
| Kimi C2b | production | 0.15360219 | 0.14637703 |

The production-quadrature source values reproduce the Stage 1A canonical
F = 0.19123997 and QCB/2 = 0.17355034 exactly to the digits quoted in
`STAGE1A_DECISION.md`.

## 4. Top-20 distinct candidates (refined, screening quadrature)

Full data in `C_O1_FINALISTS.csv`. Leading entries:

| # | aL | mag | phase | F | QCB/2 | p_H interval |
|---|---|---|---|---|---|---|
| 1 | 5.875 | 1.5063 | 2.3071 | 0.144421 | 0.139164 | [0.0375, 0.1900] |
| 2 | 6.000 | 1.4625 | 2.0126 | 0.144925 | 0.139490 | [0.0376, 0.1903] |
| 11 | 5.750 | 1.5938 | 2.6344 | 0.144495 | 0.139316 | [0.0376, 0.1901] |
| 3 | 14.125 | 1.1750 | 0.2291 | 0.146168 | 0.140712 | [0.0380, 0.1912] |
| 6 | 6.375 | 1.4437 | 2.3726 | 0.146566 | 0.140824 | [0.0381, 0.1914] |
| 9 | 12.875 | 1.1625 | 0.4091 | 0.146274 | 0.140740 | [0.0380, 0.1912] |

Structure: the candidates fall into two families —

- **family L (new, low acceleration):** aL ≈ 5.7–9, mag ≈ 1.3–1.6,
  phase ≈ 1.1–2.6; the (aL, mag, phase) coordinates co-vary smoothly,
  strongly suggesting one **curved valley** rather than isolated basins
  (basins 1, 2, 4, 6, 11, 13 are dedupe-distinct samples of it);
- **family M (continuation of the Stage 1A / C2b trend):** aL ≈ 11–19,
  mag ≈ 1.08–1.18, phase ≈ 0.05–0.47, F ≈ 0.1462–0.1492 — the trend that
  produced the C2b boundary point at aL = 24 continues to improve below 24
  and flattens around aL ≈ 12–16.

## 5. Boundary analysis

**No refined candidate lies on any domain boundary** (all boundary flags
false in `C_O1_FINALISTS.csv`). Two proximity notes:

1. basin 11 refined to mag = 1.5938, within 0.006 of the mag = 1.60 edge and
   with the largest phase (2.63); the family-L valley may continue toward
   larger magnitudes with still larger phases — O2 should extend the mag
   domain upward (e.g. to 2.0) for family L;
2. the best aL values (5.75–6.0) are comfortably interior to the lower edge
   aL = 4 (F rises steeply below aL ≈ 5.5; see profiles).

The C2b "boundary candidate" question posed by issue #6 is answered at the
covariance level: the improvement trend does **not** terminate at aL = 24;
it continues smoothly to aL ≈ 12–16 (family M) and a distinct, better,
large-phase valley (family L) opens below aL ≈ 9.

## 6. One-dimensional profiles through the leading basins

All 1D profiles (13 points per axis per basin, 5 basins, in
`C_O1_ALL_RESULTS.csv` as `profile_*`) show interior single minima:

| basin | axis | profile min F | at | interior |
|---|---|---|---|---|
| 1 | aL | 0.144421 | 5.875 | yes (edges 0.455 / 0.296) |
| 1 | mag | 0.144421 | 1.5063 | yes (edges 0.205 / 0.161) |
| 1 | phase | 0.144194 | 2.2571 | yes (edges 0.146 / 0.154) |
| 2 | aL | 0.144925 | 6.000 | yes |
| 2 | mag | 0.144925 | 1.4625 | yes |
| 2 | phase | 0.144813 | 2.0626 | yes |
| 3 | aL | 0.146168 | 14.125 | yes |
| 3 | mag | 0.146168 | 1.1750 | yes |
| 3 | phase | 0.146168 | 0.2291 | yes |

Resolution note: the basin-1 phase profile (step 0.05) finds F = 0.144194 at
phase 2.257, marginally below the shrinking-grid refinement value (0.144421
at 2.307) — the coordinate-descent refinement is accurate here only to
~0.05 in phase and ~2×10⁻⁴ in F. Adequate for screening; O2 must re-refine
locally around its selected finalists.

## 7. Phase-zero versus phase-optimized

At every family-L candidate the phase is essential, not a correction:
e.g. basin 1 has F = 0.1444 at phase 2.31 versus F = 0.2637 at phase 0
(same aL, mag); basin 2: 0.1449 vs 0.2780. In family M the effect is
moderate but material (basin 3: 0.1462 vs 0.1558; basin 5: 0.1483 vs
0.2446). QCB ranks the same way at every finalist (`phase0` rows). The
Stage 1A non-promotion of a "resolved nonzero optimum phase" concerned the
small-phase region near the old candidate; the large-phase family-L valley
is a different, far stronger phase effect at the covariance level.

## 8. Phase-reflection (mirror) analysis

Phase reflection φ → −φ is **not** a symmetry of the family (the sector
cross-overlaps J_A, J_B are complex): over the diagnostic grid the
asymmetry reaches |F(−φ) − F(+φ)| = 0.357, and the finalist mirror scan
(`mirror_negphase` rows; `F_mirror` column) confirms material asymmetry at
the leading basins. Consequence: **the task domain phase ∈ [0, π] covers
only half of the cA-plane.** In the mirror scan of the 20 finalists, the
positive-phase variant strictly beats its reflection at **all 20** candidates
(F(−φ) − F(+φ) ranges from +0.0017 to +0.34), so within the located basins
the screened half-plane contains the better member of each mirror pair. One
nuance from the coarse diagnostic: in the *old* candidate region a single
sampled negative-phase point (aL = 28, mag = 1.1, φ = −0.131) improved on its
positive counterpart by 1.7×10⁻⁴ — negligible relative to family-L gains but
proof that the reflection ordering is not universal. O2 should spot-check
mirrored phases of its selected finalists (cheap covariance evaluations)
rather than assume the ordering.

## 9. Screening vs production quadrature

At the source checkpoint and the six leading finalists, screening
(nl = 3000, nk = 2000) versus production (nl = 6000, nk = 4000) quadrature
differ by |ΔF| ≤ 1.2×10⁻⁷ (`finalist_prod` rows, `dF_quad` column). The
screening quadrature is therefore far more accurate than any decision made
with it; quadrature is not a limiting factor for O1 conclusions.

## 10. Recommendations for O2 (finalist selection)

1. Include at least: the family-L floor (basins 1, 2, 11, plus one of
   6/13 for valley coverage), the family-M floor (basins 3, 9, 12), and the
   two prior checkpoints for continuity.
2. Extend the mag domain above 1.60 (family L presses toward it) and screen
   the mirrored phases of the selected finalists before Fock ranking.
3. Re-refine locally at covariance level (the O1 shrinking-grid descent is
   accurate to ~0.05 in phase near flat valley floors).
4. Only then rank by direct truncated-Fock trace distance with certified
   truncation error, per issue #6 items 5–8.

## 11. Claim-restriction compliance

This report claims only *best covariance-level screening candidates*,
*candidate basins* and boundary/interiority statements within the stated
domain. No exact/family/global optimum is claimed, no Helstrom error is
reported for any reweighted candidate, and no Fock computation was run.
