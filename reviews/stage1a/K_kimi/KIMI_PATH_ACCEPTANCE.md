# Kimi Stage 1A path — final acceptance note

**Date:** 2026-07-12  
**Reviewed branches:**
- `ai/K-stage1a-kimi-independent-audit-v01`
- `ai/K-stage1a-kimi-g1c-v02`
- `ai/K-stage1a-kimi-g1d-qcb-fix-v01`

## Final status

**ACCEPTED WITH CORRECTED NUMERICAL VALUES AND CORRECTED QCB FORMULA**

Kimi's independent audit path is accepted for Stage 1A with the following final values at the sampled sweet-spot configuration `a=34.375`, `s=3`, source detector, using the converged logarithmic `k` grid:

- Fidelity: `F = 0.1922781789`
- Fidelity-derived error interval: `0.0506332731 <= p_H <= 0.2192476789`
- Corrected Gaussian QCB: `Q = 0.3485458992`
- Corrected QCB upper bound: `Q/2 = 0.1742729496`
- Numerically converged truncated-Fock trace-distance estimate at `nmax=1400`: `D = 0.7970594381`
- Corresponding Helstrom-error estimate: `p_H = 0.1014702809`

For the tested phase-zero reweighting family, `cA/cB = 1.10` is the best sampled point and gives:

- `D_nmax800 = 0.8189419822`
- `p_H = 0.0905290089`
- improvement over equal weights: approximately `0.01094`, or `10.8%`

## What is confirmed

- The source-paper formulas and the Zenodo notebook conventions were audited independently.
- Uniform wide-range `k` grids are insufficient; converged nonuniform grids are required.
- Gemini G1b and Kimi G1c agree to approximately 5–6 significant figures on the source covariance pipeline.
- A strictly improving reweighting point exists near `cA/cB = 1.1` in the tested phase-zero family.
- The corrected QCB is consistent with `p_H <= Q/2`.

## Remaining limitations

- `cA/cB = 1.10` is the best sampled point, not a proof of a continuous or global optimum.
- The Fock result is numerically converged but does not yet have a rigorous analytic tail bound.
- Claude's corrected author-response path must still be reviewed against these converged inputs.
- Full Stage 1A closure requires the cross-model synthesis and final decision record.
