# C_O2A — Targeted local covariance refinement report

- Reviewer ID: C (Claude, Anthropic; session model `claude-fable-5`)
- Date: 2026-07-13
- Branch: `ai/C-two-sector-o2a-local-refinement-v01`
- Task: `reviews/optimization/tasks/C_O2A_LOCAL_COVARIANCE_REFINEMENT.md`
- Inputs read: `C_O1_REPORT.md`, `C_O1_FINALISTS.csv`,
  `C_O1_PROJECT_AUDIT.md`, GitHub issue #6
- Scope compliance: covariance-level only; **no Fock construction, trace
  distance or Helstrom evaluation was run**; claims restricted to the allowed
  wording (locally refined covariance-level candidates, window comparisons,
  recommended O2b shortlist).

## 1. Executive summary

The three signed-phase windows were screened (grid counts below), all
candidate basins were jointly refined, and the required **eight-point
diversified shortlist** was produced (`C_O2A_SHORTLIST.csv`). Main findings:

1. **The family-L valley floor is interior.** With the magnitude domain
   extended to 2.20, the best locally refined covariance-level candidate is
   **(aL = 4.750, mag = 1.827, phase = 2.640) with F = 0.141719**
   (QCB/2 = 0.137157) — interior in all three coordinates, with interior 1D
   profiles. The valley trajectory (aL ↓, mag ↑, phase ↑ co-varying) flattens
   and turns: F rises again both below aL ≈ 4.75 and above mag ≈ 1.92.
2. **No independent negative-phase basin exists.** The only competitive L−
   candidate refines onto the **phase seam −π**, which is the periodic image
   of +π (numerically confirmed: its "mirror" F equals its own F). Away from
   the seam, the best interior L− point is far worse (F = 0.164). The
   negative half-plane adds no new basin; the phase coordinate should be
   treated as periodic in O2b.
3. **Family M is confirmed and refined** (floor F ≈ 0.14612 at
   aL ≈ 13.6, mag ≈ 1.175, phase ≈ 0.28); the aL = 24 continuity point
   improves slightly under local refinement (F = 0.15309 at 23.53) and its
   aL-profile still points downhill toward the M floor — consistent with one
   monotone trend from the old C2b point into family M.
4. O1 audit items addressed: positive definiteness now asserted via minimum
   ordinary eigenvalues (global min 0.5889 > 0, on top of symplectic
   min 9.656 ≥ 1); production quadrature re-evaluates **every** kept
   candidate (max |ΔF| = 1.14×10⁻⁷ across all 20).

## 2. Grids and row-count verification

| window | aL | mag | phase | points |
|---|---|---|---|---|
| L+ | [4.5, 9.5] step 0.25 (21) | [1.15, 2.20] step 0.025 (43) | [1.0, π], 44 pts (step ≈ 0.0498) | 39 732 |
| L− | same (21) | same (43) | [−π, −1.0], 44 pts | 39 732 |
| M | [9.0, 20.0] step 0.5 (23) | [1.00, 1.40] step 0.025 (17) | [−0.8, 0.8], 33 pts (0.05) | 12 903 |

Row counts (asserted by the script and re-counted from the CSV):
grid 92 367; refine 2 730; candidate diagnostics 80 (20 kept candidates ×
{screen, production, phase-0, mirror}); profiles 780 (20 × 3 axes × 13);
checkpoints 6; **total 95 963 data rows** in `C_O2A_ALL_RESULTS.csv`;
**exactly 8 rows** in `C_O2A_SHORTLIST.csv`. Wall time 610 s.

Basin detection: lattice minima 19 (L+), 5 (L−), 3 (M); after deduplication
(radii ΔaL 1.0, Δmag 0.05, Δφ 0.15) and top-up: 8 + 5 + 5 distinct seeds,
plus the 7 mandatory O1 seeds and the aL = 24 continuity box; 26 refined
candidates → 20 after final deduplication.

## 3. Refinement results (leading candidates)

| window | (aL, mag, phase) | F (screen) | QCB/2 | p_H interval | boundary |
|---|---|---|---|---|---|
| L+ | (4.7500, 1.8266, 2.6404) | 0.141719 | 0.137157 | [0.0368, 0.1882] | interior³ |
| L+ | (4.9844, 1.7484, 2.5844) | 0.141843 | 0.137249 | [0.0369, 0.1883] | interior³ |
| L+ | (4.5156, 1.9234, 2.7649) | 0.142023 | 0.137398 | [0.0369, 0.1884] | aL near |
| L− (seam) | (4.5000, 1.9781, −π) | 0.143487 | 0.138557 | [0.0373, 0.1894] | aL exact, φ exact (periodic seam) |
| L+ | (5.8594, 1.4859, 2.0344) | 0.144552 | 0.139213 | — | interior³ |
| M | (13.5625, 1.1750, 0.2812) | 0.146124 | 0.140665 | [0.0380, 0.1911] | interior³ |
| M | (12.4688, 1.1844, 0.3469) | 0.146266 | 0.140752 | — | interior³ |
| continuity | (23.5312, 1.1100, 0.0688) | 0.153085 | 0.145987 | — | own box |

All refined O1 seeds moved and improved (e.g. the basin-1 profile seed
refines to (5.719, 1.530, 2.217), F = 0.14376 — confirming the O1 audit point
that O1 finalists were not fully locally optimized), but they are dominated
by the deeper valley section found by the extended-magnitude window grid.

## 4. Required diagnostics

- **Physicality:** every evaluated pair passes both tests — minimum ordinary
  eigenvalue > 0 (global min 0.58893, an entangled-branch squeezed
  quadrature; positive definite throughout) and √det σ ≥ 1 (global min
  9.65606).
- **Screening vs production quadrature:** re-evaluated for **all 20 kept
  candidates**; max |ΔF| = 1.14×10⁻⁷ — screening quadrature is not a
  limiting factor.
- **Phase-zero comparison:** at every shortlist point, phase 0 is much worse
  in family L (e.g. 0.2426 vs 0.1417 at the leader) and moderately worse in
  family M (0.1605 vs 0.1461) — the phase remains essential.
- **Phase-reflection comparison:** mirrors are worse at every shortlist point
  except the seam candidate, whose mirror is itself (−π ≡ +π), numerically
  confirming phase periodicity.
- **1D profiles:** interior in all three coordinates for every shortlist
  candidate except the continuity anchor's aL-profile, which points downhill
  toward family M (expected: it is an anchor, not a basin).
- **Boundary status (exact / near / interior, near = within one final
  refinement step):** flagged per candidate in the CSVs; only the seam
  candidate is exact-boundary (periodic seam, not a wall) and one L+
  candidate is "near" the aL = 4.5 window edge while the *better* valley
  floor lies interior at aL = 4.75 — so no further aL extension is required
  at the covariance level.

## 5. Recommended O2b shortlist (exactly eight)

From `C_O2A_SHORTLIST.csv`, with selection rules recorded per row:

| # | window | aL | mag | phase | F | selection rule |
|---|---|---|---|---|---|---|
| 1 | L+ | 4.7500 | 1.8266 | 2.6404 | 0.141719 | L+ best F |
| 2 | L+ | 4.9844 | 1.7484 | 2.5844 | 0.141843 | valley diversity (normalized distance > 1) |
| 3 | L+ | 4.5156 | 1.9234 | 2.7649 | 0.142023 | valley diversity (normalized distance > 1) |
| 4 | L− | 4.5000 | 1.9781 | −3.1416 | 0.143487 | L− best (competitive within ΔF ≤ 0.005; periodic-seam image of +π) |
| 5 | M | 13.5625 | 1.1750 | 0.2812 | 0.146124 | M family floor |
| 6 | M | 12.4688 | 1.1844 | 0.3469 | 0.146266 | M family floor |
| 7 | cont. | 23.5312 | 1.1100 | 0.0688 | 0.153085 | aL = 24 continuity anchor |
| 8 | L+ | 5.8594 | 1.4859 | 2.0344 | 0.144552 | diversity rule (max min normalized distance among near-floor) |

Composition check: 4 × L+, 1 × L−(seam), 2 × M, 1 × continuity — satisfies
"≥3 L+, ≥1 L− (competitive), ≥2 M, 1 continuity, 1 diversity" with the
diversity slot filled by rule; not selected purely by fidelity rank (rules
recorded in the CSV).

## 6. Notes for O2b

1. Treat phase as periodic; candidate 4 duplicates the physics of a
   φ = +π point and can be parameterized either way.
2. The family-L p_H fidelity intervals remain wide ([0.037, 0.188] at the
   leader) and **nothing here shows the family-L candidates beat the source
   detector's p_H ≈ 0.101** — that determination is exactly O2b's direct-D
   job, including moderate-cutoff ranking before certified evaluation of the
   top 2–3.
3. Family-L states are strongly squeezed (minimum ordinary eigenvalue
   ≈ 0.59 with ν up to ~90): O2b should size Fock cutoffs from the largest
   covariance eigenvalue (λ_max ≈ 190 at the leader), not from ν alone.
4. Local refinement is converged at final steps (aL 0.015625, mag 0.0015625,
   phase ≈ 0.003) with profile minima interior; residual location
   uncertainty is of that order and F is flat at the ~10⁻⁴ level across it.
