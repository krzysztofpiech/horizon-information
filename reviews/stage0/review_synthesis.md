# Stage 0 review synthesis

## Decision

**Proceed after reformulation.** No reviewer identified a fatal physical or mathematical objection. The Stage 0 gate is passed conditionally, not finally.

## Consensus

1. The source-paper effect concerns correlations already present in the prepared global state; it does not describe signalling from behind a horizon.
2. A positive-Rindler-frequency region-I mode is an admissible ideal exterior observable, but it is not automatically a finite, local laboratory measurement.
3. Paper 1 must distinguish the full exterior trace distance from one-mode and restricted-measurement quantities:

   \[
   D_{\mathrm{ext}}\ge D_{k\text{-mode}}\ge D_{1\text{-mode}}(\mathcal C)\ge D_{\mathrm{restricted}}.
   \]

4. The first target is the one-mode problem in a named detector class, not the full black-hole information problem.
5. Fidelity bounds are insufficient as a final quantitative answer. Quantum Chernoff bounds and certified trace-distance/Helstrom calculations should be attempted.
6. The source detector is **not proved optimal**; it is not proved suboptimal either. The project must test the equal-weight ansatz.
7. The likely perturbative structure is a noise-weighted matched-filter/generalized-eigenvalue problem. This is a conjectured theorem until derived.
8. Claims about Page curves, black-hole entropy scaling, information escape or resolution of the information paradox remain prohibited.

## Required reformulation before large computation

- Define `C_alg`: algebraically admissible region-I one-mode detectors, with unit KG norm, positive Rindler frequency, region-I membership and a coercive energy/cutoff condition.
- Define `C_op`: finite-duration, finite-bandwidth detector interactions with smooth switching and a local/extended UDW-type implementation.
- State explicitly that Paper 1 initially optimizes `D_1-mode(C_alg)`.
- Audit Dragan–Doukas–Martín-Martínez (2013), partner-mode literature and thermal-vs-squeezed-thermal discrimination literature.
- Compute Gaussian fidelity and quantum Chernoff bounds before Fock-space diagonalization.
- Attempt the Williamson-plus-rotation normal form, without assuming that it gives simultaneous diagonalization of both density operators.
- Derive or refute the small-tail scaling and the finite-span/matched-filter conjecture before large numerical optimization.
- Require cutoff scans and certified truncation bounds.

## Corrections to reviewer statements

### G / Gemini

The demand for a detector mode that is both strictly compactly supported and purely positive frequency is generally incompatible with the localization obstruction central to the source paper. Compact support belongs to the spacetime coupling/switching of the operational detector, not necessarily to the ideal positive-frequency mode.

The phrase “exact Gaussian Helstrom limit” is not accepted as a known covariance-only formula for arbitrary mixed Gaussian pairs. Exact fidelity, trace-distance bounds, Chernoff bounds and certified Fock-space numerics are distinct objects.

### K / Kimi

A Williamson transform plus rotation places the pair in a thermal-versus-squeezed-thermal normal form. It does not by itself prove common diagonalization of the two density operators or a closed trace-distance formula.

### C / Claude

The claims `D=Theta(epsilon)` and reduction to a generalized eigenvalue problem are strong working hypotheses, not yet verified results. Their coefficients and possible symmetry cancellations must be derived explicitly.

## Minimal defensible Paper 1

A coherent paper should contain at least two of:

1. a perturbative optimal-mode theorem in a precisely defined class;
2. certified single-copy Helstrom error for the source and optimized detector;
3. a nontrivial quantitative improvement over the equal-weight source detector, or a proof that it is optimal in the tested class;
4. a comparison with homodyne, heterodyne or photon-counting receivers;
5. a robustness/cutoff analysis demonstrating that the optimum is not an IR or horizon-boundary artifact.

A numerical trace-distance value alone is unlikely to be sufficient.
