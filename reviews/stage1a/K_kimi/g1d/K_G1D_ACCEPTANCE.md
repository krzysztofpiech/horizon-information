# Kimi G1d acceptance

**Status:** ACCEPTED  
**Date:** 2026-07-12

The G1d addendum correctly restores the missing leading factor `2` in the Gaussian quantum Chernoff bound formula.

Verified corrected values at `a=34.375`, `s=3`, source detector:

- `Q = 0.3485458992`
- `Q/2 = 0.1742729496`
- `t_opt = 0.215557`
- `p_Helstrom = 0.1014702809`

The inequality `p_Helstrom <= Q/2` is restored. Fidelity, Fuchs–van de Graaf bounds, truncated-Fock trace-distance estimate, and the sampled reweighting result are unaffected by this correction.

The Kimi Stage 1A path is therefore accepted with the final status:

`G1C CONFIRMED AFTER QCB CORRECTION`

Remaining limitations:

- the Fock result is numerically converged but does not yet have a rigorous analytic tail bound;
- `cA/cB = 1.10` is the best sampled phase-zero point, not a proof of a continuous or global optimum;
- Claude's corrected path still requires comparison against the converged Gemini/Kimi inputs before Stage 1A closure.
