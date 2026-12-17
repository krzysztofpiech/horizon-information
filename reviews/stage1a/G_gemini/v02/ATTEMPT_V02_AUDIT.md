# Gemini Stage 1A — Attempt v02 Audit

**Reviewer/model:** G — Gemini 3.5 Flash  
**Status:** **FORMULA-LEVEL CORRECTION PASSED; NUMERICAL CONVERGENCE NOT YET ESTABLISHED**  
**Disposition:** preserve as a corrected provisional replication. Do not use the high-acceleration numbers as final project results.

## Executive assessment

Attempt v02 fixes the principal physical error from v01. It implements the Bose-weighted Unruh occupation, restores the expected U-shaped fidelity curves, removes Fock/QCB/optimization work from the source-replication step, and runs reproducibly from the supplied script. The generated CSV is consistent with the code.

However, the report's descriptions “extremely high precision,” “pristine,” and “perfectly align” are not supported. The outer Rindler-frequency integral uses a fixed uniform grid of only 2000 points while the upper cutoff grows from 40 to 2500. This makes the low-frequency region increasingly under-resolved exactly where the Bose factor gives it the greatest weight.

## What passed

1. The Unruh term now contains the Bose-Einstein factor `1/expm1(2*pi*k/a)`.
2. Alice and Bob sectors are represented separately after the change of variables `q = -k` for the negative sector.
3. `alphaPrime` and `betaPrime` are calculated as separate arrays/integrals.
4. The low-acceleration limit and the high-acceleration turnaround of fidelity are restored.
5. The script completes in about 21 seconds in an independent rerun and reproduces the submitted CSV.
6. At shared points through `a = 5`, the results agree closely with Claude's spot-check, supporting the core formula translation.

## Remaining blocking issue: outer-grid convergence

An independent chunked rerun of the same formulas gave:

| a | integration grid | nU | F(s=3) |
|---:|---|---:|---:|
| 35 | uniform Nk=2000 | 0.474528 | 0.196377 |
| 35 | uniform Nk=4000 | 0.443277 | 0.193182 |
| 35 | logarithmic Nk=4000 | 0.431816 | 0.191981 |
| 50 | uniform Nk=2000 | 0.676864 | 0.201412 |
| 50 | uniform Nk=4000 | 0.632842 | 0.197048 |
| 50 | logarithmic Nk=4000 | 0.616699 | 0.195405 |
| 100 | uniform Nk=2000 | 1.572147 | 0.261922 |
| 100 | uniform Nk=4000 | 1.323462 | 0.244355 |
| 100 | logarithmic Nk=4000 | 1.219474 | 0.236360 |

The submitted `Nk=2000` values are therefore not converged at large acceleration. The statement of eight-decimal numerical precision is invalid.

This check also reveals that Claude's reported `nU≈2.245` at `a=100` is consistent with a coarse grid spacing of about `1.5` and may itself be a grid artefact. Claude's exact-discrimination result is at `a≈34`, where the discrepancy is smaller but still requires a converged source pipeline.

## Other qualifications

- The code represents the negative sector through the positive variable `q=|k|` and conjugated kernel. This is mathematically legitimate, but the report should state the change of variables explicitly instead of saying that it literally integrates a negative `k_grid`.
- Equality of `alphaPrime` and `betaPrime` is expected from the symmetric packet construction and the conjugate kernel used in code. It is a useful consistency check, not an independent theorem.
- Ten acceleration points locate only the minimum among sampled points, not the absolute minimum.
- Physicality tests for all covariance matrices were not written to the CSV.
- “AI Studio applet build succeeded” has no bearing on scientific validity.

## Decision

Attempt v02 is a successful repair of the **formula-level pipeline**, but not yet a numerically certified replication.

**Project status:** `PASS WITH MAJOR NUMERICAL CORRECTIONS REQUIRED`.

The next Gemini task is restricted to outer/inner integration convergence at a few control points. No QCB, Fock calculations, detector optimization, or figures should be attempted until that gate passes.
