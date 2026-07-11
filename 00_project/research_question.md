# Stage 0 Research Question

## Intuition

A quantum wave packet cannot generally be localized with perfectly sharp spatial support while retaining the physical frequency conditions used in relativistic quantum field theory. A mode concentrated mainly behind a horizon may therefore have a small exterior tail. The source paper argues that this exterior component can leave an operational trace of correlations with another exterior mode.

The central distinction for this project is between four progressively stronger statements:

1. an exterior trace is mathematically non-zero;
2. the trace is distinguishable by an ideal measurement;
3. the trace is measurable by a finite, local and energy-constrained detector;
4. the accessible information is large enough to matter for black-hole information loss.

The source paper primarily supports the first statement for a particular model and provides evidence relevant to the second. The project must not assume statements 3 or 4.

## Primary research question

What is the maximum operational distinguishability between an entangled preparation and a locally equivalent separable preparation that can be achieved by a physically constrained detector operating entirely outside a horizon?

## Initial formalization

For two exterior reduced states, define

\[
D_{\mathrm{ext}}=\frac12\left\|\rho_{\mathrm{ent}}^{\mathrm{ext}}-\rho_{\mathrm{sep}}^{\mathrm{ext}}\right\|_1,
\]

and the equal-prior Helstrom error

\[
p_{\mathrm{err}}^{\min}=\frac{1-D_{\mathrm{ext}}}{2}.
\]

The operational problem is to maximize distinguishability over an explicitly defined set of detector modes and measurements subject to constraints on locality, energy, bandwidth and interaction time.

## First publishable target

Determine whether the detector construction in arXiv:2512.24424 is optimal within a clearly stated detector class, and replace fidelity-only bounds with an exact or rigorously controlled estimate of trace distance and Helstrom error.

## Falsification conditions

The first project direction should be abandoned or reformulated if any of the following is established:

- the proposed optimization problem is already solved in the relevant literature;
- the exterior observable implicitly uses non-local access incompatible with the stated operational setting;
- the apparent signal vanishes under physically necessary frequency, localization or normalization constraints;
- exact discrimination adds no meaningful result beyond known Gaussian-state formulas;
- numerical stability cannot be established under controlled cutoffs.

## Stage 0 review questions

1. Is the exterior algebra of observables formulated correctly?
2. Does the proposed detector class preserve causality and the relevant Klein–Gordon normalization?
3. Is the distinction between correlation detection and information transmission stated correctly?
4. Is exact state discrimination for this state family already available?
5. What is the minimal physically meaningful set of detector constraints?
