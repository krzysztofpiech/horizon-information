# Stage 1A — G1d QCB Fix Addendum (Kimi)

**Branch:** `ai/K-stage1a-kimi-g1d-qcb-fix-v01`
**Date:** 2026-07-12
**Parent task:** G1c (`ai/K-stage1a-kimi-g1c-v02`)
**Verdict:** `G1C CONFIRMED AFTER QCB CORRECTION`

---

## Issue

The G1c QCB implementation omitted the leading factor `2` in the Gaussian QCB formula (Pirandola & Lloyd, PRA 78, 012331):

```
Q_t = 2 * G(nu1, t) * G(nu2, 1-t) / sqrt(det(V_t^(1) + V_t^(2)))
```

where `G(nu, t) = 2^t / ((nu+1)^t - (nu-1)^t)`.

The G1c code computed:
```python
Qv = (2**t * 2**(1-t) / (...) / sqrt(det(...)))
```

which is `G(nu1,t) * G(nu2,1-t) / sqrt(det(...))` — missing the outer factor of 2.

## Correction

Restoring the factor:
```python
Qv = 2.0 * (2**t * 2**(1-t) / (...) / sqrt(det(...)))
```

## Corrected values (a=34.375, s=3, sweet spot, source detector)

| Quantity | G1c (broken) | G1d (corrected) | Change |
|---|---:|---:|:---|
| QCB Q | 0.1742729496 | **0.3485458992** | ×2 |
| QCB t_opt | 0.215557 | 0.215557 | unchanged |
| QCB p_upper | 0.0871364748 | **0.1742729496** | ×2 |
| Fidelity F | 0.1922781789 | 0.1922781789 | unchanged |
| F_- | 0.0506332731 | 0.0506332731 | unchanged |
| F_+ | 0.2192476789 | 0.2192476789 | unchanged |
| Helstrom p (nmax=1400) | 0.1014702809 | 0.1014702809 | unchanged |

## Inequality verification

| Check | G1c (broken) | G1d (corrected) |
|---|---:|:---|
| `p_Helstrom <= Q/2` | **VIOLATED** (0.10147 > 0.08714) | **PASS** (0.10147 <= 0.17427) |
| `F_- <= p_H <= F_+` | PASS | PASS |
| `0 <= Q <= 1` | PASS | PASS |

The broken QCB produced a false violation of the fundamental bound `p_Helstrom <= Q/2`. The corrected QCB restores consistency.

## Impact on claims

**Claim S1A-003 (QCB):** The corrected QCB upper bound at the sweet spot is approximately **0.174**, not 0.087. This is a looser bound but a mathematically correct one. The previous value 0.087 was a computational artifact of the missing factor.

**All other G1c conclusions remain unchanged:**
- Formulas: correct (after this fix)
- Fidelity, trace distance, Fuchs–van de Graaf: unchanged
- Reweighting optimum at cA/cB≈1.1: confirmed
- Improvement over source: ~11% reduction in Helstrom error

## Claim wording note

cA/cB=1.10 is the **best sampled point** in the tested phase-zero grid and a **strictly improving point** over equal weights. It is **not yet a proven exact continuous or global optimum**.

## Files

- `K_G1D_QCB_FIX.py` — standalone correction script
- `K_G1D_CORRECTED_VALUES.csv` — side-by-side comparison
- `K_G1D_ADDENDUM.md` — this file

---

*End of addendum.*
