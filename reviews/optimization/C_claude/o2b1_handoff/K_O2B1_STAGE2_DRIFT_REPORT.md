# O2b1 Stage 2 Drift Report (Kimi)

**Branch:** `ai/C-two-sector-o2b1-direct-d-ranking-v01`
**Date:** 2026-07-13
**Environment:** numpy 2.4.6, scipy 1.17.1 (exact per requirements.txt)
**Scope:** nmax=1400 for top 4 candidates (L1-L4) only

## Smoke test
```
SMOKE TEST PASSED: F=0.19123997 qcb_half=0.17355034 D_N=0.65057224 trace_ent=0.99999691
```
✅ (6.4s)

## Dryf 1000 → 1400 dla top 4

| Point | p_600 | p_1000 | p_1400 | drift_600_1000 | drift_1000_1400 | Status |
|---|---|---|---|---|---|---|
| **L1** | 0.07813306 | **0.07812502** | 0.07812500 | 8.04e-06 | **1.32e-08** | ✅ |
| **L2** | 0.07816447 | **0.07815715** | 0.07815714 | 7.32e-06 | **1.13e-08** | ✅ |
| **L3** | 0.07835972 | **0.07835326** | 0.07835325 | 6.47e-06 | **9.30e-09** | ✅ |
| **L4** | 0.07838799 | **0.07837741** | 0.07837739 | 1.06e-05 | **2.04e-08** | ✅ |

## Wnioski

1. **Dryf 1000→1400 jest marginalny:** rzędu 10⁻⁸, czyli ~1000× mniejszy niż dryf 600→1000.
2. **Wszystkie 4 punkty są zbieżne przy nmax=1000.** Dodanie nmax=1400 nie zmienia wyniku w istotny sposób.
3. **Ślady przy nmax=1400:** trace_sep = 1.0 dla wszystkich 4 punktów (vs ~0.9999999991 przy nmax=1000).
4. **Gentle bound przy nmax=1400:** rzędu 10⁻⁴ (vs 10⁻² przy nmax=1000, vs 10⁻¹ przy nmax=600).
5. **Kolejność rankingu nie zmienia się:** L1 > L2 > L3 > L4 we wszystkich cutoffach.

## Błędy wykonania
**Brak.** Wszystkie 4 zadania nmax=1400 zakończone sukcesem, 0 naruszeń asercji.

## Nie wykonano (zgodnie z instrukcją)
- nmax > 1400 (O2b2)
- Lokalna optymalizacja
- Pozostałe punkty (L5, M1, M2, C24) przy nmax=1400

---
*Zatrzymano. Kod runnera i fizyka niezmienione.*
