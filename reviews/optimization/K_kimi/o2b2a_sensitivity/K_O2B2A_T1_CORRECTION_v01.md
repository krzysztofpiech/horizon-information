# K / T1 — correction of O2b2a diagnostic columns

- **Reviewer ID:** K
- **Model/provider:** Kimi / Moonshot AI; exact deployed model version not exposed
- **Date:** 2026-12-17
- **Task identifier:** T1 — fix O2b2a diagnostic columns
- **Source files and versions reviewed:** `K_O2B2A_RESULTS.csv` (v01, blob `e8072b2964e03fcd3d2108cf390fb8e2bea4724f`); `C_O2B2_INPUT_CHECKS.csv` (blob `e08c9c6091aab198921c3c263bf30f9842d47aeb`); `frozen_core_s1a.py` (SHA-256 `31c926fccb800abfea0bc466315913aa3d65531226e17c18e995539598ce26ea`), all at base commit `930a4c87832cb56bf43fad959c2610620999832a`
- **Full source paper available:** not needed for this numerical correction and not used
- **Tools used:** GitHub repository access; local Python 3.12.16, NumPy 2.4.4 and SciPy 1.18.1; frozen quadrature and covariance implementation identified above
- **Declared limitations:** this correction recomputes the declared nmax = 600 and quadrature settings; it does not interval-certify quadrature or alter the direct-D objective
- **Record type:** correction; v01 is preserved unchanged

## Correction

**Verified by recomputation.** `K_O2B2A_RESULTS_v02.csv` contains newly computed `F`, `qcb_half`, `nu_ent`, `nu_sep`, `lam_min_ent` and `lam_min_sep` for all 14 rows, including the 12 defective neighbour rows. The direct-D quantities, traces and tail bounds were also recomputed as consistency checks.

The largest absolute differences against `C_O2B2_INPUT_CHECKS.csv` were:

| quantity | maximum absolute difference |
|---|---:|
| F | 3.414×10⁻¹⁵ |
| qcb_half | 2.970×10⁻¹⁵ |
| nu_ent | 2.096×10⁻¹³ |
| p_600 | 1.443×10⁻¹⁵ |

All are below the required 1×10⁻⁹ tolerance. **Correction of the earlier statement:** the copied neighbour diagnostics in v01 are superseded by v02; the previously reported direct-D values and local-stationarity verdict are unchanged within 1.5×10⁻¹⁵.

## Reproduction

Run `K_O2B2A_RECOMPUTE_T1.py` from the repository checkout. The script verifies the frozen-core checksum, recomputes every row, checks F, QCB/2, ν_ent and p_600 against C's input checks, and writes only `K_O2B2A_RESULTS_v02.csv` in this reviewer directory.
