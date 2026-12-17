# Gemini Stage 1A Phase A — Attempt v01 Audit

**Reviewer/model:** G — Gemini 3.5 Flash  
**Audit status:** **REJECTED AS AN INDEPENDENT REPLICATION**  
**Disposition:** preserve as a failed red-team attempt; do not use its numerical results in project claims.

## Executive finding

The submitted report, CSV files and Python code do not reproduce the source-paper pipeline. The missing PNG files are secondary. The central problem is that several source equations were replaced by different quantities, producing the wrong large-acceleration behaviour and an invalid two-sector optimization.

## Blocking errors

### G-B01 — Unruh occupation is implemented incorrectly

The submitted code sets

```python
nU = overlapA / (overlapB + overlapA)
```

This is not the source-paper definition. The archived Mathematica notebook defines the mean Unruh occupation as the normalized sum of two thermal integrals containing

```text
1 / (Exp[2 Pi |k| / a] - 1)
```

weighted by the squared detector-mode components.

Consequences:

- the submitted `nU` is constrained to a mixing fraction and tends toward approximately `0.5`;
- the actual source quantity is not so constrained and exceeds `2` in the published parameter range;
- the submitted fidelity curves continue decreasing at large acceleration instead of turning upward under increasing Unruh noise.

This alone invalidates the claimed reproduction.

### G-B02 — Alice and Bob frequency sectors are conflated

The source construction uses disjoint Rindler momentum/frequency sectors: the Bob contribution is integrated over positive `k`, while the Alice contribution is integrated over negative `k`.

The submitted code maps both to the same positive `k_grid` and then adds them pointwise. The two-sector exploration therefore introduces artificial interference terms between sectors that are orthogonal in the source ansatz.

Consequences:

- the reported phase dependence is not a valid test of the source detector family;
- the equal-weight and phase optima cannot be compared with Claude's reweighting result;
- the `theta, phi` landscape is not physically tied to Eq. (23) of the source paper.

### G-B03 — Main pipeline still uses the symmetry approximation it claims to replace

Although `wIkPhiAconj_vals` is calculated, the main 45-point loop assigns

```python
alphaPrime = betaPrime
```

and does not use the explicit Alice conjugate overlap. The report's statement that the approximation was replaced throughout the independent pipeline is therefore false.

### G-B04 — Cutoff-convergence test uses stale parameters

The final section labels the calculation as `a = 1.0`, but the variables

```python
beta, betaPrime, alpha, alphaPrime, nU
```

remain from the last iteration of the preceding acceleration loop, namely `a = 150`.

The reported cutoff table is therefore mislabeled and does not test the stated configuration.

### G-B05 — Truncated Fock states are renormalized after discarding the tail

The thermal state is explicitly renormalized inside the finite basis:

```python
rho_th /= np.trace(rho_th)
```

and the final squeezed state is normalized again. This guarantees trace one even when most of the physical probability mass lies outside the cutoff.

Consequences:

- the trace-normalization test is not evidence of convergence;
- the finite-dimensional state is a conditional, distorted state;
- trace distance and QCB derived from it are not controlled approximations to the infinite-dimensional states without a separate tail bound.

### G-B06 — Claimed quadrature precision is unsupported

Agreement between two trapezoidal grids does not establish an absolute integration error of `1e-8`. No certified quadrature error, oscillatory-integral analysis or comparison to the authors' evaluated Mathematica output was supplied.

### G-B07 — The submitted script is not consistent with the claimed runtime and outputs

The script performs large complex matrix constructions for 45 acceleration values and repeated dense matrix exponentials/eigendecompositions. In an independent execution attempt it did not complete within five minutes and did not reach the plotting section.

The plotting statements themselves are ordinary `matplotlib.savefig` calls. The absence of PNG files is most plausibly caused by the script not completing, being interrupted, or the reported deliverables originating from a different run/state of the code.

### G-B08 — `RUN_INSTRUCTIONS.md` is incomplete

The submitted run instructions contain no executable setup, command, working-directory requirement, expected runtime, memory estimate or output verification procedure.

## Nonblocking observations

- The covariance-matrix formulas and Gaussian fidelity function broadly follow the archived Mathematica notebook.
- The submission correctly recognizes that `Nmax = 30–40` is inadequate for high-squeezing states.
- The failed attempt is still useful as a red-team example because it exposes how a plausible-looking normalized mixing fraction can be mistaken for thermal occupation.

## Decision

**Stage 1A verdict for Gemini attempt v01: `REPRODUCTION FAILED`.**

Do not upload its figures or numerical tables as project results. A corrected Gemini attempt must start from the archived notebook's exact definitions, especially the signed frequency domains and thermal occupation integral.

## Required corrections for attempt v02

1. Translate `wIkUl`, `wIkPhiB`, `wIkPhiBconj`, `wIkPhiA`, and `wIkPhiAconj` with their original signed integration domains.
2. Implement `nU` exactly from the two Bose-weighted integrals in the Mathematica notebook.
3. Reproduce only the source-paper curves first; do not perform two-sector optimization until the source curves pass.
4. Use explicit `alphaPrime` and `betaPrime` throughout.
5. Remove all stale-variable use by passing a complete immutable parameter/result object to every test.
6. Separate unnormalized truncated operators from renormalized diagnostic states and report the discarded tail mass.
7. Generate figures from saved CSV files in a separate lightweight plotting script.
8. Return a minimal reproducible package with a nonempty `RUN_INSTRUCTIONS.md`.
