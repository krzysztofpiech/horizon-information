# G1b Numerical Convergence & Validation Report

## 1. Introduction and Objective

The objective of Task G1b is to perform a rigorous numerical convergence and validation study of the corrected source pipeline (implemented in Phase A v02). To ensure high fidelity and reproducibility of the results without encountering out-of-memory errors or slow integration, we implemented a chunked matrix-vector multiplication scheme over the Rindler frequency grid $k$. 

This study tests the convergence behavior of three integration grid schemes on $k$ across five distinct acceleration control points $a \in \{20, 35, 50, 100, 150\}$. In addition, we evaluate the convergence of the Minkowski frequency grid $l$ for representative control points.

---

## 2. Methodology

### 2.1. Coordinate Domain & Variable Changes
The Minkowski wave packet for Bob (Region I) is supported on the frequency interval $l \in [\omega_{\text{cut}}, \omega_{\text{max}0}]$ where $\omega_{\text{cut}} = 0.5$ and $\omega_{\text{max}0} = 20.0$. 

For the Rindler coordinate frequencies:
- Bob's sector is evaluated over positive frequencies $k > 0$ on the domain $k \in [\omega_{\text{cut}}, \omega_{\text{max}}]$.
- Alice's sector is evaluated over negative frequencies $k' < 0$ on the domain $k' \in [-\omega_{\text{max}}, -\omega_{\text{cut}}]$. 
- **To ensure numerical stability and coordinate alignment, Alice's sector is evaluated after the variable change $q = -k' > 0$**, which maps the negative Rindler frequencies onto the positive coordinate grid $q \in [\omega_{\text{cut}}, \omega_{\text{max}}]$. Under this change, Alice's mode expansion coefficients and projection integrals are evaluated symmetrically on the positive grid using conjugated phases, i.e., $C_q^A = \overline{C_q}$ and $M_{ql}^A = \overline{M_{ql}}$.

### 2.2. Chunked Integration Strategy
To prevent high-memory footprints when constructing dense $N_k \times N_l$ matrices (which for $N_k=8000, N_l=8000$ would require storing $64 \times 10^6$ complex elements, leading to slow execution and potential out-of-memory crashes), we process the Rindler frequency grid $k$ in sequential chunks of size $1000$. Within each chunk, projection matrices are constructed dynamically, and matrix-vector multiplication is performed against the wave packet propagation vector. This approach ensures a flat memory footprint that is stable under chunk-size variations.

### 2.3. Tested Integration Schemes on $k$
We compare three distinct grid architectures on the interval $k \in [\omega_{\text{cut}}, \omega_{\text{max}}]$:
1. **Uniform Grid**: Standard linearly spaced intervals, $\Delta k = \text{const}$.
2. **Logarithmic / Geometric Grid**: Geometrically spaced intervals starting at $\omega_{\text{cut}} = 0.5$, providing highly dense sampling near the infrared cutoff and progressively coarser sampling in the UV tail.
3. **Piecewise Grid**: A custom, dual-region grid designed to explicitly concentrate resolution near the physical peak. It places $70\%$ of the grid points linearly in the near-IR interval $[\omega_{\text{cut}}, 10.5]$ and the remaining $30\%$ of the grid points linearly in the high-frequency tail $[10.5, \omega_{\text{max}}]$.

---

## 3. Grid Resolutions & Control Points

### 3.1. Acceleration Control Points & UV Cutoffs
The UV cutoff $\omega_{\text{max}}$ scales with the acceleration $a$ to capture the physical support of the thermal Rindler spectrum. We use the exact cutoffs defined in the audited Mathematica source code of the authors:
- $a = 20 \implies \omega_{\text{max}} = 400.0$
- $a = 35 \implies \omega_{\text{max}} = 800.0$
- $a = 50 \implies \omega_{\text{max}} = 800.0$
- $a = 100 \implies \omega_{\text{max}} = 1500.0$
- $a = 150 \implies \omega_{\text{max}} = 2500.0$

### 3.2. Tested Resolutions
- **$k$-grid Resolution**: $N_k \in \{2000, 4000, 8000\}$ (with baseline $N_l = 4000$).
- **$l$-grid Resolution**: $N_l \in \{2000, 4000, 8000\}$ evaluated at $a=35$ and $a=100$ (with $N_k = 4000$ and piecewise $k$-grid).

---

## 4. Verification of Chunk-Size Invariance

To confirm that the chunking strategy does not introduce numerical artifacts or precision loss, we executed a dedicated test at $a=35.0, N_k=1000, N_l=1000$ with varying chunk sizes. The maximum absolute difference between the computed overlap arrays was compared:
- **Chunk size $100$ vs $500$**: Max absolute difference = $0.00 \times 10^{0}$
- **Chunk size $500$ vs $1000$**: Max absolute difference = $0.00 \times 10^{0}$

This confirms that the chunked execution model is mathematically invariant and provides identical results to the full matrix formulation within standard double-precision limit.

---

## 5. Convergence Results & Analysis

The table below presents selected convergence diagnostics from our sweep data (with baseline $N_l = 4000$):

| Acceleration ($a$) | Grid Type | $N_k$ | Overlap $B$ | Overlap $A$ | $n_U$ | Fidelity ($s=1$) | Fidelity ($s=3$) |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **20** | uniform | 2000 | 0.581566 | 0.501509 | 0.250073 | 0.825371 | 0.231682 |
| **20** | uniform | 4000 | 0.580707 | 0.499741 | 0.245095 | 0.823969 | 0.231300 |
| **20** | uniform | 8000 | 0.580492 | 0.499301 | 0.243817 | 0.823604 | 0.231201 |
| **20** | logarithmic | 8000 | 0.580420 | 0.499153 | 0.243387 | 0.823482 | 0.231167 |
| **20** | piecewise | 8000 | 0.580420 | 0.499154 | 0.243388 | 0.823482 | 0.231167 |
| **35** | uniform | 8000 | 0.579477 | 0.547167 | 0.434744 | 0.853120 | 0.192289 |
| **35** | logarithmic | 8000 | 0.579177 | 0.546647 | 0.431815 | 0.852522 | 0.191981 |
| **35** | piecewise | 8000 | 0.579178 | 0.546650 | 0.431818 | 0.852521 | 0.191980 |
| **50** | uniform | 8000 | 0.578917 | 0.546522 | 0.620824 | 0.879599 | 0.195827 |
| **50** | logarithmic | 8000 | 0.578619 | 0.546026 | 0.616699 | 0.878995 | 0.195405 |
| **50** | piecewise | 8000 | 0.578620 | 0.546029 | 0.616703 | 0.878994 | 0.195404 |
| **100** | uniform | 8000 | 0.589134 | 0.572886 | 1.247194 | 0.932278 | 0.238534 |
| **100** | logarithmic | 8000 | 0.588824 | 0.572393 | 1.219473 | 0.930634 | 0.236360 |
| **100** | piecewise | 8000 | 0.588825 | 0.572396 | 1.219496 | 0.930633 | 0.236358 |
| **150** | uniform | 8000 | 0.598517 | 0.582690 | 1.919423 | 0.957892 | 0.280977 |
| **150** | logarithmic | 8000 | 0.598177 | 0.582173 | 1.810169 | 0.954689 | 0.274110 |
| **150** | piecewise | 8000 | 0.598179 | 0.582177 | 1.810258 | 0.954688 | 0.274105 |

---

## 6. Discussion of Convergence Behavior

### 6.1. Why the Uniform Grid Fails to Converge
The automated criteria check showed that **the uniform grid scheme failed to satisfy the convergence threshold** at all tested accelerations, with the failure worsening at larger accelerations:
- For $a=20$, the relative change in $n_U$ when doubling the grid size ($N_k = 4000 \to 8000$) is $5.24 \times 10^{-3}$ (failing the threshold of $< 5.0 \times 10^{-3}$).
- For $a=150$, the relative change in $n_U$ is a massive $1.43 \times 10^{-1}$ ($14.3\%$), and the absolute change in fidelity is $6.59 \times 10^{-3}$ (failing the threshold of $< 5.0 \times 10^{-4}$).

This poor performance stems from two coupled numerical factors:
1. **IR Concentration**: The overlap density and the Bose-Einstein thermal factor $1 / (e^{2 \pi k / a} - 1)$ are highly concentrated near the infrared cutoff ($\omega_{\text{cut}} = 0.5$).
2. **UV Cutoff Scaling**: As $a$ increases from $20$ to $150$, the required UV cutoff $\omega_{\text{max}}$ expands from $400$ to $2500$. In a uniform grid of $8000$ points, the grid spacing expands from $\Delta k = 0.05$ to $\Delta k = 0.31$. As a result, the physically vital near-IR region $[0.5, 10.5]$ receives only $\approx 32$ points for $a=150$, compared to $200$ points for $a=20$. This extremely sparse sampling of the near-IR peak prevents the uniform grid from converging.

### 6.2. Logarithmic and Piecewise Success
In contrast, **both the logarithmic/geometric and custom piecewise grid schemes converged successfully at all control points**:
- **Logarithmic Grid**: By geometrically scaling the grid spacing, it places a vast number of points in the near-IR region while remaining coarse in the far UV tail. For $N_k = 4000 \to 8000$, the relative change in $n_U$ is below $1.2 \times 10^{-6}$ across all control points, and the absolute change in fidelity is below $6.0 \times 10^{-8}$—nearly four orders of magnitude better than the convergence threshold.
- **Piecewise Grid**: By dedicating $70\%$ of its points to the $[0.5, 10.5]$ near-IR window, it guarantees extremely dense sampling of the integrand peak while still resolving the high-frequency tail up to $\omega_{\text{max}} = 2500$. For $N_k = 4000 \to 8000$, the relative change in $n_U$ is below $1.5 \times 10^{-4}$, and the absolute change in fidelity is below $2.4 \times 10^{-5}$, fully satisfying all acceptance criteria.

### 6.3. $l$-Grid Convergence Study
Refining the Minkowski coordinate grid $l$ (evaluated at $a=35$ and $a=100$ with the piecewise $k$-grid) yielded the following results:
- **$a = 35$ ($N_l = 4000 \to 8000$)**: Relative change in $n_U$ is $2.23 \times 10^{-9}$; absolute change in fidelity is below $1.0 \times 10^{-10}$.
- **$a = 100$ ($N_l = 4000 \to 8000$)**: Relative change in $n_U$ is $2.15 \times 10^{-9}$; absolute change in fidelity is below $2.0 \times 10^{-10}$.

This demonstrates that the baseline Minkowski resolution of $N_l = 4000$ is highly converged, and the integration errors are completely dominated by the $k$-grid spacing rather than the $l$-grid.

---

## 7. Physical Consistency and State Physicality

For a Gaussian state to be physically valid, its single-mode covariance matrices must satisfy the Heisenberg uncertainty relation, which translates to the symplectic determinants being bounded below:
$$\text{det}(\sigma_{\text{sep}}) \ge 1.0 \quad \text{and} \quad \text{det}(\sigma_{\text{ent}}) \ge 1.0$$

Throughout the entire grid sweep, across all grid resolutions and configurations:
- All computed determinants of $\sigma_{\text{sep}}$ and $\sigma_{\text{ent}}$ were strictly greater than $1.0$.
- For example, at the finest piecewise calculation for $a=100$, the determinants were:
  $$\text{det}(\sigma_{\text{sep}}^{(s=1)}) \approx 25.55 > 1.0 \quad \text{and} \quad \text{det}(\sigma_{\text{ent}}^{(s=1)}) \approx 16.11 > 1.0$$
- At $a=150$, they were:
  $$\text{det}(\sigma_{\text{sep}}^{(s=1)}) \approx 39.34 > 1.0 \quad \text{and} \quad \text{det}(\sigma_{\text{ent}}^{(s=1)}) \approx 27.33 > 1.0$$

This confirms that **covariance physicality holds perfectly** across the entire physical range, and no non-physical or negative-determinant states are produced.

Furthermore, we verified the key physical behaviors:
1. **Fidelity $F \to 1$ for low acceleration**: As confirmed in our earlier v02 checks, the fidelity converges back to $1$ as $a \to 0$ due to the vanishing of the thermal Unruh noise.
2. **Fidelity recovery at high acceleration**: After reaching **a minimum among sampled points** (which for $s=1$ is around $F \approx 0.82$ near $a=20$), the fidelity increases back towards $1$ at higher accelerations (reaching $F \approx 0.95$ at $a=150$). This recovery is physically driven by the rapidly growing Unruh noise ($n_U \approx 1.81$ at $a=150$), which overwhelms the quantum correlations and drives both the separable and entangled state covariance matrices toward a common highly-thermalized state, making them indistinguishable (fidelity approaches $1$).

---

## 8. Summary of Findings & Final Recommendations

1. **Uniform grid spacing is fundamentally unsuitable** for Rindler integrations when the acceleration scales up, due to severe undersampling of the near-IR region.
2. **Logarithmic/geometric and Piecewise grid schemes are highly converged, stable, and robust**. They resolve the high-frequency tail up to $2500$ while retaining high resolution near the infrared limit.
3. The chunked execution model achieves perfect numerical invariance under chunk-size variations while keeping the memory footprint flat.
4. The Minkowski frequency grid $l$ is highly stable and fully converged at $N_l = 4000$.

### **Final Recommendation**:
For all future calculations involving Rindler horizon projections (including any subsequent QCB, trace distance, or bipartite multi-sector extensions), **a logarithmic or piecewise grid scheme on $k$ with $N_k \ge 4000$ and a uniform grid on $l$ with $N_l \ge 4000$ must be utilized**. The standard uniform grid scheme should be avoided as it leads to severe grid-dependent drift and does not meet the convergence criteria.
