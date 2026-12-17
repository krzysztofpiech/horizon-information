# Stage 1A cross-model synthesis

**Date:** 2026-07-13  
**Scope:** Independent validation of the provisional Claude spot-check and determination of which numerical claims may be promoted.

## Executive conclusion

Three model paths were used:

- **Claude:** author of the provisional computation and corrected author-response package;
- **Gemini:** independent source-pipeline reconstruction and grid-convergence study;
- **Kimi:** independent formula/code audit, corrected source discrimination, QCB correction, and targeted checks of Claude's optimized candidates.

The final Stage 1A result is:

`PASS WITH CORRECTIONS`

The source-paper pipeline and the existence of a strictly improving two-sector detector are confirmed. The exact location and value of the optimum over acceleration, magnitude and phase are not yet established.

## 1. Source pipeline

### Gemini

- Attempt v01 failed because it used an incorrect Unruh occupation and mixed sectors improperly.
- Corrected v02 restored the Bose factor, sector domains and the fidelity turnaround.
- G1b established convergence of logarithmic and piecewise `k` grids and showed that the original wide uniform grid was inadequate.

### Kimi

- G1c independently reproduced the corrected nonuniform-grid covariance pipeline.
- G1d corrected a missing factor `2` in Kimi's own QCB implementation.
- Gemini and Kimi agreed to approximately 5--6 significant figures at the shared source-pipeline control points.

### Claude

- The corrected package replaced the uniform grid with a geometric grid.
- The geometric-grid pipeline agrees with a Python adaptive translation of the authors' notebook and with the accepted nonuniform-grid calculations.
- The source-detector working point was refined from the provisional `aL≈34.4` to `aL≈38.70`.

## 2. Canonical source-detector result

For `N=6`, `Lambda=0.5`, `s=3`, equal sector weights and the corrected source pipeline:

- acceleration: `aL* ≈ 38.7005`;
- fidelity: `F ≈ 0.19123997`;
- fidelity-derived Helstrom interval:
  `0.0503446 <= p_H <= 0.2186550`;
- corrected Gaussian QCB upper bound:
  `p_H <= 0.1735503`;
- truncated-Fock trace-distance estimate at `nmax=2200`:
  `D ≈ 0.79798907`;
- Helstrom-error estimate:
  `p_H ≈ 0.10100546`.

The Fock-truncation component is rigorously bounded, conditional on the covariance matrices:

- `|Delta D| <= 7.25e-6`;
- `|Delta p_H| <= 3.63e-6`.

Quadrature errors are convergence-tested but not interval-certified.

An independent Kimi calculation at coarser `nk`, `nl` and `nmax=600` gave `p_H≈0.10105`, within the Stage 1A tolerance.

## 3. Detector reweighting

### Fully confirmed minimum claim

Kimi G1c independently confirmed that the equal-weight source detector is not optimal even in a restricted phase-zero reweighting family. At the sampled point `cA/cB=1.10`, the error decreased from about `0.10147` to about `0.09053`, an improvement of approximately `10.8%`.

Therefore the following claim is fully supported:

> A strictly improving detector exists within the paper's own two-sector span; equal weights are not optimal.

### Strong but provisional extended claim

Claude's joint search over acceleration, magnitude and phase found:

- `aL≈28.25`;
- `|cA/cB|≈1.0875`;
- phase `≈0.0654`;
- `p_H≈0.08609`;
- approximately `14.8%` reduction relative to the best equal-weight source detector.

Kimi's independent candidate checks reproduced error values near `0.086` and the approximate 15% gain.

Kimi C2b then found an even lower candidate at the lower boundary of its extended scan:

- `aL=24`;
- magnitude `≈1.11`;
- phase `≈0.05`;
- Fock-converged value conditional on coarse covariance inputs:
  `p_H≈0.08384`.

This shows that the candidate near `aL≈28.25` is not a stable family optimum and that the search must extend to lower acceleration. The C2b package itself has code/CSV inconsistencies and does not provide a production-quadrature certification at `aL=24`, so `0.08384` remains provisional.

## 4. Fidelity as an optimization proxy

For the equal-weight source detector, fidelity and direct trace distance locate essentially the same broad acceleration basin near `aL≈38.7`.

For the full three-parameter reweighted family, no final conclusion is justified. Existing searches rank candidates initially by fidelity and evaluate direct trace distance only for selected finalists. The family-wide coincidence or separation of the two optima remains open.

The earlier statement that fidelity necessarily misplaces the operating acceleration by `Delta aL≈10` is withdrawn because it compared different detector families and parameter domains.

## 5. Fock-tail certificate

Claude's photon-number tail certificate is mathematically valid:

1. the Gaussian generating function bounds the photon-number tail by Markov's inequality;
2. the gentle-measurement lemma converts the two tail probabilities into a trace-distance error;
3. the projected density operators are unnormalized, as required by the stated bound.

Kimi's former criticism that a factor `sqrt(Tr(rho^2))` was missing was mathematically incorrect and has been retracted.

The certificate controls only the Fock-truncation component. It does not certify numerical quadrature, UV cutoff or optimizer-location errors.

## 6. Claim-status table

| Claim | Stage 1A status |
|---|---|
| Source-paper covariance/fidelity pipeline reproduced | VERIFIED |
| Wide uniform `k` grid is inadequate | VERIFIED |
| Correct source working point is near `aL=38.7` | VERIFIED |
| Source Helstrom error is about `0.1010` | VERIFIED |
| QCB upper bound is about `0.17355` | VERIFIED |
| Equal-weight detector is not optimal | VERIFIED |
| Improvement of at least about 10% exists | VERIFIED |
| Improvement around 15% exists near the tested candidates | STRONGLY SUPPORTED, PROVISIONAL NUMBERS |
| Candidate `p≈0.08384` at `aL=24` | PROVISIONAL |
| Nonzero phase is a resolved physical feature | NOT VERIFIED |
| Exact family optimum has been located | NOT VERIFIED |
| Fidelity and direct-D optima coincide over the full family | NOT VERIFIED |
| Fock-truncation certificate is valid | VERIFIED, CONDITIONAL ON COVARIANCES |
| Total uncertainty is `±4e-6` | NOT VERIFIED; this is only the Fock component |

## 7. Stage-transition recommendation

Close Stage 1A as `PASS WITH CORRECTIONS`.

Carry the following into a dedicated next work package rather than continuing reviewer-loop expansion:

1. production-quadrature optimization over an acceleration interval extending below `aL=24`;
2. direct-D ranking of finalists rather than fidelity-only ranking;
3. explicit phase-zero comparison at every finalist;
4. componentwise numerical error budget;
5. a small independent check of only the final candidate set.

Do not describe the next result as a global optimum unless the admissible detector class and parameter domain are defined and exhaustively controlled.
