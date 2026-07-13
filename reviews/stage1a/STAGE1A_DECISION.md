# Stage 1A decision record

**Date:** 2026-07-13  
**Decision:** `PASS WITH CORRECTIONS`

## Gate decision

Stage 1A has achieved its validation purpose:

- at least two independent implementations reproduce the corrected source covariance/fidelity pipeline;
- the source-detector Helstrom estimate is independently consistent within tolerance;
- the Gaussian QCB normalization has been corrected and checked;
- a strictly improving detector within the two-sector span is independently confirmed;
- major numerical and claim-level errors in the provisional computation were found and corrected.

Stage 1A does **not** establish a family-wide optimum over acceleration, magnitude and phase.

## Promoted numerical result

At `N=6`, `Lambda=0.5`, `s=3`, equal weights:

- `aL* ≈ 38.7005`;
- `F ≈ 0.19123997`;
- `QCB upper bound ≈ 0.17355034`;
- `p_H ≈ 0.10100546`;
- Fock-only certified uncertainty:
  `|Delta p_H| <= 3.63e-6`, conditional on the covariance inputs.

## Promoted scientific claim

> The equal-weight detector used in the source paper is not optimal within its own two-sector span. Independently checked reweighting reduces the equal-prior Helstrom error by at least approximately 10%, while broader searches indicate a likely improvement of approximately 15% or more.

## Claims explicitly not promoted

- exact or global optimum of the detector family;
- exact optimum acceleration, magnitude or phase;
- a resolved nonzero optimum phase;
- a total certified uncertainty of order `1e-6`;
- fidelity as a universally reliable or unreliable optimization proxy.

## Required next work package

Open a dedicated optimization task using production quadrature. It must:

1. extend acceleration below `aL=24`;
2. define the tested detector family and parameter boundaries;
3. use cheap objectives only for screening;
4. rank finalists by direct trace distance;
5. certify Fock truncation at finalists;
6. report quadrature and optimizer-location errors separately;
7. obtain one independent finalist-only replication.

No additional broad Stage 1A reviewer reruns are required.
