# Project audit of Claude O1 broad screening

**Date:** 2026-07-13  
**Reviewed branch:** `ai/C-two-sector-optimization-below24-v01`

## Verdict

**O1 ACCEPTED WITH TARGETED FOLLOW-UP REQUIRED**

The package satisfies the binding O1 scope: covariance-level screening only, no Fock trace-distance calculations and no optimum claim. The script, parameters, report and CSV row counts are internally consistent.

## Verified strengths

- The declared coarse grid is exactly `27 x 21 x 25 = 14,175` points.
- The full output has 16,206 data rows plus one header, matching the committed file size and the programmatic count.
- The source checkpoint reproduces the accepted Stage 1A fidelity and QCB values.
- The correct fidelity-derived Helstrom interval is used.
- Screening quadrature and production quadrature agree at the checked points to about `1.2e-7` in fidelity.
- The report respects the prohibition on inferring direct trace-distance ranking from fidelity/QCB ranking.
- A new low-acceleration, large-phase covariance-level candidate region is clearly identified.

## Required qualifications

1. **No exact-error improvement has yet been shown for family L.**
   Lower fidelity and QCB identify candidates but do not prove that their direct Helstrom error is below the source value. The family-L result remains a covariance-level screening result.

2. **The stored finalists are not fully locally refined.**
   The one-dimensional phase profile through basin 1 finds `F=0.144194` near phase `2.2571`, below the finalist row `F=0.144421` at phase `2.3071`. Local joint refinement is required before Fock ranking.

3. **Magnitude-domain interiority is not settled for family L.**
   Basin 11 is at `mag=1.59375`, only one final refinement step below the `1.60` boundary. The amplitude domain must be extended before calling the valley interior.

4. **The positive-phase half-plane is not a complete phase search.**
   Comparing every positive finalist with its reflected negative-phase point shows that the positive member is better at those same coordinates, but it does not exclude an independent negative-phase basin at different acceleration/magnitude. Targeted negative-phase windows are required.

5. **The family-L 'curved valley' interpretation is plausible, not demonstrated.**
   Several deduplicated seeds may sample one valley, but this needs a denser local map or connected-contour analysis.

6. **Physicality checking should be strengthened.**
   The O1 report checks the one-mode symplectic eigenvalue `sqrt(det sigma) >= 1`, but the follow-up should also assert that each covariance matrix is positive definite by checking its smallest ordinary eigenvalue.

7. **Production checks were performed for the first six basin records, not necessarily the six lowest post-refinement fidelities.**
   In particular, the near-boundary basin 11 was not production-checked and should be checked next.

## Project-level conclusion

O1 resolves the old `aL=24` boundary concern at the covariance-screening level: the old trend continues below 24 and a stronger low-acceleration, large-phase candidate region appears. The result is strong enough to justify targeted follow-up, but not yet direct Fock ranking.

The next task should be a small covariance-only O2a refinement over selected family-L and family-M windows, with expanded magnitude and signed phase. Only after O2a should a compact O2b shortlist be evaluated by direct trace distance.
