# Kimi G1d — QCB normalization correction and reproducibility addendum

## Scope

This is a short correction task. Do not rerun the expensive sector integrals or Fock diagonalizations unless a consistency check requires it.

## Blocking issue

The G1c QCB implementation omitted the leading factor `2` in

```python
Q_t = 2 * G_s(nu1, t) * G_s(nu2, 1-t) / sqrt(det(V_t1 + V_t2))
```

where

```python
G_s(nu, t) = 2**t / ((nu + 1)**t - (nu - 1)**t)
```

Therefore the reported G1c values `Q=0.1742729496` and `p_upper=0.0871364748` are low by a factor of two. The corrected values should be approximately `Q=0.3485458992` and `p_upper=0.1742729496`.

The incorrect upper bound was smaller than the reported Helstrom error `p≈0.101470`, which violates `p_Helstrom <= Q/2` and must be explicitly acknowledged.

## Required work

1. Correct the QCB implementation.
2. Verify the corrected values from the stored G1c covariance matrices or rerun only the cheap covariance/QCB stage.
3. Verify explicitly:
   - `p_Helstrom <= Q/2`;
   - Fuchs–van de Graaf inequalities;
   - `0 <= Q <= 1`.
4. Produce a standalone script that directly writes the corrected CSV/addendum outputs. The submitted G1c script printed values but did not itself generate the full report CSV.
5. Correct the claim wording:
   - `cA/cB=1.10` is the best sampled point in the tested phase-zero grid and a strictly improving point;
   - it is not yet a proven exact continuous or global optimum.
6. Preserve all G1c files unchanged. Write only to the new directory below.

## Output directory

`reviews/stage1a/K_kimi/g1d/`

## Required files

- `K_G1D_QCB_FIX.py`
- `K_G1D_CORRECTED_VALUES.csv`
- `K_G1D_ADDENDUM.md`

## Final verdict

Choose one:

- `G1C CONFIRMED AFTER QCB CORRECTION`
- `FURTHER CORRECTION REQUIRED`

Stop after writing these three files.
