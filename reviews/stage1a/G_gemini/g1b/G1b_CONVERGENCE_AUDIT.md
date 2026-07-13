# Gemini G1b convergence audit

**Status:** PASS for numerical grid convergence of the corrected Gemini v02 source pipeline.

## Independent checks performed by project lead

- Parsed all 81 CSV configurations.
- Recomputed selected cases directly from the submitted Python definitions.
- Confirmed the reported logarithmic-grid and piecewise-grid convergence at `a=35` and `a=100`.
- Confirmed that all reported covariance determinants satisfy the one-mode physicality condition `det(sigma) >= 1`.
- Confirmed that chunk size changes do not alter the overlap arrays.

## Quantitative summary

For `N_k=4000 -> 8000` at `N_l=4000`:

| grid | max relative drift in nU | max absolute drift in any fidelity |
|---|---:|---:|
| logarithmic | 1.12e-6 | 5.98e-8 |
| piecewise | 1.48e-4 | 2.33e-5 |

At the finest tested resolution, logarithmic and piecewise grids agree to better than `5e-5` relative in `nU` and `6e-6` absolute in fidelity across all tested accelerations.

## Decision

Gemini attempt v01 remains rejected. Gemini v02 plus G1b now provides a numerically converged implementation of its corrected translated source equations.

This does **not yet close Stage 1A** because:

1. convergence of one implementation is not the same as correctness of the translated equations;
2. Kimi's independent implementation and notebook-backed comparison must be inspected;
3. Claude's Helstrom and detector-reweighting calculations must be rerun using converged nonuniform quadrature inputs.

## Canonical numerical recommendation

Use a logarithmic `k` grid with `N_k >= 4000` and a uniform `l` grid with `N_l >= 4000` for subsequent validation calculations. Preserve a piecewise-grid run as a cross-check.
