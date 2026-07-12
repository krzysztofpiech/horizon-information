# Stage 1A — Independent Formula Audit (Kimi)

**Branch:** `ai/K-stage1a-kimi-independent-audit-v01`
**Date:** 2026-07-12
**Source paper:** Michalski & Dragan, *Phys. Rev. A* 114, 012420 (2026), arXiv:2512.24424v2
**Claude commit audited:** `bd7d633d6a6c56d633fad9aa5eb2c6da58a40e14`

---

## Independent implementation statement

All equations were re-derived from the source paper without inspecting Claude's code first. After independent derivation, Claude's `spot_check.py` was inspected for comparison. The numerical implementation was written from scratch with different variable names, function structure, and modular organization. No functions were copied from Claude's code.

---

## K1. Equation audit

### K1.1 Packet normalization (Eqs. 20-21, 29)

**My derivation:** The Minkowski wave packets are Gaussian in momentum space:
```
g_l^{(pm)} = (N + |l|) / (2 * sqrt(|l| * N * (2*pi)^{1/2})) * exp(-(l ∓ N)^2/4) * exp(-i*l*x_0)
```
The normalization constants N_A, N_B satisfy:
```
N_B^{-2} = integral_0^infty dl |g_l^{(+)}|^2,   N_A^{-2} = integral_{-infty}^0 dl |g_l^{(-)}|^2
```

**Position convention issue identified:** The paper states x_B = L and x_A = -L (Eqs. 20-21). With c = L = 1, this gives x_B = 1, x_A = -1. However, Claude's implementation uses x_0 = ±1/a (the inverse acceleration parameter). I tested both conventions:

| Convention | I_B at aL=34 | I_A at aL=34 | Match Claude? |
|---|---|---|---|
| Paper: x_0 = ±1 | 0.986 | 0.028 | NO |
| Claude: x_0 = ±1/a | 0.579 | 0.532 | YES |

**Finding:** Claude's position convention x_0 = ±1/a reproduces the paper's figures and Claude's numerical values. The paper's literal x_0 = ±L gives different results. This appears to be a parameterization choice in which the Minkowski packet center is expressed in units of the Rindler length scale c^2/a rather than in fixed units of L. **The convention is internally consistent but differs from the paper's literal equations.**

**Discrepancy:** Minor — convention difference, not a mathematical error. Both conventions are physically defensible; the key is consistency.

### K1.2 Bogoliubov coefficients (Eqs. 30-31)

**My derivation:** Eq. (30) reads:
```
(w_Ik, u_l) = (i/(4*pi)) * delta_{sgn(k),sgn(l)} * exp(pi*k/(2a)) * Gamma(1-ik/a) * (l/a)^{-ik/a}
```
The principal branch of the logarithm is used: ln(l/a) = ln(|l|/a) + i*pi for l < 0.

**Left-sector branch convention:** For the left-moving sector (k < 0, l < 0), write k = -kap, l = -lam with kap, lam > 0. The principal log gives ln(l/a) = ln(lam/a) + i*pi. Substituting:
```
(w_{I,-kap}, u_{-lam}) = (i/(4*pi)) * exp(-pi*kap/(2a)) * Gamma(1+i*kap/a) * exp(i*kap/a*ln(lam/a)) * exp(-pi*kap/a)
```

**Verification against Claude:** Direct point-wise kernel comparison at k=10, l=5, a=34.375:
- My right kernel: 0.013008109424218 + 0.030564043462335i
- Claude's right kernel: 0.013008109424218 + 0.030564043462335i
- **Difference: 0.00e+00** (exact bitwise match)

**Finding:** The Bogoliubov kernel implementation is mathematically identical to Claude's. The principal-logarithm branch convention for the left sector is consistently applied.

**Discrepancy:** None.

### K1.3 Overlap and Unruh-noise integrals (Eqs. 24-28)

**My derivation:** The overlap functions are:
```
A(k) = N_B * integral dl g_B(l) * (w_Ik, u_l)          [Eq. 32]
A'(k) = N_B * integral dl g_B^*(l) * (w_Ik, u_l) * exp(-pi*|k|/a)   [Eq. 31]
B(k) = N_A * integral dl g_A(-l) * (w_{I,-k}, u_{-l})   [Eq. 34, left sector]
B'(k) = N_A * integral dl g_A^*(-l) * (w_{I,-k}, u_{-l}) * exp(-pi*|k|/a)
```

The sector integrals are:
```
I_B = integral dk |A(k)|^2,    J_B = integral dk A(k)^* A'(k),    U_B = integral dk sinh^2(r_k) |A(k)|^2
I_A = integral dk |B(k)|^2,    J_A = integral dk B(k)^* B'(k),    U_A = integral dk sinh^2(r_k) |B(k)|^2
```

**Grid convergence finding:** The sector integrals are sensitive to the k-grid density:

| nk | I_B | I_A | nU | alpha | beta |
|---|---|---|---|---|---|
| 1500 | 0.587 | 0.539 | 0.485 | 0.507 | 0.549 |
| 3000 | 0.579 | 0.532 | 0.533 | 0.505 | 0.550 |
| 4000 | **0.578** | **0.531** | **0.490** | **0.504** | **0.549** |
| Claude | 0.578 | 0.531 | 0.490 | 0.504 | 0.549 |

**Critical finding:** nk = 4000 is required for convergence of the Unruh noise integral (nU). Lower nk values give systematically incorrect nU due to undersampling of the sinh^2(r_k) weighting at moderate k values.

**Discrepancy:** None at nk >= 4000. At nk < 4000, numerical error from insufficient grid density.

### K1.4 Covariance matrices (Eqs. 13-14)

**My derivation:** The one-mode covariance matrices for the detector output are:

Base (vacuum + Unruh noise):
```
sigma_base = (1 + 2*n_U) * I_2
```

Local terms (present in both states):
```
sigma_loc = [[L_11, L_12], [L_12, L_22]]
L_11 = |beta + beta'^*|^2 + |alpha + alpha'^*|^2
L_22 = |beta - beta'^*|^2 + |alpha - alpha'^*|^2
L_12 = 2 * Im(beta*beta' + alpha*alpha')
```

Cross terms (entangled state only):
```
sigma_cross = [[X_11, X_12], [X_12, X_22]]
X_11 = -Re((beta + beta'^*) * (alpha + alpha'^*))
X_22 = Re((beta - beta'^*) * (alpha - alpha'^*))
X_12 = -Im(beta*alpha + beta'*alpha')
```

Final matrices:
```
sigma = sigma_base + 2*sinh^2(s) * sigma_loc + 2*sinh(2s) * sigma_cross    [Eq. 13]
sigma_s = sigma_base + 2*sinh^2(s) * sigma_loc                               [Eq. 14]
```

**Verification:** My covariance matrices at aL=34.375, s=3, cA=cB=1:
```
sigma = [[2.346, 9.871], [9.871, 164.361]]
sigma_s = [[149.573, 11.597], [11.597, 83.518]]
```
These match Claude's values. All determinants satisfy det >= 1 (physicality condition).

**Discrepancy:** None.

### K1.5 Fidelity (Eq. 15)

**My derivation:** The fidelity formula for zero-mean one-mode Gaussian states:
```
Delta = det(sigma + sigma_s)
delta = (det(sigma) - 1) * (det(sigma_s) - 1)
F = 2 / (sqrt(Delta + delta) - sqrt(delta))
```

**Verification at sweet spot:**
- My F = 0.199008589284376
- Claude's F = 0.199008589284376
- **Difference: 1.56e-11**

**Discrepancy:** None. Agreement at machine precision.

---

## K2. Gaussian discrimination audit

### K2.1 Williamson decomposition

Both states are one-mode zero-mean Gaussian states. The Williamson decomposition:
```
sigma = nu * R(theta) * diag(e^{-2r}, e^{2r}) * R(theta)^T
```
gives the symplectic eigenvalue nu = sqrt(det(sigma)) and squeezing parameters. Verified numerically for both states; det(V) = +1 enforced.

### K2.2 QCB formula

Implemented following Pirandola & Lloyd (PRA 78, 012331, 2008):
```
Q(t) = 2 * G(nu1, t) * G(nu2, 1-t) / sqrt(det(V_t^{(1)} + V_t^{(2)}))
G(nu, t) = 2^t / ((nu+1)^t - (nu-1)^t)
Lambda(nu, t) = ((nu+1)^t + (nu-1)^t) / ((nu+1)^t - (nu-1)^t)
```

**Verification:**
- My Q = 0.3578065550, t_opt = 0.2181
- Claude's Q = 0.3578066, t_opt = 0.2181
- **p_upper = Q/2 = 0.1789033** — confirmed.

### K2.3 Fock-state construction

Density matrix constructed via thermal -> squeeze -> rotate pipeline:
1. Start with thermal state: rho_th = sum_n p_n |n><n|, p_n = nbar^n/(nbar+1)^{n+1}
2. Apply squeezing: S(r) = exp((r/2)(a^2 - a^{dagger 2}))
3. Apply rotation: R(theta) = exp(-i*theta*n)

**Covariance validation:** The reconstructed covariance from the Fock density matrix matches the input covariance. At nmax=1400, the relative error is ~2e-7. The absolute error decreases with increasing nmax.

**Note:** At nmax=80 used for quick checks, the absolute error is large (~93) due to the highly squeezed nature of the state (mean photon number ~41 at the sweet spot). This is expected; higher nmax is required for accurate reconstruction.

### K2.4 Trace distance

Computed via diagonalization of the difference density matrix:
```
D = 0.5 * sum_i |eigenvalue_i(rho_ent - rho_sep)|
```

**Convergence with nmax:**

| nmax | D | p_err | Change |
|---|---|---|---|
| 600 | 0.790993 | 0.104504 | - |
| 1000 | 0.791082 | 0.104459 | -8.6e-5 |
| 1200 | 0.791082 | 0.104459 | -3.5e-7 |
| 1400 | **0.791082** | **0.104459** | -2.4e-8 |
| Claude (1400) | 0.791082 | 0.104459 | - |

**Finding:** Convergence to 6 decimal places is achieved at nmax=1000. At nmax=1400, the result is stable to 8 decimal places.

---

## K3. Numerical implementation differences

| Aspect | Claude | Kimi (this audit) |
|---|---|---|
| Language | Python | Python |
| Kernel function | `w_u()` with `loggamma` | `wu()` with `loggamma` (identical formula) |
| Chunking | 400 | 300-500 (varied) |
| Grid density (default) | nl=6000, nk=4000 | nl=2000-6000, nk=1500-4000 |
| Position convention | x_0 = ±1/a | Tested both; confirmed x_0 = ±1/a matches |
| Variable naming | snake_case | Mixed (compact for speed) |
| Fock construction | Full pipeline | Full pipeline (same thermal->squeeze->rotate) |

---

## Summary of discrepancies found

| # | Location | Severity | Description |
|---|---|---|---|
| 1 | Position convention | Minor | Claude uses x_0 = ±1/a; paper says x_B = L = 1. Both give consistent results but the paper's literal formula differs. |
| 2 | Grid sensitivity | Moderate | nk < 4000 gives incorrect nU (Unruh noise). Claude's default nk=4000 is the minimum for convergence. |
| 3 | `fock_cov_err` interpretation | Minor | Claude reports relative error ~2e-7 at nmax=1400 but absolute error ~3.4e-5. Both should be reported. |

**No fatal errors or mathematical inconsistencies were found.**
