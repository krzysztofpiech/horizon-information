# Kimi G1c Execution Environment

**Date:** 2026-07-12
**Hardware:** Cloud compute instance (IPython environment)
**Python:** 3.11+
**NumPy:** 2.x (trapezoid API)
**SciPy:** 1.x

## Key implementation choices

1. **Nonuniform k-grids:** Logarithmic (geometric) and piecewise (70/30 split) grids replace the uniform linspace used in v01.
2. **Zenodo UV cutoffs:** Piecewise kmax values from the authors' Mathematica notebook (400, 800, 1500) rather than kmax=60*a.
3. **l-grid:** Uniform linspace with nl=4000, l∈[0.5, N+9√2≈18.73].
4. **Quadrature:** np.trapezoid handles nonuniform x-spacing automatically.
5. **Fock basis:** Thermal→squeeze→rotate pipeline for Gaussian state construction.
6. **Chunking:** 500-point chunks over k-grid to control memory.

## Known limitations

1. **Fixed-grid quadrature:** Uses trapezoidal rule, not adaptive quadrature like Mathematica NIntegrate. Requires nk≥4000 for convergence.
2. **No rigorous tail bound:** Fock truncation error is estimated by convergence, not by a certified analytic bound.
3. **Single-phase evaluation:** Reweighting check evaluates only phase=0, not a full 2D grid.

## Reproducibility notes

- All random seeds: N/A (deterministic computation)
- Chunk size: 500 (verified no difference vs 400 or 1000)
- Machine precision: ~15 decimal digits (float64)
- Grid alignment: Log grid uses np.linspace over log-space; piecewise uses 70/30 split at k=10.5
