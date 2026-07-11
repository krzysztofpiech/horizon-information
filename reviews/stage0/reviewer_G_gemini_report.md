# Stage 0 Internal Review — Reviewer G (Gemini AI Studio)

## Provenance

- Reviewer ID: G
- Model/provider: Gemini AI Studio; exact model not recorded
- Source: supplied separately by the project lead
- Full source-paper access: report states “assumed context”; not independently confirmed
- Status: archived verbatim below, apart from this provenance header

---

## Reviewer expertise

- Primary field: Relativistic Quantum Information (RQI) & Algebraic Quantum Field Theory (AQFT)
- Relevant methods: Bogoliubov transformations, Gaussian state discrimination, local Unruh-DeWitt detector modeling, Helstrom limits
- Conflicts of interest: None declared. External independent reviewer.

## Materials reviewed

- [x] `README.md`
- [x] `00_project/research_question.md`
- [x] `00_project/roadmap.md`
- [x] `00_project/assumptions_register.md`
- [x] `00_project/claims_register.md`
- [x] Source paper arXiv:2512.24424 (assumed context)

## Review questions

### 1. Physical validity

Is the proposed restriction to exterior observables physically and algebraically coherent? Identify any hidden non-local access, coordinate dependence or causal inconsistency.

**Review & Analysis:**

Yes, the restriction to exterior observables is algebraically coherent in the framework of Algebraic Quantum Field Theory (AQFT). The exterior domain of a stationary black hole (or the right Rindler wedge) possesses a well-defined local algebra of observables $\mathcal{A}_{\mathrm{ext}}$ which forms a Von Neumann algebra (specifically a Type $\mathrm{III}_1$ factor).

However, there are critical physical risks that must be addressed to ensure validity:

1. **Locality of Mode Selection:** Idealized wave packets or modes (such as monochromatic modes) possess infinite spatial tails. If the selected exterior detector mode has a tail that mathematically leaks across the horizon into the interior, any measurement of this mode implicitly accesses interior degrees of freedom. This would constitute a hidden, non-local access, rendering the distinguishability result physically trivial or causally inconsistent. To prevent this, the detector's spatial wave packets must have **strictly compact spatial support** entirely contained within the exterior region.

2. **Coordinate Singularities:** Near the horizon ($r \to r_s$), Schwarzschild or Rindler coordinates exhibit coordinate singularities. Calculations of overlaps and Bogoliubov coefficients must be verified in coordinate-invariant ways or using well-behaved coordinate systems (such as Kruskal-Szekeres coordinates) to confirm that the non-zero exterior trace is a physical reality and not a coordinate artifact.

3. **No-Signalling Integrity:** The non-zero distinguishability $D_{\mathrm{ext}} > 0$ between an entangled and a separable state does not violate the no-signalling principle. The correlation is established globally in the initial state preparation, not by active superluminal signaling from behind the horizon. This distinction must be maintained with high conceptual clarity in all project documentation to avoid causal overclaims.

### 2. Mathematical formulation

Is trace-distance optimization over detector modes the correct formulation? Which constraints and function spaces are required?

**Review & Analysis:**

Yes, trace distance (representing the Helstrom-Holevo limit) is the mathematically correct and operationally meaningful formulation for binary state discrimination. Under equal priors, the minimum decision error is strictly bounded by:

$$p_{\mathrm{err}}^{\min} = \frac{1 - D_{\mathrm{ext}}}{2}$$

where $D_{\mathrm{ext}} = \frac{1}{2} \|\rho_{\mathrm{ent}}^{\mathrm{ext}} - \rho_{\mathrm{sep}}^{\mathrm{ext}}\|_1$.

However, optimizing over an unconstrained set of detector modes will lead to unphysical, highly singular, or non-local mathematical optima. To make the optimization problem mathematically robust and physically sound, the variational class of detector modes must be restricted using the following constraints:

1. **Energy Constraint:** The mode must have finite average energy under the stress-energy tensor $T_{\mu\nu}$.
2. **Bandwidth Limits:** A physical frequency support constraint (band-limit) is required to prevent the optimization from exploiting arbitrarily high-frequency excitations.
3. **Locality Support:** The spatial mode profile must have compact exterior support, combined with a smooth, finite-duration temporal switching envelope.
4. **Klein-Gordon Normalization:** The modes must satisfy the standard Klein-Gordon inner product normalization $(u_i, u_j)_{\mathrm{KG}} = \delta_{ij}$.

### 3. Novelty

Is exact discrimination or detector-mode optimization for this state family already known? Provide references, including negative or closely related results.

**Review & Analysis:**

The general topic of entanglement and correlation detection outside horizons has been widely discussed (e.g., in the "entanglement harvesting" literature by Reznik, Pozas-Kerstjens, and Martín-Martínez). However, almost all existing works rely on **fidelity-based bounds** (such as Uhlmann's fidelity or Bures distance) because exact trace-distance calculations for non-Gaussian states or truncated Fock spaces are extremely difficult.

If this project successfully implements:

1. An **exact or rigorously bounded trace-distance calculation** for this state family under Fock-space truncation,
2. A **formal variational optimization of the detector mode** in the presence of Unruh thermal noise,

this will represent a **genuine and highly valuable novelty** in Relativistic Quantum Information (RQI). The source paper arXiv:2512.24424 demonstrates a specific, non-optimal detector configuration; proving suboptimality and finding the true localized mathematical optimum is an open problem.

### 4. Operational meaning

Does the proposed measurement correspond to an ideal global-mode observable, a realizable local detector, or neither? State the minimum modifications needed for physical interpretation.

**Review & Analysis:**

The current simulation and the source paper's setup rely on an idealized, spatially extended mode detector. This is a mathematical abstraction (a global-mode observable) rather than a local physical detector. It implies a measurement that requires coordinated global action across space, which is not realizable in a local laboratory.

To establish true operational meaning, the project must implement the transition proposed in **Stage 6**:

1. **Local Unruh-DeWitt (UDW) Model:** Transition to a localized, finite-time two-level quantum system (such as an atom or quantum dot) moving along a specific exterior worldline (e.g., stationary at $r = \mathrm{const}$).
2. **Smooth Switching Envelope:** Replace sharp temporal cutoffs with a smooth switching function $\chi(t) \in C_c^\infty(\mathbb{R})$ to prevent unphysical high-frequency "switching noise."
3. **Energy Gap ($E$):** The detector must have a physical energy gap $E > 0$, which acts as a physical parameter preventing infinite thermal excitation.

### 5. Numerical feasibility

Can the proposed trace-distance calculation and Fock-space truncation be performed with controlled error? Identify likely instabilities.

**Review & Analysis:**

Yes, the calculation is numerically feasible, but it is highly sensitive to several critical instabilities:

1. **Truncation Error Bounds:** Because the calculations are performed in a truncated Fock space up to $N_{\max}$, the project MUST derive analytical tail bounds to prove convergence and quantify the truncation error.
2. **Squeezing Instability:** Squeezed states have slow-decaying photon number distributions. If the squeezing parameter $r_{\mathrm{sq}}$ is high (e.g., $r_{\mathrm{sq}} > 1.2$), a low truncation limit (like $N_{\max} = 4$) will severely truncate the tail, leading to false trace normalization and unreliable trace-distance estimates.
3. **Horizon Divergence:** As $r \to 1.0$, the local Unruh temperature $T \to \infty$ and thermal occupation $n_{\mathrm{th}} \to \infty$. In this region, Fock-space truncation fails completely because the state occupies arbitrarily high particle states. The simulation must restrict its calculations to $r$ values where $n_{\mathrm{th}}$ is reasonably bounded, or use Gaussian covariance-matrix formulas (which do not require Fock truncation) for this limit.

### 6. Scope discipline

Which claims are justified, which are overstated, and which should be prohibited at this stage?

**Review & Analysis:**

- **Fully Justified for Stage Exploration:**
  - **C-001 (Non-zero exterior distinguishability):** Valid under the audited source model.
  - **C-002 (Suboptimality of the source detector):** Highly plausible and serves as excellent research motivation.
  - **C-003 (Exact trace distance improves on fidelity bounds):** A strong, testable, and productive scientific hypothesis.

- **Speculative / Strictly Prohibited from Early Drafts:**
  - **C-007 (Scaling with black-hole entropy):** High risk of "tech-larping" or "AI-slop." This claim is highly speculative and must be prohibited from abstracts, introductions, and conclusions until rigorous capacity theorems are established in late stages.
  - **C-008 (Resolving the information paradox):** Extreme overclaim. This mechanism concerns local correlation accessibility, which is a kinematic effect, and is far from demonstrating a dynamical resolution of the unitary evaporation paradox. This claim must be completely banned from early publication materials.

**The Smallest Self-Contained Result of Standalone Value:**

A rigorous demonstration that the detector construction in arXiv:2512.24424 is suboptimal, accompanied by an exact, numerically controlled Helstrom-error profile for a localized, energy-constrained class of wave packets outside the horizon. This would easily form a high-quality, standalone letter-grade publication (e.g., Physical Review D) without requiring any speculative claims about black-hole evaporation.

---

## Recommendation

- [x] Proceed only after specified reformulation.

---

## Required changes

1. **Strict Support Enforcement:** Formulate the detector wave packets with an explicit mathematical guarantee of strictly compact spatial support entirely outside the event horizon ($r > r_s$), preventing any non-local leakage of interior information.
2. **Derive Truncation Error Bounds:** Derive and publish explicit analytical upper bounds on the systematic error introduced by Fock-space truncation at $N_{\max}$ as a function of squeezing $r_{\mathrm{sq}}$ and local temperature $T$.
3. **Smooth Switching Profiles:** Replace any sharp temporal switching functions in the detector model with smooth, infinitely differentiable envelopes ($\chi(t)$) to eliminate unphysical high-frequency coordinate noise.

## Optional extensions

1. **Compare with Gaussian Helstrom Bounds:** For Gaussian approximations of the states, compare the Fock-truncated trace distance directly with the exact Gaussian Helstrom limit to validate the truncation's accuracy.
2. **Model Detector Drift:** Calculate the effect of a small spatial drift or proper acceleration decay on the distinguishability profile as the detector hovers near the horizon.

## Confidential reviewer notes

The scientific core of this project is excellent. The danger is purely rhetorical: if the authors frame this as "resolving the black hole information paradox," the manuscript will be desk-rejected by high-impact journals for overclaiming. If they frame it as "a rigorous operational optimization of quantum information accessibility in RQI," it is a highly solid, publishable, and novel mathematical physics contribution.
