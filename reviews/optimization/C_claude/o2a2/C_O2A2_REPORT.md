# C_O2A2 — Boundary and periodic-seam closure report

- Reviewer ID: C (Claude, Anthropic; session model `claude-fable-5`)
- Date: 2026-07-13
- Branch: `ai/C-two-sector-o2a2-boundary-closure-v01`
- Task: `reviews/optimization/tasks/C_O2A2_BOUNDARY_AND_SEAM_CLOSURE.md`
- Inputs read: `C_O2A_REPORT.md`, `C_O2A_SHORTLIST.csv`,
  `C_O2A_PROJECT_AUDIT.md`, GitHub issue #6
- Scope compliance: covariance-level only; **no Fock construction, trace
  distance or Helstrom evaluation**; no exact/family/global optimum claim.

## 1. What was fixed relative to O2a

1. **Periodic phase arithmetic everywhere** (audit item 1): canonical phase
   in [−π, π); `wrap()` in every refinement step and profile point (never
   clipped in phase); circular distance in deduplication and in the shortlist
   duplicate assertion. The scan grid is parameterized by unwrapped
   θ ∈ [2.10, 2π − 2.10] (54 points, step 0.0386 ≤ 0.04), so the seam ±π is
   an ordinary interior grid line. The O2a seam/profile point was re-refined
   from its wrapped representation (4.5, 1.9781, +3.0666), as mandated.
2. **Joint lower-boundary test** (audit item 2): a single joint scan over
   aL ∈ [3.0, 6.0] (step 0.125) × mag ∈ [1.50, 2.60] (step 0.025) × the
   seam-crossing arc — 25 × 45 × 54 = **60 750 grid points** — so a
   correlated (aL ↓, mag ↑, phase ↑) continuation cannot hide from
   one-dimensional profiles.
3. **No periodic duplicates in the shortlist** (audit item 3): asserted
   programmatically using circular distance.

## 2. Row counts and physicality

Asserted by `C_O2A2_CLOSE.py` and re-counted from the CSV: grid 60 750;
refine 1 680; candidate diagnostics 36 (9 circularly distinct candidates ×
{screen, production, phase-0, wrapped mirror}); wrapped profiles 351
(9 × 3 × 13); controls 2; **total 62 819 data rows**; **exactly 8 shortlist
rows**. Wall time 244 s. Physicality holds everywhere: minimum ordinary
eigenvalue 0.58883 > 0; minimum symplectic eigenvalue 9.33846 ≥ 1.

## 3. Closure results

**Valley bottom (best located family-L candidate, closure domain):**
**(aL = 4.7891, mag = 1.8141, phase = +2.6382), F = 0.141712**
(QCB/2 = 0.13715; production-quadrature ΔF = 1.1×10⁻⁷) — marginally below
and essentially at the O2a leader (4.75, 1.827, 2.640; F = 0.141719).
Interior in aL and magnitude (exact/near-boundary flags: interior), with
interior wrapped 1D profiles in all three coordinates.

**The correlated continuation dies out.** Chasing the valley jointly toward
smaller aL and larger magnitude across the seam gives monotonically rising
fidelity once past the bottom:

| along-valley point | F |
|---|---|
| (4.789, 1.814, +2.638) | 0.141712 (bottom) |
| (4.547, 1.927, +2.889) | 0.142171 |
| (4.414, 1.977, +2.929) | 0.142474 |
| (4.328, 2.002, +2.844) | 0.142614 |
| (4.172, 2.077, +2.953) | 0.143474 |
| (3.922, 2.202, +3.061) | 0.145540 |
| (3.539, 2.427, −3.041 wrapped) | 0.150939 |

**Slab tests:** min F over all evaluated points with aL ≤ 3.25 is 0.15724;
with mag ≥ 2.50 it is 0.15404 — both far above the valley bottom. **Edge
trends:** best-F of the first three aL columns (3.0, 3.125, 3.25) =
(0.1926, 0.1680, 0.1572) — improving *away* from the aL = 3 edge; best-F of
the last three mag rows (2.55, 2.575, 2.60) = (0.1545, 0.1555, 0.1568) —
worsening *toward* the mag = 2.60 edge. Neither outer boundary attracts.

**Seam resolution:** the re-refined O2a seam/profile seed converges to
(4.516, 1.956, +3.030) with F = 0.142778 — a shoulder of the same valley,
not a separate basin; the former "L−" shortlist entry is retired (it was the
periodic image of the seam line). The wrapped mirror of every retained
candidate is worse than the candidate itself.

**Controls (report-only, production quadrature):** source (38.7005, 1, 0):
F = 0.19124, QCB/2 = 0.17355; Stage 1A point (28.25, 1.0875, 0.06545):
F = 0.15844, QCB/2 = 0.14999.

## 4. Revised O2b shortlist (exactly eight, physically distinct)

`C_O2A2_SHORTLIST.csv`; circular-duplicate assertion passed.

| # | window | aL | mag | phase | F | rule |
|---|---|---|---|---|---|---|
| 1 | L | 4.7891 | 1.8141 | +2.6382 | 0.141712 | best located family-L candidate |
| 2 | L | 4.6641 | 1.8641 | +2.7113 | 0.141774 | valley diversity (circular distance > 1) |
| 3 | L | 4.5469 | 1.9266 | +2.8892 | 0.142171 | valley diversity |
| 4 | L | 5.1641 | 1.6734 | +2.3727 | 0.142295 | valley diversity |
| 5 | M | 13.5625 | 1.1750 | +0.2812 | 0.146124 | O2a provenance (unchanged) |
| 6 | M | 12.4688 | 1.1844 | +0.3469 | 0.146266 | O2a provenance (unchanged) |
| 7 | cont. | 23.5312 | 1.1100 | +0.0688 | 0.153085 | O2a provenance (unchanged) |
| 8 | L | 4.1719 | 2.0766 | +2.9527 | 0.143474 | diversity rule (max min circular distance among near-floor) |

All family-L entries are circularly distinct samples of one valley (spacing
enforced by the normalized circular distance rule); entry 8 doubles as the
along-valley outlier for O2b's robustness check. The canonical source
detector and the Stage 1A candidate remain O2b controls outside the eight
slots.

## 5. Notes for O2b (unchanged from O2a where applicable)

- Fidelity/QCB rank candidates only; **nothing here shows any family-L
  candidate beats the source detector's p_H ≈ 0.101** — that is O2b's
  direct-D job (moderate-cutoff ranking, then certified evaluation of the
  top 2–3, then independent finalist check).
- Family-L states are strongly squeezed (λ_max(σ) ≈ 190 at the leader);
  size Fock cutoffs from λ_max, not from ν.
- Phase must be handled periodically in any further parameter work.

## 6. Verdict

Per the task decision rule — the best retained family-L candidate is
interior (not exact/near the aL or magnitude outer boundaries), and neither
boundary slab contains a competitive point nor a decreasing trend toward
either outer boundary:

**DOMAIN CLOSED FOR O2B**
