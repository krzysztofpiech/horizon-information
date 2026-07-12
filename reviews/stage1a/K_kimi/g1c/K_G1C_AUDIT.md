# Audit of Kimi G1c nonuniform-grid recheck

**Date:** 2026-07-12  
**Audited branch:** `ai/K-stage1a-kimi-g1c-v02`  
**Status:** `MOSTLY CONFIRMED — QCB FORMULA CORRECTION REQUIRED`

## 1. What is confirmed

The nonuniform-grid source pipeline agrees with Gemini G1b at the tested acceleration points. The converged covariance inputs at `a=34.375`, `s=3` are consistent with:

- fidelity `F = 0.1922781789`;
- truncated-Fock trace distance near `D = 0.797059` at `nmax=1400`;
- Helstrom estimate near `p_err = 0.101470`;
- a strictly improving reweighted point near `cA/cB = 1.10`, with truncated-Fock estimate near `p_err = 0.090529` at `nmax=800`.

These values remain numerical estimates rather than rigorous infinite-dimensional results. The existence of a strictly improving point appears numerically resolved, but the exact continuous optimum and global optimum in a broader detector class are not established.

## 2. Blocking QCB error

The QCB implementation omits the leading factor `2` in the one-mode Gaussian formula.

The correct structure used previously is

```python
Q_t = 2 * G_s(nu1, t) * G_s(nu2, 1-t) / sqrt(det(V_t1 + V_t2))
```

with

```python
G_s(nu, t) = 2**t / ((nu + 1)**t - (nu - 1)**t)
```

The G1c code implements only the product of the two `G_s` numerators and therefore returns exactly one half of `Q_t`.

Consequently the G1c report's values

- `QCB Q = 0.1742729496`;
- `QCB p_upper = 0.0871364748`;

must be corrected to approximately

- `QCB Q = 0.3485458992`;
- `QCB p_upper = Q/2 = 0.1742729496`.

The incorrect value `0.087136` is smaller than the reported Helstrom error `0.101470`, so it cannot be a valid upper bound. This should have been caught by the claimed inequality check.

The corrected QCB changes only modestly relative to the original uniform-grid result `p_upper ≈ 0.178903`; it is not reduced by 51%.

## 3. Reproducibility limitations

`K_G1C_RECHECK.py` prints the main values but does not itself write `K_G1C_RESULTS.csv`, and it does not reproduce all report diagnostics such as trace deficits. The CSV therefore appears to have been assembled outside the submitted standalone script. A correction addendum should make the script generate all reported outputs directly.

## 4. Claim discipline

Supported after correction:

- nonuniform grids materially correct the covariance inputs;
- the source truncated-Fock Helstrom estimate is approximately `0.1015`;
- `cA/cB = 1.10` is a strictly improving sampled point;
- the sampled one-dimensional optimum remains near `1.10`.

Not yet established:

- a rigorous infinite-dimensional Helstrom value;
- a certified truncation-error bound;
- the exact continuous optimum within the magnitude family;
- the global optimum including relative phase or broader detector modes.

## 5. Required addendum

Kimi should issue a short G1d correction that:

1. restores the missing QCB factor `2`;
2. updates the report and CSV QCB columns;
3. verifies `p_Helstrom <= Q/2`;
4. provides a standalone script that writes the corrected CSV directly;
5. does not rerun the expensive Fock calculations unless necessary.
