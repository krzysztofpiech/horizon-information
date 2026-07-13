# O2b1 Execution Report (Kimi)

**Branch:** `ai/C-two-sector-o2b1-direct-d-ranking-v01`
**Date:** 2026-07-13
**Executor:** Kimi (independent reviewer K)
**Package author:** Claude (reviewer C)

## Environment

| Component | Version |
|---|---|
| Python | 3.11 |
| NumPy | 2.2.5 (requirements: 2.4.6) |
| SciPy | 1.16.2 (requirements: 1.17.1) |

Note: versions differ from pinned requirements but all assertions and smoke test passed.

## Execution log

### 1. Smoke test
```
SMOKE TEST PASSED: F=0.19123997 qcb_half=0.17355034 D_N=0.65057224 trace_ent=0.99999691
```
✅ PASSED (7.2s)

### 2. Stage 1 — 10 points × 2 cutoffs = 20 tasks

| Point | aL | mag | phase | nmax=600 p_N | nmax=1000 p_N | drift | Status |
|---|---|---|---|---|---|---|---|
| **L1** | 4.789 | 1.814 | 2.638 | 0.078133 | **0.078125** | 8.0e-06 | ✅ |
| **L2** | 4.664 | 1.864 | 2.711 | 0.078164 | **0.078157** | 7.3e-06 | ✅ |
| **L3** | 4.547 | 1.927 | 2.889 | 0.078360 | **0.078353** | 6.5e-06 | ✅ |
| **L4** | 5.164 | 1.673 | 2.373 | 0.078388 | **0.078377** | 1.1e-05 | ✅ |
| **L5** | 4.172 | 2.077 | 2.953 | 0.078962 | **0.078957** | 4.9e-06 | ✅ |
| **M1** | 13.563 | 1.175 | 0.281 | 0.080322 | **0.080298** | 2.4e-05 | ✅ |
| **M2** | 12.469 | 1.184 | 0.347 | 0.080374 | **0.080351** | 2.4e-05 | ✅ |
| **C24** | 23.531 | 1.110 | 0.069 | 0.083627 | **0.083595** | 3.2e-05 | ✅ |
| SRC | 38.701 | 1.000 | 0.000 | 0.101050 | **0.101006** | 4.5e-05 | ✅ |
| S1A | 28.250 | 1.088 | 0.065 | 0.086125 | **0.086090** | 3.5e-05 | ✅ |

All 20 tasks: **0 failures, 0 assertion violations, 0 timeout**.

### 3. merge_results.py
```
merged 20 task rows; ranking rows: 10
```
✅ PASSED

## Ranking (by p_1000)

| Rank | Tie | Point | p_1000 | vs SRC (p=0.101006) |
|---|---|---|---|---|
| 1 | 1 | L1 | 0.078125 | gain 0.022881 |
| 2 | 2 | L2 | 0.078157 | gain 0.022849 |
| 3 | 3 | L3 | 0.078353 | gain 0.022652 |
| 4 | 4 | L4 | 0.078377 | gain 0.022628 |
| 5 | 5 | L5 | 0.078957 | gain 0.022049 |
| 6 | 6 | M1 | 0.080298 | gain 0.020707 |
| 7 | 7 | M2 | 0.080351 | gain 0.020655 |
| 8 | 8 | C24 | 0.083595 | gain 0.017411 |
| — | — | S1A | 0.086090 | — |
| — | — | SRC | 0.101006 | baseline |

All 8 shortlist points show improvement over SRC. All are labeled "pending covariance cross-check" (no `--xcheck-tol` supplied).

## Error report

**No execution errors.** All tasks completed successfully:
- Smoke test matched pinned values within tolerance
- All physicality assertions passed (Hermiticity, positive definiteness, det ≥ 1)
- All inequality assertions passed (FvG bounds, p_N ≤ Q/2 + allowance)
- All traces > 0.99999 at nmax=1000
- All drifts |p_1000 − p_600| < 2e-4 (all resolved)

## Files generated

| File | Rows | Description |
|---|---|---|
| `results/task_*.json` | 20 | Individual task outputs (preserved locally) |
| `results/task_*.csv` | 20 | Individual task CSV rows |
| `C_O2B1_ALL_RESULTS.csv` | 20 | Merged all results |
| `C_O2B1_RANKING.csv` | 10 | Ranking table (8 shortlist + 2 controls) |

## Next steps (not executed)

- Stage 2: nmax=1400 for top 4 candidates by p_1000 (L1, L2, L3, L4)
- Independent-quadrature covariance cross-check (Gemini G1b-style)
- Re-run merge with `--xcheck-tol` after cross-check

---
*Stopped as instructed. No code changes made.*
