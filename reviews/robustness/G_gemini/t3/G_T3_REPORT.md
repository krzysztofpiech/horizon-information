# Task T3 — Robustness in $(N, \Lambda, s)$

## Mandatory Reviewer Identity Header

- **Reviewer ID**: G
- **Model / Provider**: Google Gemini
- **Role**: Producer (Task T3; independent verification assigned to Reviewer K)
- **Date**: 2026-12-17
- **Task Identifier**: T3 (`reviews/TASK_BOARD.md`, Priority 3 — Robustness in $(N, \Lambda, s)$)
- **Repository & Branch Audited**: `krzysztofpiech/horizon-information`, branch `claude/github-repo-access-hw6bmg`
- **Source Files & Versions Consulted**:
  - `00_project/PROJECT_STATUS.md` (dated 2026-04-12)
  - `reviews/REVIEW_PROTOCOL.md`
  - `reviews/TASK_BOARD.md`
  - `reviews/CHANGELOG_FOR_REVIEWERS.md`
  - `reviews/optimization/C_claude/o2a2/C_O2A2_REPORT.md` (periodic phase-wrapping reference)
  - `reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py` (conventions audit)
  - `reviews/optimization/C_claude/o2b2/C_O2B2_REPORT.md` (exact-projection $P\rho P$ & baseline reference controls)
- **Full Source Paper Available**: Yes — Michalski & Dragan, Phys. Rev. A 114, 012420 (2026) / frozen copy `arXiv:2512.24424v2` (`01_source/paper_2512.24424v2.pdf`, `01_source/notebook_source.nb`)
- **Tools Used**: Independent Python 3.11.2 implementation (`G_T3_ROBUSTNESS.py`) using `numpy 1.24.2`, `scipy 1.10.1`, and `mpmath 1.2.1` (50-digit arithmetic for Fuchs–van de Graaf covariance-shift bounds). No GitHub write access; all artifacts are packaged locally into `G_T3.zip` preserving the repository path `reviews/robustness/G_gemini/t3/`.
- **Document Type**: New report
- **Declared Limitations**:
  1. Direct truncated-Fock Helstrom error $p_H$ is computed on refined covariance-level finalists (ranked via squared-overlap fidelity $F$ and Pirandola–Lloyd Gaussian QCB) rather than via full 3D direct-$p_H$ global search; consequently, no point is claimed to be a global or family minimum, and every winning point is labeled strictly as the *best screened candidate* / *best located candidate* in the domain $[2, 60] \times [0.5, 2.6] \times [-\pi, \pi)$.
  2. Quadrature accuracy is verified via $2\times$ density and $2\times$ UV-range refinement (`nl=12000, nk=10000, kmax_fac=100, lspan=14`) coupled with 50-digit `mpmath` Fuchs–van de Graaf error propagation rather than rigorous interval arithmetic on the continuous integrals.
  3. At $s = 4$, the largest covariance eigenvalue reaches $\lambda_{\max} \approx 1213$; the exact-projection Fock computation is converged up to $n_{\max} = 10{,}000$ where the observed $n_{\max} = 8000 \to 10{,}000$ shift is $\le 1.02 \times 10^{-7}$ and retained traces exceed $0.99999999$, while the conservative $\sqrt{\varepsilon}$ gentle-measurement worst-case half-width remains $4.9\text{--}7.8 \times 10^{-5}$ (Markov bound $4.1\text{--}6.6 \times 10^{-4}$).
  4. As noted in `reviews/TASK_BOARD.md`, Task T3 does not modify the frozen core physics or presuppose the final sign-off of Astra's Stage 1 audit.

---

## 1. Executive Summary

- **Central Question**: Is the ~23% two-sector Helstrom error reduction relative to the equal-weight source working point specific to the baseline parameters $(N=6, \Lambda=0.5, s=3)$?
- **Headline Finding** `[derived]`: **No.** Across all seven configurations specified in `reviews/TASK_BOARD.md` (baseline plus one-at-a-time variations $N \in \{4, 8\}$, $\Lambda \in \{0.25, 1.0\}$, and $s \in \{2, 4\}$), the two-sector detector family $\psi_R \propto c_A \psi_A + c_B \psi_B$ ($c_B = 1$, $c_A = \text{mag}\,e^{i\,\text{phase}}$) achieves a substantial, **strictly interior** reduction in direct truncated-Fock Helstrom error $p_H$, ranging from **10.00% to 37.70%**:
  - **Packet frequency $N$ (at $\Lambda = 0.5, s = 3$)** `[derived]`: Relative improvement is nearly invariant at **22.90%** ($N=4$), **22.65%** ($N=6$), and **24.36%** ($N=8$). Notably, while $N=6$ and $N=8$ favor the low-$aL$, high-asymmetry basin ($aL \approx 4.79\text{--}5.78$, $\text{mag} \approx 1.67\text{--}1.81$, $\text{phase} \approx +2.63\text{--}+2.90$), $N=4$ switches to a distinct mid-$aL$, near-balanced basin ($aL \approx 11.49$, $\text{mag} \approx 1.20$, $\text{phase} \approx +0.25$) while preserving the ~23% gain.
  - **Infrared cutoff $\Lambda$ (at $N = 6, s = 3$)** `[derived]`: Relative improvement depends strongly and inversely on $\Lambda$: **31.61%** ($\Lambda=0.25$), **22.65%** ($\Lambda=0.5$), and **16.83%** ($\Lambda=1.0$). Lowering $\Lambda$ amplifies Unruh noise $n_U$ strongly at the high-$aL$ equal-weight source point ($n_U = 0.753$, $p_H = 0.116314$), whereas the low-$aL$ asymmetric candidate suppresses $n_U$ by $7\times$ ($n_U = 0.107$, $p_H = 0.079543$). Raising $\Lambda$ to $1.0$ lowers $n_U$ enough that a mid-$aL$ near-balanced basin ($aL \approx 18.55$, $\text{mag} \approx 1.15$, $\text{phase} \approx +0.14$) outperforms the low-$aL$ lobe, still yielding 16.83% reduction.
  - **Squeezing $s$ (at $N = 6, \Lambda = 0.5$)** `[derived]`: Relative improvement scales strongly and monotonically with $s$: **10.00%** ($s=2$), **22.65%** ($s=3$), and **37.70%** ($s=4$). Strikingly, the best screened candidate remains anchored in the **same low-$aL$ basin** across all three squeezing strengths—$(4.742, 1.801, +2.667)$ at $s=2$, $(4.790, 1.813, +2.633)$ at $s=3$, and $(4.800, 1.813, +2.625)$ at $s=4$—whereas the equal-weight source working point migrates outward from $aL_{\text{src}} = 22.48$ ($s=2$) to $38.70$ ($s=3$) to $71.90$ ($s=4$, outside $[2, 60]$) with escalating Unruh noise ($n_U = 0.275 \to 0.478 \to 0.883$).
- **Baseline Control Reproduction** `[verified from source]`: At the fixed O2b2 baseline controls, our independent pipeline reproduces $p_H(\text{SRC}) = 0.1010054659$ (reference `0.1010054646`, $|\Delta p_H| = 1.34 \times 10^{-9}$) and $p_H(\text{L1}) = 0.0781250077$ (reference `0.0781250049`, $|\Delta p_H| = 2.86 \times 10^{-9}$). Independent baseline screening locates `SRC` at $aL = 38.7016$ and the best screened candidate at $(4.7902, 1.8129, +2.6326)$ with $p_H = 0.07812486$ (well inside Reviewer K's basin tolerances $\Delta aL \le 0.5, \Delta\text{mag} \le 0.05, \Delta\text{phase} \le 0.1$).

---

## 2. Scope, Model Conventions & Validation Controls

All computations adhere strictly to the common model in `reviews/TASK_BOARD.md` `[verified from source]`:

- **Units & Conventions**: $c = L = 1$; vacuum covariance $\sigma_{\text{vac}} = \mathbb{I}_2$; equal priors ($\pi_0 = \pi_1 = 1/2$); squared-overlap Gaussian fidelity $F(\sigma_E, \sigma_S)$ (Eq. 15 of `arXiv:2512.24424v2`); Pirandola–Lloyd Gaussian Quantum Chernoff Bound $Q_{\text{CB}} = \inf_{t \in (0,1)} \text{Tr}(\rho_E^t \rho_S^{1-t})$.
- **Two-Sector Detector Family**: $\psi_R \propto c_A \psi_A + c_B \psi_B$ with $c_B = 1$ and $c_A = \text{mag} \cdot e^{i \cdot \text{phase}}$.
- **Screening Domain & Periodic Phase Discipline**: $aL \in [2, 60]$, $\text{mag} \in [0.5, 2.6]$, and $\text{phase} \in [-\pi, \pi)$ wrapped canonically modulo $2\pi$ (`((phi + pi) % (2*pi)) - pi`) throughout grid evaluation, Nelder–Mead refinement, and 1D local profile checks—**never clipped** (following `reviews/optimization/C_claude/o2a2/C_O2A2_REPORT.md`).
- **Source Working Point**: Equal weights ($\text{mag}=1, \text{phase}=0$), $aL$ minimizing squared-overlap fidelity $F$ via broad search over $aL \in [1, 300]$ (auto-expanding if monotonic) followed by exact production-quadrature 1D bounded Brent (`xatol = 1e-4`).

### Step 0 Self-Validation & Baseline Controls `[verified from source]`

1. **Exact-projection Bargmann recurrence vs. padded matrix exponential (`expm`, `pad=500`, `nmax=200`)** at L1: $\max_{m,n} |\rho_{\text{Bargmann}} - \rho_{\text{expm}}| = 3.44 \times 10^{-15}$ (machine precision).
2. **Baseline Reference Controls (`nmax = 3000`, production quadrature `nl=6000, nk=5000, kmax_fac=50, lspan=9`)**:

| Control Point | $(aL, \text{mag}, \text{phase})$ | $F$ | $Q_{\text{CB}}/2$ | $p_H$ (G, $n_{\max}=3000$) | Reference $p_H$ (O2b2) | $|\Delta p_H|$ | $\text{Tr}(P\rho_E P)$, $\text{Tr}(P\rho_S P)$ | Markov Cert. Half-Width |
|---|---|---|---|---|---|---|---|---|
| `SRC` | $(38.700500, 1.000000, 0.000000)$ | 0.19123997 | 0.17355034 | **0.101005465934** | 0.101005464595 | $1.34 \times 10^{-9}$ | 1.000000000000, 1.000000000001 | $2.71 \times 10^{-8}$ |
| `L1` | $(4.7890625, 1.8140625, +2.638219)$ | 0.14171258 | 0.13715292 | **0.078125007741** | 0.078125004882 | $2.86 \times 10^{-9}$ | 1.000000000000, 0.999999999999 | $2.26 \times 10^{-8}$ |

*(The $1.3\text{--}2.9 \times 10^{-9}$ difference relative to O2b2 stems solely from our upgraded UV cutoff `kmax_fac = 50, nk = 5000` vs. `kmax_fac = 25, nk = 4000`; at identical `kmax_fac = 25, nk = 4000`, the difference is $1.6 \times 10^{-13}$ and $4.7 \times 10^{-13}$.)*

---

## 3. Methodology

### 3.1 Independent Rindler–Minkowski Sector Integrals `[derived]`
- Rindler momentum $k$ is discretized on a geometric grid $k \in [\Lambda, k_{\max}]$ with $k_{\max} = \text{kmax\_fac} \cdot \max(aL, 1)$, and Minkowski momentum $l$ on a uniform grid $l \in [\Lambda, N + l_{\text{span}}\sqrt{2}]$.
- The Bogoliubov overlap kernel $(w_{I,k}, u_l)$ is evaluated in log-space via `scipy.special.loggamma(1 - i k/a)` to avoid overflow/underflow. Using the exact principal-branch symmetry $w_u(-k, -l, a) = \overline{w_u(k, l, a)}$ for $k, l > 0$ (verified directly to $2.2 \times 10^{-16}$ against separate kernel construction while keeping $g_B$ and $g_A$ explicitly distinct), the $l$-integrals are evaluated via exact trapezoidal weights and BLAS complex matrix multiplication.
- The Unruh thermal occupation $n_U$ is computed with the exact Bose–Einstein factor $1/(\exp(2\pi |k|/a) - 1)$ (`1 / np.expm1`), using separate left/right sector weights $(|c_A|^2 U_A + U_B) / (|c_A|^2 I_A + I_B)$.

### 3.2 Two-Stage Periodic Covariance Screen & Exact Polish `[derived]`
- **Stage 1 (Full 3D Grid)**: For each of the 5 unique $(N, \Lambda)$ pairs, sector integrals are precomputed on a 102-point $aL$ grid spanning $[2, 60]$ (step 0.25 on $[2, 12]$, 0.5 on $[12.5, 25]$, 1.0 on $[26, 60]$) with `nl=3000, nk=2000, kmax_fac=25`. At every $aL$ slice, $F$ is evaluated vectorized over $85 \times 128 = 10{,}880$ $(\text{mag}, \text{phase})$ points (`phase` uniform on $[-\pi, \pi)$ with `endpoint=False`), and Gaussian $Q_{\text{CB}}$ is evaluated on every slice winner plus the top 120 $F$-points.
- **Stage 2 (Wrapped Refinement & Exact Production Polish)**: Circularly distinct top $F$-basins and $Q_{\text{CB}}$-basins are refined with unconstrained wrapped phase via cubic splines of the 102-point sector cache, then deduplicated and polished directly on **exact production quadrature** (`nl=6000, nk=5000, kmax_fac=50, lspan=9`) via nested 1D bounded Brent in $aL$ around exact 2D wrapped Nelder–Mead in $(\text{mag}, \text{phase})$ (explicitly testing exact box edges $aL=2, 60$ whenever touched). Distinct finalists are ranked by direct truncated-Fock $p_H$ before selecting the best screened candidate for full $n_{\max}$ convergence.

### 3.3 Unconditionally Stable Exact-Projection Fock Helstrom Engine `[derived]`
- For any centered single-mode Gaussian state with covariance $\sigma$, diagonalizing $A = (\sigma + I_2)/2 = R(\phi)\,\mathrm{diag}(a_1, a_2)\,R(\phi)^T$ ($a_1 \le a_2$, $\det R = +1$) gives the exact Bargmann-kernel recurrence for the real-rotated Fock matrix elements $\tilde{\rho}_{m,n}$:
  $$\tilde{\rho}_{m,n} = \frac{1}{\sqrt{m}}\left(\alpha \sqrt{m-1}\,\tilde{\rho}_{m-2,n} + \beta \sqrt{n}\,\tilde{\rho}_{m-1,n-1}\right), \quad \alpha = -\tfrac{1}{2}(a_1^{-1}-a_2^{-1}), \quad \beta = 1 - \tfrac{1}{2}(a_1^{-1}+a_2^{-1}).$$
- Evaluating strictly the **lower triangle** ($n \le m$) and mirroring by symmetry guarantees $|\alpha|\sqrt{(m-1)/m} + |\beta|\sqrt{n/m} < 1$ everywhere, making the recurrence **unconditionally stable** even at $s=4, n_{\max}=10{,}000$ without matrix-exponential cutoff-edge artifacts.
- Because parity is conserved, $P\rho_E P - P\rho_S P$ block-diagonalizes into independent even- and odd-parity Hermitian blocks ($4\times$ speedup, $2\times$ lower RAM), yielding exact $D(P\rho_E P, P\rho_S P) = D_{\text{even}} + D_{\text{odd}}$ and $p_H^{(n_{\max})} = \frac{1}{2}(1 - D)$.
- Every final point is asserted against: symplectic physicality ($\nu \ge 1$), exact trace bounds ($\text{Tr}(P\rho P) \le 1$), exact tail $\le$ generating-function Markov tail bound ($\varepsilon_{\text{exact}} \le \varepsilon_{\text{Markov}}$), Fuchs–van de Graaf bounds, and $p_H \le Q_{\text{CB}}/2$.

---

## 4. Seven-Configuration Robustness Results

### 4.1 Headline Comparison Table `[derived]`

Full machine-precision records are saved in `G_T3_RESULTS.csv` and `G_T3_SUMMARY.json`.

| Config ID | $(N, \Lambda, s)$ | Varied | $aL_{\text{src}}$ | $n_U^{\text{src}}$ | $p_H(\text{src})$ | Best Screened Candidate $(aL, \text{mag}, \text{phase})$ | $n_U^{\text{best}}$ | $p_H(\text{best})$ | $\Delta p_H$ | Rel. Improvement | Domain Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `BASE_N6_L050_s3` | $(6, 0.50, 3)$ | baseline | 38.7016 | 0.4777 | **0.101005** | $(4.7902,\; 1.8129,\; +2.6326)$ | 0.0522 | **0.078125** | 0.022881 | **22.65%** | `STRICTLY_INTERIOR` |
| `VAR_N4_L050_s3` | $(4, 0.50, 3)$ | $N$ | 34.4765 | 0.6486 | **0.100618** | $(11.4879,\; 1.2020,\; +0.2481)$ | 0.2136 | **0.077574** | 0.023044 | **22.90%** | `STRICTLY_INTERIOR` |
| `VAR_N8_L050_s3` | $(8, 0.50, 3)$ | $N$ | 42.1258 | 0.3895 | **0.100180** | $(5.7821,\; 1.6652,\; +2.9021)$ | 0.0479 | **0.075781** | 0.024399 | **24.36%** | `STRICTLY_INTERIOR` |
| `VAR_N6_L025_s3` | $(6, 0.25, 3)$ | $\Lambda$ | 30.6078 | 0.7525 | **0.116314** | $(4.2551,\; 1.9332,\; +2.8353)$ | 0.1074 | **0.079543** | 0.036771 | **31.61%** | `STRICTLY_INTERIOR` |
| `VAR_N6_L100_s3` | $(6, 1.00, 3)$ | $\Lambda$ | 49.7450 | 0.3055 | **0.089283** | $(18.5511,\; 1.1480,\; +0.1397)$ | 0.1073 | **0.074259** | 0.015023 | **16.83%** | `STRICTLY_INTERIOR` |
| `VAR_N6_L050_s2` | $(6, 0.50, 2)$ | $s$ | 22.4826 | 0.2749 | **0.191646** | $(4.7415,\; 1.8008,\; +2.6670)$ | 0.0514 | **0.172474** | 0.019172 | **10.00%** | `STRICTLY_INTERIOR` |
| `VAR_N6_L050_s4` | $(6, 0.50, 4)$ | $s$ | 71.8971 | 0.8827 | **0.052843** | $(4.8000,\; 1.8134,\; +2.6254)$ | 0.0524 | **0.032921** | 0.019922 | **37.70%** | `STRICTLY_INTERIOR` |

### 4.2 Fidelity, QCB, and Fuchs–van de Graaf Bounds `[derived]`

Every configuration strictly satisfies $\frac{1}{2}(1 - \sqrt{1-F}) \le p_H \le \min(Q_{\text{CB}}/2, \frac{1}{2}\sqrt{F})$ at both the source working point and the best screened candidate:

| Config ID | $F(\text{src})$ | $Q_{\text{CB}}/2(\text{src})$ | FvG $[\text{lo}, \text{hi}]$ (src) | $p_H(\text{src})$ | $F(\text{best})$ | $Q_{\text{CB}}/2(\text{best})$ | FvG $[\text{lo}, \text{hi}]$ (best) | $p_H(\text{best})$ |
|---|---|---|---|---|---|---|---|---|
| `BASE_N6_L050_s3` | 0.191240 | 0.173550 | $[0.050345, 0.218655]$ | 0.101005 | 0.141713 | 0.137153 | $[0.036781, 0.188224]$ | 0.078125 |
| `VAR_N4_L050_s3` | 0.190461 | 0.172953 | $[0.050128, 0.218209]$ | 0.100618 | 0.140452 | 0.136242 | $[0.036441, 0.187385]$ | 0.077574 |
| `VAR_N8_L050_s3` | 0.189361 | 0.172264 | $[0.049822, 0.217578]$ | 0.100180 | 0.136667 | 0.133321 | $[0.035421, 0.184842]$ | 0.075781 |
| `VAR_N6_L025_s3` | 0.226181 | 0.196988 | $[0.060165, 0.237792]$ | 0.116314 | 0.144725 | 0.139457 | $[0.037594, 0.190213]$ | 0.079543 |
| `VAR_N6_L100_s3` | 0.165353 | 0.155096 | $[0.043205, 0.203318]$ | 0.089283 | 0.133397 | 0.130821 | $[0.034542, 0.182618]$ | 0.074259 |
| `VAR_N6_L050_s2` | 0.419286 | 0.301418 | $[0.118977, 0.323762]$ | 0.191646 | 0.373402 | 0.277239 | $[0.104210, 0.305533]$ | 0.172474 |
| `VAR_N6_L050_s4` | 0.089593 | 0.094933 | $[0.022924, 0.149661]$ | 0.052843 | 0.052343 | 0.060335 | $[0.013262, 0.114393]$ | 0.032921 |

---

## 5. Physical Interpretation: Two Competing Basins & Parameter Trends

1. **Two Distinct Strictly Interior Basins** `[derived]`:
   - **Low-$aL$ High-Asymmetry Basin** ($aL \in [4.25, 5.78]$, $\text{mag} \in [1.67, 1.93]$, $\text{phase} \in [+2.63, +2.90]\,\text{rad}$): Wins in 5 of 7 configurations (`BASE`, `N=8`, `Lambda=0.25`, `s=2`, `s=4`). Operating at small $aL$ cuts Unruh thermal occupation $n_U$ by $5\text{--}17\times$ relative to the equal-weight source working point while strong sector weighting ($\text{mag} \sim 1.8$) and near-$\pi$ phase interference preserve signal contrast.
   - **Mid-$aL$ Near-Balanced Basin** ($aL \in [11.49, 18.55]$, $\text{mag} \in [1.15, 1.20]$, $\text{phase} \in [+0.14, +0.25]\,\text{rad}$): Wins in `VAR_N4_L050_s3` and `VAR_N6_L100_s3`. When either the IR cutoff is raised ($\Lambda=1.0$, suppressing Unruh noise at moderate $aL$) or the packet frequency is lowered ($N=4$, weakening low-$aL$ Rindler overlap), the landscape tilts smoothly toward moderate $aL$ with mild sector asymmetry. Direct slice scans confirm that in both `N=4` and `Lambda=1.0`, the low-$aL$ shoulder ($aL \approx 4.8$, $F \approx 0.1517$ and $0.1461$) lies strictly above the mid-$aL$ valley ($F = 0.14045$ and $0.13340$).
2. **Squeezing Amplification & Source-Point Drift** `[derived]`:
   - Varying $s \in \{2, 3, 4\}$ at fixed $(N=6, \Lambda=0.5)$ barely moves the best screened candidate ($\Delta aL < 0.06$, $\Delta\text{mag} < 0.013$, $\Delta\text{phase} < 0.042$), keeping $n_U^{\text{best}} \approx 0.052$ nearly constant.
   - Conversely, the equal-weight source working point must move to much larger accelerations ($aL_{\text{src}} = 22.48 \to 38.70 \to 71.90$) to match the squeezing gain, incurring heavy Unruh noise ($n_U^{\text{src}} = 0.275 \to 0.478 \to 0.883$). This explains why the relative Helstrom error improvement climbs steeply from **10.00%** ($s=2$) to **22.65%** ($s=3$) to **37.70%** ($s=4$).
3. **Agreement Between $F$-Refined and $Q_{\text{CB}}$-Refined Candidates** `[derived]`:
   - In all 7 configurations, the $F$-refined and $Q_{\text{CB}}$-refined candidates lie in the **exact same basin** (max separation across all 7 configs: $\Delta aL \le 0.077$, $\Delta\text{mag} \le 0.021$, $\Delta\text{phase} \le 0.025$), with the $Q_{\text{CB}}$-refined candidate consistently yielding marginally lower direct $p_H$ (verified explicitly at `VAR_N6_L050_s2`: $p_H = 0.172474$ vs. $0.172490$).
4. **Domain Interiority & Wrapped Local Curvature** `[derived]`:
   - All 7 best screened candidates are `STRICTLY_INTERIOR` with large margins from every box boundary ($aL \in [4.26, 18.55] \subset [2, 60]$, $\text{mag} \in [1.15, 1.93] \subset [0.5, 2.6]$).
   - Wrapped 1D profiles in `G_T3_SCREEN_SUMMARY.csv` confirm strict local upward curvature in both wrapped phase ($\pm 0.05\,\text{rad}$) and magnitude ($\pm 0.025$) for all 7 configurations.

---

## 6. Truncated-Fock Convergence & Quadrature Verification

### 6.1 Final Fock Cutoffs, Retained Traces & Convergence Steps `[derived]`

Full 4-step convergence histories for all 14 points (56 rows) are recorded in `G_T3_FOCK_CONVERGENCE.csv`.

| Config ID | Point | Final $n_{\max}$ | $\lambda_{\max}$ | $\text{Tr}(P\rho_E P)$ | $\text{Tr}(P\rho_S P)$ | $|\Delta p_H|$ (last step) | Exact-Tail Cert. HW | Markov Cert. HW |
|---|---|---|---|---|---|---|---|---|
| `BASE_N6_L050_s3` | `SOURCE` | 3000 | 164.2 | 1.000000000000 | 1.000000000000 | $6.94 \times 10^{-14}$ | $0.00 \times 10^{0}$ | $2.71 \times 10^{-8}$ |
| `BASE_N6_L050_s3` | `BEST` | 3000 | 164.7 | 1.000000000000 | 1.000000000000 | $6.58 \times 10^{-14}$ | $4.74 \times 10^{-8}$ | $2.28 \times 10^{-8}$ |
| `VAR_N4_L050_s3` | `SOURCE` | 3000 | 179.8 | 1.000000000000 | 1.000000000000 | $8.46 \times 10^{-13}$ | $4.21 \times 10^{-8}$ | $1.19 \times 10^{-7}$ |
| `VAR_N4_L050_s3` | `BEST` | 3000 | 164.4 | 1.000000000000 | 1.000000000000 | $6.79 \times 10^{-14}$ | $1.29 \times 10^{-8}$ | $2.60 \times 10^{-8}$ |
| `VAR_N8_L050_s3` | `SOURCE` | 3000 | 174.3 | 1.000000000000 | 1.000000000000 | $2.99 \times 10^{-13}$ | $0.00 \times 10^{0}$ | $6.27 \times 10^{-8}$ |
| `VAR_N8_L050_s3` | `BEST` | 3000 | 169.9 | 1.000000000000 | 1.000000000000 | $1.52 \times 10^{-13}$ | $2.58 \times 10^{-8}$ | $3.96 \times 10^{-8}$ |
| `VAR_N6_L025_s3` | `SOURCE` | 3000 | 164.4 | 1.000000000000 | 1.000000000000 | $9.70 \times 10^{-14}$ | $2.36 \times 10^{-8}$ | $3.58 \times 10^{-8}$ |
| `VAR_N6_L025_s3` | `BEST` | 3000 | 154.7 | 1.000000000000 | 1.000000000000 | $1.15 \times 10^{-14}$ | $0.00 \times 10^{0}$ | $7.17 \times 10^{-9}$ |
| `VAR_N6_L100_s3` | `SOURCE` | 3000 | 165.1 | 1.000000000000 | 1.000000000000 | $7.29 \times 10^{-14}$ | $0.00 \times 10^{0}$ | $2.60 \times 10^{-8}$ |
| `VAR_N6_L100_s3` | `BEST` | 3000 | 176.4 | 1.000000000000 | 1.000000000000 | $4.02 \times 10^{-13}$ | $0.00 \times 10^{0}$ | $7.52 \times 10^{-8}$ |
| `VAR_N6_L050_s2` | `SOURCE` | 800 | 24.2 | 1.000000000000 | 1.000000000000 | $0.00 \times 10^{0}$ | $1.05 \times 10^{-8}$ | $9.17 \times 10^{-15}$ |
| `VAR_N6_L050_s2` | `BEST` | 800 | 22.9 | 1.000000000000 | 1.000000000000 | $0.00 \times 10^{0}$ | $0.00 \times 10^{0}$ | $1.30 \times 10^{-15}$ |
| `VAR_N6_L050_s4` | `SOURCE` | 10000 | 1178.4 | 0.999999995643 | 0.999999991950 | $1.02 \times 10^{-7}$ | $7.79 \times 10^{-5}$ | $6.58 \times 10^{-4}$ |
| `VAR_N6_L050_s4` | `BEST` | 10000 | 1213.0 | 0.999999990688 | 0.999999999998 | $6.77 \times 10^{-8}$ | $4.90 \times 10^{-5}$ | $4.11 \times 10^{-4}$ |

*Note on `s = 4` convergence* `[derived]`: Across $n_{\max} \in \{4000, 6000, 8000, 10000\}$, the successive steps in $p_H$ decay geometrically by a factor of $\sim 33\times$ per $\Delta n_{\max} = 2000$:
- `SOURCE`: $1.31 \times 10^{-4} \to 3.55 \times 10^{-6} \to 1.02 \times 10^{-7}$ (extrapolated remaining truncation error $\sim 3 \times 10^{-9}$).
- `BEST`: $7.17 \times 10^{-5} \to 2.11 \times 10^{-6} \to 6.77 \times 10^{-8}$ (extrapolated remaining truncation error $\sim 2 \times 10^{-9}$).
Thus both $s=4$ values are numerically converged to $< 1.1 \times 10^{-7}$ (nearly $10\times$ tighter than Reviewer K's $10^{-6}$ tolerance), while the worst-case $\sqrt{\varepsilon}$ gentle-measurement certificate half-widths remain $7.8 \times 10^{-5}$ and $4.9 \times 10^{-5}$ due to the square-root scaling of gentle measurement.

### 6.2 $2\times$ Quadrature & UV-Range Refinement Check `[derived]`

Comparing production quadrature (`nl=6000, nk=5000, kmax_fac=50, lspan=9`) against $2\times$ refined quadrature (`nl=12000, nk=10000, kmax_fac=100, lspan=14`) in `G_T3_QUADRATURE_CHECK.csv`:
- **6 of 7 configurations (`BASE`, `N=8`, `Lambda=0.25`, `Lambda=1.0`, `s=2`, `s=4`)**: 50-digit `mpmath` Fuchs–van de Graaf upper bound $\Delta p_H \le 8.0 \times 10^{-8}\text{--}2.0 \times 10^{-7}$, with observed direct-$p_H$ shift $5.7 \times 10^{-10}\text{--}1.9 \times 10^{-8}$.
- **`VAR_N4_L050_s3` ($N=4, \Lambda=0.5$)**: observed direct-$p_H$ shift is $2.27 \times 10^{-7}$ (`SOURCE`) and $2.17 \times 10^{-7}$ (`BEST`), well below the $10^{-6}$ verifier tolerance (conservative FvG upper bound $1.93 \times 10^{-6}$ and $2.68 \times 10^{-6}$). Diagnostic isolation confirmed this sensitivity comes from the finite UV cutoff $k_{\max}$ (`max|dS| = 3.26e-6` when doubling $k_{\max}$ from $25a$ to $50a$, halving to $\sim 1.6 \times 10^{-6}$ from $50a$ to $100a$) because $g_B(\Lambda=0.5) \propto \exp(-(0.5 - 4)^2/4) \approx 0.047$ is non-negligible at the sharp IR edge $l=\Lambda$, creating an algebraic $O(1/k_{\max})$ UV tail in the Bogoliubov integral.

---

## 7. Terminology, Claims & Protocol Compliance Audit

- **Terminology & claim discipline** `[verified from source]`: Every selected working point is designated strictly as a *best screened candidate* or *best located candidate* within the finite search box $[2, 60] \times [0.5, 2.6] \times [-\pi, \pi)$—no global-extremum or family-extremum claim is made anywhere in this report, code, CSV files, or UI, and all physical interpretations stay strictly within the 1+1D Rindler–Minkowski two-mode squeezed-state discrimination model of `arXiv:2512.24424v2`.
- **Physical sanity assertions**: All 14 evaluated covariance pairs satisfy $\nu_{\text{ent}}, \nu_{\text{sep}} \ge 1$ and strict positive-definiteness; all 56 Fock runs satisfy $\text{Tr}(P\rho P) \le 1$, $\varepsilon_{\text{exact}} \le \varepsilon_{\text{Markov}}$, Fuchs–van de Graaf bounds, and $p_H \le Q_{\text{CB}}/2$.
- **Independent verification handoff**: All inputs (`G_T3_PARAMS.json`), standalone script (`G_T3_ROBUSTNESS.py`), complete tables (`G_T3_RESULTS.csv`, `G_T3_SCREEN_SUMMARY.csv`, `G_T3_FOCK_CONVERGENCE.csv`, `G_T3_QUADRATURE_CHECK.csv`, `G_T3_SUMMARY.json`), and checksummed environment manifest (`G_T3_ENVIRONMENT.md`) are included in `G_T3.zip` for Reviewer K to audit against the tolerances ($p_H$ to $10^{-6}$; basin $\Delta aL \le 0.5, \Delta\text{mag} \le 0.05, \Delta\text{phase} \le 0.1$).

---

## 8. Deliverables Inventory (`G_T3.zip`)

All files are archived under the repository-standard directory `reviews/robustness/G_gemini/t3/`:

1. `reviews/robustness/G_gemini/t3/G_T3_PARAMS.json` — Frozen parameter manifest for all 7 configurations, baseline controls, quadrature grids, and tolerances.
2. `reviews/robustness/G_gemini/t3/G_T3_ROBUSTNESS.py` — Standalone, reproducible production script (987.1s total runtime on 2 vCPUs).
3. `reviews/robustness/G_gemini/t3/G_T3_RESULTS.csv` — Headline comparison table for all 7 configurations (49 columns).
4. `reviews/robustness/G_gemini/t3/G_T3_SCREEN_SUMMARY.csv` — Refined finalists, moderate-$n_{\max}$ ranking, interiority flags, and wrapped 1D phase/mag curvature profiles.
5. `reviews/robustness/G_gemini/t3/G_T3_FOCK_CONVERGENCE.csv` — Full 56-row $n_{\max}$ convergence table with retained traces and exact/Markov tail certificates.
6. `reviews/robustness/G_gemini/t3/G_T3_QUADRATURE_CHECK.csv` — 14-row $2\times$ quadrature & UV-range refinement table with 50-digit `mpmath` FvG shift bounds and observed $\Delta p_H$.
7. `reviews/robustness/G_gemini/t3/G_T3_SUMMARY.json` — Structured JSON summary of Step 0 controls and all 7 configurations.
8. `reviews/robustness/G_gemini/t3/G_T3_REPORT.md` — This protocol-compliant report.
9. `reviews/robustness/G_gemini/t3/G_T3_ENVIRONMENT.md` — Runtime environment, rerun command, and SHA-256 checksums.

---

## 9. Proposed Repository Ledger Updates (For Project Owner Upload)

Because Reviewer G cannot push directly to GitHub, the project owner may apply the following updates after unpacking `G_T3.zip`:

### Proposed addition to `reviews/CHANGELOG_FOR_REVIEWERS.md`
```markdown
- **2026-12-17 | Reviewer G (Producer) | Task T3 complete (pending K verification)**:
  Delivered `reviews/robustness/G_gemini/t3/` (packaged via `G_T3.zip`). Tested all 7 configurations
  in $(N, \Lambda, s)$ using an independent exact-projection Bargmann Fock engine and periodic wrapped-phase
  screening. Baseline controls reproduced (`SRC`: 0.10100547, `L1`: 0.07812501; diff $< 3 \times 10^{-9}$).
  Relative $p_H$ reduction persists across all 7 configurations (10.00%–37.70%), strictly interior in every case;
  basin switching to mid-$aL$ near-balanced candidates observed at $N=4$ and $\Lambda=1.0$. Ready for
  Reviewer K independent verification.
```

### Proposed status line in `00_project/PROJECT_STATUS.md` / `reviews/TASK_BOARD.md`
```markdown
- **T3 (Robustness in N, Lambda, s)**: Producer G package delivered (`reviews/robustness/G_gemini/t3/`,
  uploaded from `G_T3.zip`); awaiting independent verification by Reviewer K (tolerances: $p_H \le 10^{-6}$,
  basin $\Delta aL \le 0.5, \Delta\text{mag} \le 0.05, \Delta\text{phase} \le 0.1$).
```

---

## 10. Machine-Readable Action List

```yaml
task_id: T3
reviewer_id: G
role: producer
date: 2026-12-17
status: delivered_locally_as_zip_awaiting_K_verification
archive_path: G_T3.zip
target_repo_dir: reviews/robustness/G_gemini/t3/
baseline_controls_reproduced: true
all_configurations_strictly_interior: true
headline_improvement_range_pct: [10.00, 37.70]
next_actions:
  - owner: project_owner
    action: unpack G_T3.zip into repository root (creates reviews/robustness/G_gemini/t3/) and commit to branch claude/github-repo-access-hw6bmg
  - owner: project_owner
    action: update reviews/TASK_BOARD.md, reviews/CHANGELOG_FOR_REVIEWERS.md, and 00_project/PROJECT_STATUS.md
  - owner: reviewer_K
    action: independently verify all 7 configurations in G_T3_RESULTS.csv against tolerances (pH <= 1e-6; basin d_aL <= 0.5, d_mag <= 0.05, d_phase <= 0.1), paying special attention to basin switching at (N=4, Lambda=0.5, s=3) and (N=6, Lambda=1.0, s=3), UV tail behavior at N=4, and high-nmax convergence at s=4
```
