# Project audit — K3 independent piecewise cross-check

## Decision

**PASS FOR O2B1 CROSS-CHECK, WITH CLAIM CORRECTIONS.**

K3 provides a materially different k-quadrature and propagates its covariance differences through the frozen Fock construction. It is sufficient to close the O2b1 requirement that the leading result be checked with an independent nonuniform k grid.

It is not an independent end-to-end physics implementation: packet functions, Bogoliubov kernels, overlap/covariance formulas, QCB and Fock construction are intentionally shared with the frozen Stage 1A core. The independence is specifically at the k-grid and sector-integration level.

## Accepted findings

1. The piecewise grid is genuinely different from the frozen single geomspace grid: four contiguous segments, duplicated endpoints removed, and trapezoidal integration on the actual nonuniform nodes.
2. SRC, L1 and L2 remain physical for frozen, pw4k and pw8k covariances.
3. Direct-D at nmax=1000 changes by:
   - SRC: 2.7561652e-7 in p_N;
   - L1: 1.5563117e-8 in p_N.
4. The observed maximum cross-method discrepancy in p units is therefore 2.76e-7.
5. The L1 improvement over the same-implementation SRC control is approximately 0.02288065 in absolute p and 22.65% relative, overwhelmingly larger than the observed quadrature discrepancy.

## Required claim corrections

### 1. `xcheck_tol_p` is not an uncertainty bound

The value 2.76e-7 may be supplied to the O2b1 merge as the **observed covariance cross-check discrepancy** required by that protocol. It must not be presented as a rigorous quadrature error bar or total numerical uncertainty.

### 2. The limiting piecewise value is not yet established for L1/L2

For L1 and L2, pw8k lies farther from the frozen covariance than pw4k in max-component norm, and pw4k-to-pw8k covariance changes remain about 2e-5 to 3e-5. With only two piecewise resolutions, the statement that the piecewise grid “converges to a slightly different limit” is an inference, not an established result.

The supported statement is:

> The pw4k and pw8k results are mutually close and both propagate to a p_N value extremely close to the frozen-grid result, but the asymptotic piecewise covariance limit has not been extrapolated.

This does not affect the O2b1 source-beating conclusion.

### 3. Blind-first status is procedural, not strong blinding

The script writes the blind JSON before executing the reference-comparison block, which follows the task instruction. However, reference values are present later in the same source file and the blind JSON was not committed in a separate pre-comparison commit. The exercise limits accidental retuning but is not a cryptographically or procedurally strong blinded replication.

### 4. Frozen-reference equality is an execution check

Exact equality of the frozen p_N values with O2b1 is expected because K3 invokes the same frozen covariance and Fock functions. The genuinely independent evidence is the piecewise-grid comparison, not the frozen-reference equality.

## O2b1 conclusion

The O2b1 result can now be stated as:

> The best-ranked family-L candidate provisionally beats the canonical source detector. At nmax=1400 the frozen-grid estimate is p_H approximately 0.07812500 versus approximately 0.10100566 for the source. A piecewise-grid covariance cross-check changes p_N by 1.6e-8 at L1 and 2.8e-7 at SRC. These are observed numerical discrepancies, not the final certified error budget.

The label “best ranked O2b1 candidate” remains required. No optimum claim is authorized.

## Next step

Before continuous local optimization or final O2b2 certification, perform the already-planned small direct-D sensitivity crosses around L1 and L2 at nmax=600. This determines whether the fidelity-selected coordinates are also locally stationary for the actual trace-distance objective and whether a further local direct-D refinement is necessary.
