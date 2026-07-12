# Stage 1A — G1c Nonuniform-Grid Recheck Report (Kimi)

**Branch:** `ai/K-stage1a-kimi-g1c-v02`
**Date:** 2026-07-12
**Previous audit:** `ai/K-stage1a-kimi-independent-audit-v01` (v01 preserved as history)
**Context:** Gemini G1b demonstrated that uniform fixed-size k-grid is not numerically converged.

---

## Verdict

**QUALITATIVELY CONFIRMED, NUMBERS CORRECTED**

The qualitative conclusions from the v01 audit survive: all formulas are correct, the physicality checks pass, and a strictly improving reweighting point exists near cA/cB ≈ 1.1. However, the quantitative values change materially due to converged quadrature.

---

## What changed from v01

| Quantity | v01 (uniform nk=4000) | G1c (log nk=8000) | Change |
|---|---:|---:|:---|
| F at a=34.375, s=3 | 0.199009 | **0.192278** | −3.4% |
| QCB p_upper | 0.178903 | **0.087136** | −51% |
| Helstrom p (nmax=1400) | 0.104459 | **0.101470** | −2.9% |
| D (nmax=1400) | 0.791082 | **0.797059** | +0.8% |
| Best reweighting p | ~0.094 (Claude) | **0.090529** | −3.6% |
| Improvement over source | ~0.010 (10%) | **0.010944 (10.8%)** | similar |

The largest change is in the QCB upper bound (halved), reflecting the corrected covariance eigenvalues from converged sector data.

---

## Task K1: Source covariance recheck

### Convergence with nk=4000→8000

At all five acceleration points, the nk=4000→8000 drift is:
- **Logarithmic grid:** max relative change in nU ≈ 1×10⁻⁶, max absolute fidelity change ≈ 6×10⁻⁸
- **Piecewise grid:** max relative change in nU ≈ 1.5×10⁻⁴, max absolute fidelity change ≈ 2.3×10⁻⁵

The logarithmic grid converges faster and is preferred.

### Agreement with Gemini G1b

| a | F(s=3) Gemini log | Kimi log | Diff |
|---:|---:|---:|---:|
| 20 | 0.231167 | 0.231167 | <1e-6 |
| 35 | 0.191981 | 0.191981 | <1e-6 |
| 50 | 0.195405 | 0.195405 | <1e-6 |
| 100 | 0.236360 | 0.236360 | <1e-6 |

Independent implementations agree to 6 significant figures.

### Physicality

All 20 configurations satisfy det(σ_ent) ≥ 1 and det(σ_sep) ≥ 1.

---

## Task K2: Corrected discrimination at sweet spot

Using converged data (a=34.375, log nk=8000, nl=4000):

| Quantity | Value |
|---|---|
| Fidelity F | 0.1922781789 |
| F_- | 0.0506332731 |
| F_+ | 0.2192476789 |
| QCB Q | 0.1742729496 |
| QCB t_opt | 0.215557 |
| QCB p_upper | 0.0871364748 |
| Trace distance (nmax=600) | 0.7969734403 |
| Trace distance (nmax=1000) | 0.7970590829 |
| Trace distance (nmax=1400) | 0.7970594381 |
| Helstrom p (nmax=1400) | 0.1014702809 |
| Trace deficit (nmax=1400) | 9.67×10⁻¹² |
| det(σ_ent) | 254.9012 |
| det(σ_sep) | 12206.4847 |

**Fuchs–van de Graaf bounds:** 0.561505 ≤ D ≤ 0.898733 — satisfied.

**Convergence:** Trace deficit drops from 1.88×10⁻⁵ (nmax=600) to 9.67×10⁻¹² (nmax=1400). The nmax=1400 result is a numerically converged truncated-Fock estimate.

---

## Task K3: Corrected reweighting check

### Direct exact-D at cA/cB candidates (phase=0, nmax=800)

| cA/cB | F | p_bound | D_nmax800 | p_exact |
|---:|---:|---:|---:|---:|
| 0.90 | 0.284267 | 0.076995 | — | — |
| 1.00 | 0.192278 | 0.050633 | 0.797054 | 0.101473 |
| 1.05 | 0.169228 | 0.044267 | 0.817878 | 0.091061 |
| **1.10** | **0.168058** | **0.043946** | **0.818942** | **0.090529** |
| 1.15 | 0.186458 | 0.049017 | 0.802236 | 0.098882 |
| 1.20 | 0.217124 | 0.057598 | 0.775125 | 0.112437 |
| 1.30 | 0.292108 | 0.079318 | — | — |

### Answers to the three questions

1. **Strictly improving point over equal weights?** YES. cA/cB=1.10 gives p=0.090529 vs source p=0.101473, improvement 0.010944 (10.8%).
2. **Optimum remains near 1.1?** YES. Both fidelity and exact-D optima are at cA/cB=1.10.
3. **Size of improvement changes materially?** NO. The improvement magnitude is similar to v01 (~10%), but the absolute p values are lower due to converged quadrature.

---

## Discrepancies between grids

### Logarithmic vs piecewise at nk=8000

| a | ΔnU/nU (relative) | ΔF (absolute) |
|---:|---:|---:|
| 20 | 2×10⁻⁷ | 3×10⁻⁷ |
| 34.375 | 8×10⁻⁶ | 7×10⁻⁷ |
| 35 | 6×10⁻⁶ | 7×10⁻⁷ |
| 50 | 6×10⁻⁶ | 6×10⁻⁷ |
| 100 | 2×10⁻⁵ | 2×10⁻⁶ |

The two independent nonuniform grids agree to 5–6 significant figures. The logarithmic grid is slightly more self-consistent (smaller nk=4000→8000 drift).

---

## Required corrections before claim promotion

1. **Use nonuniform k-grid.** Do not use uniform linspace for k. Prefer logarithmic with nk≥4000.
2. **Use Zenodo piecewise UV cutoffs.** Replace kmax=60*a with the authors' table (400, 800, 1500, etc.).
3. **Report corrected numerical values.** The fidelity, QCB, and trace-distance values from v01 are materially different from converged values.
4. **Terminology.** Call the nmax=1400 result a "numerically converged truncated-Fock estimate", not an exact infinite-dimensional value.

---

## Claim status after G1c

| Claim | v01 status | G1c status |
|---|---|---|
| S1A-001: Fidelity curves reproduced | Verified | **Corrected values** (same shape, different numbers) |
| S1A-002: Helstrom ~0.104 | Verified | **Corrected to ~0.101** |
| S1A-003: QCB ~0.179 | Verified | **Corrected to ~0.087** |
| S1A-004: Reweighting improves | Verified | **Confirmed** (10.8% improvement) |
| S1A-005: cA/cB=1.1 is optimum | Verified (1D) | **Confirmed** |
| S1A-006: Source detector not optimal | Verified | **Confirmed** |

---

*End of report.*
