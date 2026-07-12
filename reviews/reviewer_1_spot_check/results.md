# Reviewer 1 — Spot-Check Results

**Code:** `spot_check.py` (this directory), commit-pinned; raw numbers in `results.json`; figure `fidelity_check.png`.
**Parameters:** paper's figure configuration \(N=6\), \(\Lambda=c/2L\), units \(c=L=1\); squeezing \(s\in\{1,2,3\}\).
**Validation:** thermal-pair trace distance and Chernoff quantity match analytic values to 6 digits; Fock construction reproduces target covariances to \(2\times10^{-7}\) relative at \(n_{\max}=1400\); truncation deficit \(10^{-11}\); trace-distance cutoff convergence \(4\times10^{-7}\) between \(n_{\max}=1000\) and \(1400\); all computed quantities satisfy the required inequality chain \(F_-\le p_{\rm QCB}\ \& \ p_{\rm exact}\le F_+\) and \(1-\sqrt F \le D \le \sqrt{1-F}\).

## 1. Replication of the paper's pipeline (Eqs. 13–17, Figs. 4–6)

Independent reconstruction reproduces the paper's figures within reading accuracy:

| Quantity | This check | Paper |
|---|---|---|
| min F, s=1 | 0.824 (aL≈18–25) | ≈0.81 (Fig. 4) |
| min F, s=2 | 0.428 (aL≈18–25) | ≈0.42 (Fig. 4) |
| min F, s=3 | 0.199 (aL≈34) | ≈0.2 (Fig. 4) |
| \(\langle\hat n\rangle_U\) at aL=0.5 | 4.7×10⁻⁸ | ≈10⁻⁸–10⁻⁷ (Fig. 5) |
| \(\langle\hat n\rangle_U\) at aL=100 | 2.25 | ≈2 (Fig. 5) |
| \(p_{e,\min}\) bound at sweet spot | \(F_+=0.223\) | ≲0.22 (Fig. 6) |

Both limits check out: \(F\to1\), \(\alpha\to0\) (~10⁻⁹), \(\langle\hat n\rangle_U\to0\) as \(aL\to0\); Unruh-noise-driven return of \(F\) toward 1 at large \(aL\). The principal-branch convention adopted for the left-moving sector of Eq. (30) is thereby validated a posteriori. **Assumption A-004 (reproducibility) passes this spot-check.**

## 2. Beyond the paper: exact discrimination at the s=3 sweet spot (aL≈34.4)

At the optimal configuration of the source detector (paper's Eq. 23, equal weights):

| Quantity | Value | Source |
|---|---|---|
| Fidelity F | 0.199 | Eq. (15) pipeline |
| fidelity window on \(p_{e,\min}\) | **[0.053, 0.223]** | Eqs. (16)–(17), the paper's state of knowledge |
| quantum Chernoff bound | \(p\le 0.179\) | Pirandola–Lloyd (2008), covariance data only |
| **exact Helstrom error** | **\(p_{e,\min}=0.104\)** | Fock diagonalization, \(D=0.7911\) |

Conclusions:

1. **Gap B has real content.** The exact minimum error is **less than half** the paper's headline fidelity bound (0.104 vs ≲0.223); the fidelity window spans a factor ≈4.2 and the exact value sits mid-window — neither bound is a usable proxy.
2. The **QCB is a strictly better zero-cost bound** than \(F_+\) (0.179 vs 0.223), confirming the recommendation to compute it before any Fock-space work.
3. The computation is cheap and controlled (\(\bar n\approx41\) at the sweet spot; \(n_{\max}=1400\) dense diagonalization, seconds on a laptop; certified-tail versions clearly feasible for WP2).

## 3. Beyond the paper: the equal-weight detector ansatz is not optimal

Reweighting the two orthogonal sectors of the paper's own detector, \(\psi_R(c_A,c_B)\propto c_A\hat\psi_A + c_B\hat\psi_B\) (source ansatz: \(c_A=c_B\)), and optimizing on a magnitude×phase grid (step 0.1 in magnitude):

| Quantity | source (equal weight) | best in-family (\(c_A\approx1.1\), phase 0) |
|---|---|---|
| F | 0.199 | 0.176 |
| QCB | 0.358 | 0.326 |
| exact D | 0.7911 | 0.8115 |
| **exact \(p_{e,\min}\)** | **0.1045** | **0.0943** |

Conclusions:

1. **Gap A is real but modest within this family:** a one-parameter reweighting reduces the exact error by ≈10%. The paper's equal-weight choice is close to, but not at, the in-family optimum (slight overweighting of the Alice-sector projection helps).
2. The fidelity-optimal and QCB-optimal weights coincide at this grid resolution and agree with the exact-D ranking — encouraging for using cheap proxies inside optimization loops, with exact evaluation at candidates.
3. The larger optimization question (spectral reshaping within sectors, Unruh-noise weighting, the C-004 span, multi-mode) remains open — this is precisely Paper 1 territory. The 10% in-family gain is a *lower bound* on what full optimization can deliver.

## 4. Implications for the Stage 0 decision gate

- Reproducibility (A-004): **passes** at spot-check level (Stage 2 must still do the certified version).
- Feasibility of WP2 (exact/controlled trace distance): **demonstrated**, including the practical superiority of QCB as an intermediate bound.
- Nontriviality of Gap A: **demonstrated** in the weakest possible family (one parameter) — full optimization has a guaranteed nonzero payoff to report.
- The quantitative headline available to Paper 1 already at this fidelity: *"the true minimum error at the source paper's optimal configuration is 0.104, not ≲0.22, and a one-parameter detector reweighting lowers it to 0.094."*

## Caveats

- Fixed-grid trapezoidal quadrature with convergence spot-checks; not certified. The Stage 2 replication must implement the WP1/WP2 error controls and compare against the paper's Zenodo dataset (10.5281/zenodo.20801173).
- Reviewer-grade code: single configuration (\(N=6\), \(\Lambda=c/2L\)), sweet-spot analysis only at \(s=3\).
- The sweet-spot location (aL≈34.4 here vs ≈20–50 by eye in Fig. 4) and the minimum-F values should be compared digitally against the Zenodo data at Stage 1/2 rather than against figure readings.
