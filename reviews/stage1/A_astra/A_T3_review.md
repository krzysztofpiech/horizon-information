# T3 | Coordinator check at the 14 reported settings

Reviewer A, OpenAI Codex (exact model unconfirmed), 17 December 2026. Nonblind Stage 1 addendum. Full frozen [arXiv:2512.24424v2](https://arxiv.org/pdf/2512.24424v2) available. GitHub, Python 3.12.16 on arm64, NumPy 2.3.5, SciPy 1.18.1. I coordinated X, reused X functions and authored the D1 concern. I saw G's coordinates and report. This comparison does not count as K's blind verification. All alternate-phase results await separate replication.

## Provenance and checks

**Verified.** The [Gemini/AI Studio upload](https://github.com/krzysztofpiech/horizon-information/commit/bf6fc922970971b2e85dfc2a92ad6e41034bbe09) contains a root ZIP with 45,893 bytes, SHA-256 `f8c71d8a87c7abd67676cbb8f7db3736f47480c6c0e58eaf10aad326bf21942f`. All nine ZIP members passed CRC tests, all eight internal manifest entries matched, and all nine raw byte sequences matched the Git blobs. A [research-only import](https://github.com/krzysztofpiech/horizon-information/commit/131c4a74548bd33ea058050050736ccf3014fae0) adds these files unchanged on base `0f623d5b77066f1980ce352c3266c02c36817231`, with no merge into the research branch. The separate browser download with a cookie-check page was excluded.

**Computed by A.** The supplied 7 result rows, 8 screening rows, 56 cutoff rows and 14 quadrature checks passed the implemented consistency checks. Random seed 17122026, three rows per table, with separate arithmetic in [the sample script](A_T3_samples.py). The three sampled projected probabilities agree within 4e−14 at the corresponding cutoff. I also computed the 14 headline errors from the full reported coordinates with [a different quadrature and real simultaneous covariance frame](A_T3_review.py). The maximum difference from G for (13) is about 4.62e−7 (N=4, source), below the 1e−6 comparison tolerance. Agreement to tolerance does not provide a total error certificate. I did not repeat the search or independently verify the basin choice.

## Relative error reduction at fixed coordinates

Positive values mean the selected candidate has lower p_H than the row's reference. For each row G found its own source setting and candidate under (13). The second column below uses the same coordinates and phases, with (5)–(6) and (A1) taken literally. For the third column alone the candidate sector is shifted by π from the second column, leaving the equal-weight source fixed. These are three distinct comparisons. The latter two do not reselect the source or the candidate.

| Varied input | (13), % | (5), unchanged phases, % | (5), candidate alone shifted by π, % |
|---|---:|---:|---:|
| N=6, Λ=0.5, s=3 | 22.65 | −2.28 | 43.66 |
| N=4 | 22.90 | 4.26 | 51.18 |
| N=8 | 24.36 | 16.34 | 40.74 |
| Λ=0.25 | 31.61 | 5.46 | 49.67 |
| Λ=1 | 16.83 | 16.09 | 39.67 |
| s=2 | 10.00 | 9.88 | 28.91 |
| s=4 | 37.70 | −61.85 | 56.56 |

**Derived.** The detector family with free periodic phase is closed under the shift. S is unchanged, and the correlation contribution reverses sign. Thus the last column uses the first column's candidate error with the second column's reference error. It is an algebraic reuse, without a new search. Shifting both detectors instead reproduces the first column. At fixed phase the order changes in two rows. Neither a detector-independent gain nor loss of the ability to discriminate follows. The reference and candidate also have different accelerations and packet geometries. At s=4 the reference aL≈71.90 lies in the source search range, outside the two-sector search range [2,60]. Its candidate aL≈4.80 is interior.

## Corrections and limits

1. **Precision.** In [G's implementation](https://github.com/krzysztofpiech/horizon-information/blob/131c4a74548bd33ea058050050736ccf3014fae0/reviews/robustness/G_gemini/t3/G_T3_ROBUSTNESS.py#L460-L462), floating-point subtraction clipped to zero gives 23 zero entries among 112 single-state tail estimates. For example, the baseline source at 3001 retained levels has a zero reported half-width in this column. Rebuilding the original frame and using a 55-digit coefficient recurrence gives about 2.18e−9. Preserve the separate Markov column. A zero from subtraction is no certificate. At s=4 the conservative Markov half-widths are about 6.58e−4 and 4.11e−4. Observed cutoff convergence and rigorous absolute accuracy are separate.
2. **Quadrature.** [Production cache](https://github.com/krzysztofpiech/horizon-information/blob/131c4a74548bd33ea058050050736ccf3014fae0/reviews/robustness/G_gemini/t3/G_T3_ROBUSTNESS.py#L837-L845) rounds candidate aL to six decimals. Refinement uses the unrounded number. Reproducing this difference reduces the residual in the Λ=0.25 candidate's reported S shift from about 9.84e−7 to 5e−13. Compare both grids at identical coordinates in a revision. The two-grid Fuchs–van de Graaf bounds are conditional and do not bound the continuum remainder. For N=4 they reach 2.68e−6.
3. **Selection.** Only s=2 has two distinct direct ranking rows in the screen CSV. For six configurations the table records one finalist after deduplication. The claim that the QCB finalist consistently beat the F finalist by direct error is unsubstantiated across those six. Keep the two individual scores before deduplication or narrow the statement.
4. **Provenance.** G's header cites a different status date and source paths than those on the reference branch. The frozen PDF is under `01_source_paper/archive/` and the notebook under `01_source_paper/zenodo/`. Ask G to specify its actual input commits and hashes separately. This does not change the arithmetic above.

## Reproduction and uncertainty

Add the directory containing [X_O2B3_REPLICATE.py](https://github.com/krzysztofpiech/horizon-information/blob/930a4c87832cb56bf43fad959c2610620999832a/reviews/optimization/X_codex/o2b3/X_O2B3_REPLICATE.py) to PYTHONPATH. Run `python3 A_T3_review.py G_T3.zip` and `python3 A_T3_samples.py G_T3.zip`. Input ZIP is the root artifact at bf6fc92. The scripts do not execute fetched G code. I used one OpenBLAS thread and at most two Accelerate threads.

The main calculation uses piecewise Gauss–Legendre integration in log momentum and boost frequency, a leading endpoint correction above 192, and a 96-cut comparison for F. The two detector quadrature blocks are formed before building E and S. A common symplectic transformation whitens S, diagonalizes E and balances the pair before parity-block projection. Cutoffs here count **retained levels**, while G's nmax is inclusive. A finite projection after this frame change need not equal G's finite projection. The full trace distance is invariant. The original-frame spot test uses G's inclusive index. In the log, allowance uses the half-sum of square roots of tail estimates from the photon generating series, conditional on the matrices, without interval arithmetic. The numerical allowances do not account for quadrature, floating-point, parameter search or a different physical specification.

**Disposition.** Retain G's result for the specified (13) benchmark pending K's blind search and fixed-point comparisons. Request a separate blind phase derivation before physical interpretation. No sign-off by A.

## Logs

```text
sample rows (1-based data) [7, 4, 5]
sample rows (1-based data) [4, 3, 1]
sample rows (1-based data) [3, 38, 17]
sample rows (1-based data) [8, 9, 7]
package checks passed; clipped zero tails 23
BASE_N6_L050_s3 src U 0.477698835 F 0.191239979 dF_G +9.99e-09 dF_grid +7.34e-14 Qhalf 0.1735503341
BASE_N6_L050_s3 src 13 levels 1600 2600 p 0.101005469820 shift -9.22e-11 allowance 1.98e-08
BASE_N6_L050_s3 src 5 levels 1600 2600 p 0.138656108445 shift -9.85e-11 allowance 2.09e-08
  p(13) minus G +4.334e-09
BASE_N6_L050_s3 best U 0.0522342639 F 0.141713232 dF_G +3.05e-08 dF_grid +5.37e-14 Qhalf 0.1371525234
BASE_N6_L050_s3 best 13 levels 1600 2600 p 0.078124876982 shift -1.73e-12 allowance 8.02e-10
BASE_N6_L050_s3 best 5 levels 1600 2600 p 0.141814330230 shift -1.94e-12 allowance 8.81e-10
  p(13) minus G +1.434e-08
BASE_N6_L050_s3 reduction in percent (13), (5), (5) with single-sector pi shift on candidate 22.6528255 -2.2777372 43.6556544
VAR_N4_L050_s3 src U 0.648599179 F 0.1904601567 dF_G -1.04e-06 dF_grid +3.87e-10 Qhalf 0.1729520736
VAR_N4_L050_s3 src 13 levels 1600 2600 p 0.100617924864 shift -1.53e-10 allowance 2.97e-08
VAR_N4_L050_s3 src 5 levels 1600 2600 p 0.158906112982 shift -1.71e-10 allowance 3.25e-08
  p(13) minus G -4.619e-07
VAR_N4_L050_s3 best U 0.213572806 F 0.1404514147 dF_G -9.46e-07 dF_grid +7.39e-11 Qhalf 0.1362417295
VAR_N4_L050_s3 best 13 levels 1600 2600 p 0.077573453897 shift -3.76e-11 allowance 9.6e-09
VAR_N4_L050_s3 best 5 levels 1600 2600 p 0.152143504370 shift -4.28e-11 allowance 1.07e-08
  p(13) minus G -4.442e-07
VAR_N4_L050_s3 reduction in percent (13), (5), (5) with single-sector pi shift on candidate 22.902948 4.2557259 51.1828384
VAR_N8_L050_s3 src U 0.389533546 F 0.1893607966 dF_G +1.35e-08 dF_grid +5.55e-17 Qhalf 0.1722634999
VAR_N8_L050_s3 src 13 levels 1600 2600 p 0.100179913101 shift -6.66e-11 allowance 1.52e-08
VAR_N8_L050_s3 src 5 levels 1600 2600 p 0.127868282271 shift -6.97e-11 allowance 1.58e-08
  p(13) minus G +5.901e-09
VAR_N8_L050_s3 best U 0.0478834295 F 0.1366668058 dF_G +3.22e-08 dF_grid +1.22e-15 Qhalf 0.1333213208
VAR_N8_L050_s3 best 13 levels 1600 2600 p 0.075781001899 shift -3.63e-12 allowance 1.46e-09
VAR_N8_L050_s3 best 5 levels 1600 2600 p 0.106980060904 shift -3.78e-12 allowance 1.51e-09
  p(13) minus G +1.528e-08
VAR_N8_L050_s3 reduction in percent (13), (5), (5) with single-sector pi shift on candidate 24.3550932 16.3357331 40.735106
VAR_N6_L025_s3 src U 0.752541689 F 0.2261805466 dF_G -1.68e-09 dF_grid +8.44e-15 Qhalf 0.1969875951
VAR_N6_L025_s3 src 13 levels 1600 2600 p 0.116314100177 shift -1.33e-10 allowance 2.65e-08
VAR_N6_L025_s3 src 5 levels 1600 2600 p 0.158041062045 shift -1.45e-10 allowance 2.85e-08
  p(13) minus G -8.195e-10
VAR_N6_L025_s3 best U 0.107377875 F 0.1447245833 dF_G +3.06e-08 dF_grid +9.83e-15 Qhalf 0.1394574613
VAR_N6_L025_s3 best 13 levels 1600 2600 p 0.079542763642 shift -1.97e-12 allowance 8.9e-10
VAR_N6_L025_s3 best 5 levels 1600 2600 p 0.149414175860 shift -2.25e-12 allowance 9.93e-10
  p(13) minus G +1.427e-08
VAR_N6_L025_s3 reduction in percent (13), (5), (5) with single-sector pi shift on candidate 31.6138254 5.4586359 49.6695589
VAR_N6_L100_s3 src U 0.305493169 F 0.165353454 dF_G +1.63e-08 dF_grid +1.9e-12 Qhalf 0.1550963437
VAR_N6_L100_s3 src 13 levels 1600 2600 p 0.089282638974 shift -6.47e-11 allowance 1.49e-08
VAR_N6_L100_s3 src 5 levels 1600 2600 p 0.123094058930 shift -6.8e-11 allowance 1.55e-08
  p(13) minus G +7.352e-09
VAR_N6_L100_s3 best U 0.107310197 F 0.1333967838 dF_G +2.74e-08 dF_grid +5.5e-13 Qhalf 0.1308207394
VAR_N6_L100_s3 best 13 levels 1600 2600 p 0.074259433450 shift -2.45e-11 allowance 6.81e-09
VAR_N6_L100_s3 best 5 levels 1600 2600 p 0.103288394447 shift -2.54e-11 allowance 7e-09
  p(13) minus G +1.303e-08
VAR_N6_L100_s3 reduction in percent (13), (5), (5) with single-sector pi shift on candidate 16.8265698 16.0898622 39.6726096
VAR_N6_L050_s2 src U 0.274921578 F 0.4192863321 dF_G +4.64e-08 dF_grid +1.01e-13 Qhalf 0.3014177348
VAR_N6_L050_s2 src 13 levels 400 800 p 0.191646155860 shift +0 allowance 2.23e-17
VAR_N6_L050_s2 src 5 levels 400 800 p 0.242607429435 shift -5.55e-17 allowance 3.57e-17
  p(13) minus G +1.632e-08
VAR_N6_L050_s2 best U 0.0514441664 F 0.3734020808 dF_G +7.21e-08 dF_grid +1.22e-13 Qhalf 0.2772392999
VAR_N6_L050_s2 best 13 levels 400 800 p 0.172473782376 shift +1.67e-16 allowance 2.9e-20
VAR_N6_L050_s2 best 5 levels 400 800 p 0.218644072715 shift +0 allowance 4.33e-20
  p(13) minus G +2.726e-08
VAR_N6_L050_s2 reduction in percent (13), (5), (5) with single-sector pi shift on candidate 10.004048 9.8774208 28.908285
VAR_N6_L050_s4 src U 0.882654984 F 0.08959330118 dF_G -1.98e-09 dF_grid +5.05e-14 Qhalf 0.09493309209
VAR_N6_L050_s4 src 13 levels 7200 10000 p 0.052843116019 shift -4.06e-07 allowance 7.53e-05
VAR_N6_L050_s4 src 5 levels 7200 10000 p 0.075793205466 shift -4.1e-07 allowance 7.58e-05
  p(13) minus G -1.265e-09
VAR_N6_L050_s4 best U 0.0523781667 F 0.05234303962 dF_G +1.14e-08 dF_grid +1.25e-14 Qhalf 0.06033476272
VAR_N6_L050_s4 best 13 levels 7200 10000 p 0.032921220112 shift -2.85e-08 allowance 1.21e-05
VAR_N6_L050_s4 best 5 levels 7200 10000 p 0.122672215092 shift -3.04e-08 allowance 1.26e-05
  p(13) minus G +4.117e-09
VAR_N6_L050_s4 reduction in percent (13), (5), (5) with single-sector pi shift on candidate 37.7000779 -61.8512033 56.5644177

sample rows (1-based data) [7, 4, 5]
sample rows (1-based data) [4, 3, 1]
sample rows (1-based data) [3, 38, 17]
sample rows (1-based data) [8, 9, 7]
package checks passed; clipped zero tails 23
R 7 F difference -5.204836561745196e-12
R 4 F difference 7.52755913158154e-11
R 5 F difference 1.3009593402557584e-12
H 4 F difference 7.52755913158154e-11
H 3 F difference -2.5191126962198496e-11
H 1 F difference -3.1185554139057103e-11
T 3 p difference 1.3156142841808105e-14
T 38 p difference -3.952393967665557e-14
T 17 p difference -3.9968028886505635e-15
Q 8 residuals in max matrix shifts -4.3927764181717066e-07 -9.844328587860218e-07
Q 9 residuals in max matrix shifts -3.154809746774845e-12 -2.7853275241795927e-12
Q 7 residuals in max matrix shifts -5.968558980384842e-13 -6.821210263296962e-13
original frame BASE_N6_L050_s3 SOURCE 3001 levels tails 1.2259601091037615e-17 7.421229978801579e-19 allowance 2.1814184630887506e-09
original frame BASE_N6_L050_s3 BEST_CANDIDATE 3001 levels tails 1.3673489420401918e-17 7.238948755682632e-26 allowance 1.8490186102110292e-09
original frame VAR_N6_L050_s2 SOURCE 801 levels tails 1.2690162279602118e-30 1.9868501172001133e-36 allowance 5.63957880423468e-16
Q 8 residual using production rounding -7.105427357601002e-13 -4.973799150320701e-13 F residual 5.828670879282072e-16 rounding |dV| 3.3485956367207415e-06
Q 2 residual using production rounding 4.831690603168681e-12 3.382183422218077e-12 F residual -3.747002708109903e-15 rounding |dV| 1.068861934072629e-06
Q 4 residual using production rounding 1.7053025658242404e-12 8.810729923425242e-13 F residual -1.7208456881689926e-15 rounding |dV| 2.143709991742071e-07
Q 6 residual using production rounding -2.0463630789890885e-12 -1.3073986337985843e-12 F residual 1.8318679906315083e-15 rounding |dV| 2.0273489940159095e-06
Q 10 residual using production rounding -3.353761712787673e-12 -2.4584778657299466e-12 F residual 8.326672684688674e-17 rounding |dV| 2.728258010620266e-07
Q 12 residual using production rounding 6.359357485052897e-13 4.405364961712621e-13 F residual -5.662137425588298e-15 rounding |dV| 1.8899773923664043e-07
Q 14 residual using production rounding 3.5697667044587433e-11 2.489741746103391e-11 F residual 9.096889908022376e-15 rounding |dV| 3.194720818555652e-06
```
