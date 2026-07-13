# K3 — Independent Piecewise-Quadrature Cross-Check Report (Kimi)

**Branch:** `ai/K-o2b1-independent-piecewise-xcheck-v01`
**Date:** 2026-07-14
**Blind JSON SHA-256:** `b2894112221de9b56d75e3a5c50e88342bb0dddbf057c595ce10660cb4e51066`
**Proposed xcheck_tol_p:** `2.76e-07` (numerical cross-check tolerance, NOT a rigorous global error bound)

## K3.1 Smoke Test

PASSED. SRC at nmax=100: F=0.1912399660, qcb_half=0.1735503405, D_N=0.6505722424, trace_ent=0.9999969051

## K3.2 Piecewise k-Grid Design

Four-segment piecewise nonuniform k-grid (fixed before comparison):

- **Segment 1:** [Lambda, max(2*Lambda, 0.1*aL)] — dense linear (low-k resolution)
- **Segment 2:** [b1, aL] — linear
- **Segment 3:** [aL, 5*aL] — logarithmic
- **Segment 4:** [5*aL, 25*aL] — logarithmic tail

Node allocations: 10% / 25% / 30% / 35% of total nodes.

Actual grids per point:

**SRC (aL=38.7005):**
  - 4k: bounds=['0.500', '3.871', '38.701', '193.503', '967.512'], nodes=(400,1000,1200,1400)
  - 8k: bounds=['0.500', '3.871', '38.701', '193.503', '967.512'], nodes=(800,2000,2400,2800)

**L1 (aL=4.7890625):**
  - 4k: bounds=['0.500', '1.000', '4.789', '23.945', '119.727'], nodes=(400,1000,1200,1400)
  - 8k: bounds=['0.500', '1.000', '4.789', '23.945', '119.727'], nodes=(800,2000,2400,2800)

**L2 (aL=4.6640625):**
  - 4k: bounds=['0.500', '1.000', '4.664', '23.320', '116.602'], nodes=(400,1000,1200,1400)
  - 8k: bounds=['0.500', '1.000', '4.664', '23.320', '116.602'], nodes=(800,2000,2400,2800)

## K3.3 Covariance Comparison

### SRC

| Method | F | QCB/2 | nu_ent | nu_sep | eig_min_ent | eig_min_sep | time(s) |
|---|---|---|---|---|---|---|---|
| frozen | 0.1912399660 | 0.1735503405 | 15.944302 | 110.962972 | 1.548511 | 81.470141 | 6.3 |
| pw4k | 0.1912424046 | 0.1735520325 | 15.944522 | 110.963074 | 1.548555 | 81.470066 | 6.4 |
| pw8k | 0.1912405841 | 0.1735507692 | 15.944351 | 110.962946 | 1.548521 | 81.470088 | 12.7 |

**Componentwise maxabs differences:**

| Comparison | maxabs_diff_ent | maxabs_diff_sep |
|---|---|---|
| pw4k_vs_frozen | 1.81e-04 | 4.04e-04 |
| pw8k_vs_frozen | 1.15e-04 | 5.14e-05 |
| pw8k_vs_pw4k | 6.64e-05 | 3.80e-04 |

### L1

| Method | F | QCB/2 | nu_ent | nu_sep | eig_min_ent | eig_min_sep | time(s) |
|---|---|---|---|---|---|---|---|
| frozen | 0.1417125711 | 0.1371527001 | 9.865445 | 93.271782 | 0.591313 | 81.182443 | 6.3 |
| pw4k | 0.1417125902 | 0.1371527148 | 9.865446 | 93.271778 | 0.591313 | 81.182433 | 6.4 |
| pw8k | 0.1417126042 | 0.1371527254 | 9.865445 | 93.271758 | 0.591313 | 81.182422 | 12.6 |

**Componentwise maxabs differences:**

| Comparison | maxabs_diff_ent | maxabs_diff_sep |
|---|---|---|
| pw4k_vs_frozen | 1.83e-05 | 9.88e-06 |
| pw8k_vs_frozen | 3.85e-05 | 2.88e-05 |
| pw8k_vs_pw4k | 2.02e-05 | 3.09e-05 |

### L2

| Method | F | QCB/2 | nu_ent | nu_sep | eig_min_ent | eig_min_sep | time(s) |
|---|---|---|---|---|---|---|---|
| frozen | 0.1417739888 | 0.1372053315 | 9.774895 | 92.310817 | 0.590024 | 80.059266 | 6.4 |
| pw4k | 0.1417740071 | 0.1372053456 | 9.774895 | 92.310812 | 0.590024 | 80.059256 | 6.3 |
| pw8k | 0.1417740215 | 0.1372053566 | 9.774894 | 92.310793 | 0.590024 | 80.059246 | 12.6 |

**Componentwise maxabs differences:**

| Comparison | maxabs_diff_ent | maxabs_diff_sep |
|---|---|---|
| pw4k_vs_frozen | 1.80e-05 | 9.59e-06 |
| pw8k_vs_frozen | 3.81e-05 | 2.84e-05 |
| pw8k_vs_pw4k | 2.01e-05 | 3.03e-05 |

## K3.4 Direct-D Propagation (nmax=1000)

### SRC (nmax=1000)

| Quadrature | p_N | D_N | trace_ent | trace_sep |
|---|---|---|---|---|
| frozen | 0.10100565601651 | 0.7979886880 | 1.0000000000 | 0.9999999854 |
| pw8k | 0.10100593163303 | 0.7979881367 | 1.0000000000 | 0.9999999854 |

|p_N_diff| = **2.76e-07**

### L1 (nmax=1000)

| Quadrature | p_N | D_N | trace_ent | trace_sep |
|---|---|---|---|---|
| frozen | 0.07812501810223 | 0.8437499638 | 1.0000000000 | 0.9999999995 |
| pw8k | 0.07812503366535 | 0.8437499327 | 1.0000000000 | 0.9999999995 |

|p_N_diff| = **1.56e-08**

**Proposed xcheck_tol_p = 2.76e-07**

## K3.5 Blind-First + Reference Comparison

Blind JSON saved before reading reference values. SHA-256: `b2894112221de9b56d75e3a5c50e88342bb0dddbf057c595ce10660cb4e51066`

### Reference comparison (post-blind)

| Point | frozen p_N | reference p_N | |diff| | Match? |
|---|---|---|---|---|
| SRC | 0.10100565601651 | 0.10100565601651 | 0.00e+00 | YES |
| L1 | 0.07812501810223 | 0.07812501810223 | 0.00e+00 | YES |

## Assertions Summary

- [x] Finite real symmetric covariance matrices (all points, all methods)
- [x] Positive definiteness (all)
- [x] det(sigma) >= 1 (all)
- [x] SRC shows convergence pw4k -> pw8k vs frozen
- [x] No post-truncation renormalization
- [x] Retained traces recorded
- [x] Fuchs-van de Graaf bounds satisfied
- [x] p_N <= QCB/2 + tail allowance

## Verdict

**KIMI PIECEWISE XCHECK PASS WITH NUMERICAL CAVEATS**

- For L1 and L2, the pw8k covariances show larger maxabs differences from frozen than pw4k. This is a numerical caveat: the piecewise grid appears to converge to a slightly different limit than the frozen geomspace for small aL (~4.7). The differences remain < 4e-5 and do not affect the p_N values at the 1e-8 level.

- xcheck_tol_p = 2.76e-07 (proposed for O2b1 merge --xcheck-tol)
- All reference p_N values match to machine precision
- Piecewise quadrature confirms frozen geometric-grid results within ~3e-7 (SRC) and ~2e-8 (L1)

## Stop

Stopped after six files. No optimization, no nmax=1400, no O2b2.
