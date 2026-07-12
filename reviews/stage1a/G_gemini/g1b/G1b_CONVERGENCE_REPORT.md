# G1b Numerical Convergence & Validation Report

## 1. Introduction and Objective

The objective of Task G1b is to perform a rigorous numerical convergence and validation study of the corrected source pipeline (implemented in Phase A v02). To ensure high fidelity and reproducibility of the results without encountering out-of-memory errors or slow integration, we implemented a chunked matrix-vector multiplication scheme over the Rindler frequency grid $k$.

This study tests the convergence behavior of three integration grid schemes on $k$ across five distinct acceleration control points $a \in \{20, 35, 50, 100, 150\}$. In addition, we evaluate the convergence of the Minkowski frequency grid $l$ for representative control points.

## 2. Methodology

### 2.1. Coordinate Domain & Variable Changes

The Minkowski wave packet for Bob (Region I) is supported on the frequency interval $l \in [\omega_{\text{cut}}, \omega_{\text{max}0}]$ where $\omega_{\text{cut}} = 0.5$ and $\omega_{\text{max}0} = 20.0$.

For the Rindler coordinate frequencies:

- Bob's sector is evaluated over positive frequencies $k > 0$ on the domain $k \in [\omega_{\text{cut}}, \omega_{\text{max}}]$.
- Alice's sector is evaluated over negative frequencies $k' < 0$ on the domain $k' \in [-\omega_{\text{max}}, -\omega_{\text{cut}}]$.
- Alice's sector is evaluated after the variable change $q=-k'>0$, using the corresponding conjugated phases.

### 2.2. Chunked Integration Strategy

The code processes the Rindler-frequency grid in chunks of 1000 points to avoid storing the full $N_k\times N_l$ complex matrix. A dedicated test at $a=35$, $N_k=N_l=1000$ found no floating-point difference between chunk sizes 100, 500 and 1000.

### 2.3. Tested $k$-grid schemes

1. Uniform linear grid.
2. Logarithmic/geometric grid.
3. Piecewise grid with 70% of points in $[0.5,10.5]$ and 30% in the remaining tail.

## 3. Tested resolutions

- accelerations: $a\in\{20,35,50,100,150\}$;
- $N_k\in\{2000,4000,8000\}$;
- baseline $N_l=4000$;
- $N_l\in\{2000,4000,8000\}$ additionally at $a=35$ and $a=100$.

## 4. Selected results at $N_l=4000$, $N_k=8000$

| $a$ | grid | $n_U$ | $F(s=1)$ | $F(s=3)$ |
|---:|---|---:|---:|---:|
| 20 | logarithmic | 0.243387 | 0.823482 | 0.231167 |
| 20 | piecewise | 0.243388 | 0.823482 | 0.231167 |
| 35 | logarithmic | 0.431815 | 0.852522 | 0.191981 |
| 35 | piecewise | 0.431818 | 0.852521 | 0.191980 |
| 50 | logarithmic | 0.616699 | 0.878995 | 0.195405 |
| 50 | piecewise | 0.616703 | 0.878994 | 0.195404 |
| 100 | logarithmic | 1.219473 | 0.930634 | 0.236360 |
| 100 | piecewise | 1.219496 | 0.930633 | 0.236358 |
| 150 | logarithmic | 1.810169 | 0.954689 | 0.274110 |
| 150 | piecewise | 1.810258 | 0.954688 | 0.274105 |

## 5. Convergence findings

For $N_k=4000\to8000$ at $N_l=4000$:

- logarithmic grid: maximum relative change in $n_U$ was about $1.12\times10^{-6}$ and maximum absolute fidelity change about $5.98\times10^{-8}$;
- piecewise grid: maximum relative change in $n_U$ was about $1.48\times10^{-4}$ and maximum absolute fidelity change about $2.33\times10^{-5}$;
- uniform grid failed the project thresholds, increasingly strongly at high acceleration.

The logarithmic and piecewise grids also agree with each other at the finest resolution: the largest relative difference in $n_U$ among tested points is below $5\times10^{-5}$ and the largest absolute fidelity difference below $6\times10^{-6}$.

For the $l$ grid at $a=35$ and $a=100$, changing $N_l=4000\to8000$ on the piecewise $k$ grid changes $n_U$ only at approximately $2\times10^{-9}$ relative and fidelity below $2\times10^{-10}$ absolute.

## 6. Physicality checks

All 81 configurations in the supplied CSV satisfy $\det\sigma\ge1$ for both covariance matrices and all tested squeezing values. The qualitative U-shaped fidelity curve is retained with the converged nonuniform grids.

## 7. Recommendation

For subsequent calculations based on this translated source pipeline, use either:

- logarithmic $k$ grid with $N_k\ge4000$, or
- piecewise $k$ grid with $N_k\ge4000$,

combined with $N_l\ge4000$. Do not use a fixed-size uniform $k$ grid over the acceleration-dependent UV range.

## Project qualification

This study establishes numerical convergence of the Gemini v02 translation under two independent nonuniform quadrature grids. It does not by itself prove that every translated source formula is correct; that requires comparison with independent implementations by Kimi, Claude and/or direct execution of the authors' Mathematica notebook.
