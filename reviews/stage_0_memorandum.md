# Stage 0 Memorandum for Internal Review

**Project:** Horizon Information  
**Repository:** private  
**Status:** pre-computation, pre-authorship, pre-publication  
**Source paper:** P. Michalski and A. Dragan, “Detection of quantum entanglement across the event horizon,” *Physical Review A* 114, 012420 (2026), arXiv:2512.24424v2.

## 1. Executive assessment

### Intuition

The source paper identifies a subtle effect: a quantum wave packet concentrated mainly behind a horizon cannot, under the positive-frequency assumptions used in the model, be perfectly confined there. Its small exterior tail may overlap with an exterior detector mode. If that packet was initially entangled with another packet outside the horizon, the exterior measurement can retain cross-correlation terms that are absent in a locally equivalent separable preparation.

This does **not** show that information travels from inside the horizon to the outside. The proposed interpretation is instead that a small part of the relevant global field mode was never perfectly confined behind the horizon.

### Source-paper result

For one massless scalar field in an effectively two-dimensional near-horizon Rindler model, the authors construct:

- an initially entangled two-mode squeezed preparation;
- a product of two thermal states with the same local marginals;
- a single exterior Rindler wave-packet detector;
- two different one-mode Gaussian output states.

They compare the outputs by fidelity and use Fuchs–van de Graaf inequalities to bound the minimum-error discrimination probability. They explicitly state that their selected detector mode is not necessarily optimal.

### Proposed first extension

The first research target is deliberately narrow:

> Determine the best physically admissible exterior detector mode for discriminating the two preparations, and replace fidelity-only estimates with exact or rigorously controlled trace-distance and Helstrom-error calculations.

### Stage 0 recommendation

Proceed to independent replication **only if** reviewers confirm that:

1. the detector optimization is not already solved in the relevant literature;
2. the proposed admissible detector class is physically meaningful;
3. the exterior restriction does not hide access to nonlocal observables;
4. the exact or controlled trace-distance calculation would constitute more than a routine numerical substitution.

No claim about resolving the black-hole information paradox is justified at this stage.

---

## 2. What the source paper actually establishes

### Intuition

Two global states can look identical when only one original subsystem is examined, but differ when a detector couples weakly to both original modes. The horizon makes one of those couplings very small, not necessarily exactly zero.

### Formal structure

Let the prepared Minkowski wave packets be associated with annihilation operators \(\hat a\) and \(\hat b\). The entangled preparation is a two-mode squeezed vacuum,

\[
|\Psi_s\rangle = \exp[s(\hat a^\dagger\hat b^\dagger-\hat a\hat b)]|0\rangle_M,
\]

while the separable comparator is

\[
\rho_{AB}^{\mathrm{sep}}=\rho_A\otimes\rho_B,
\]

where each marginal thermal state has the same number distribution as the corresponding reduced state of \(|\Psi_s\rangle\).

The exterior detector mode \(\psi_R\) defines

\[
\hat d=(\psi_R,\hat\phi),
\]

with overlaps

\[
\alpha=(\psi_R,\phi_A),\quad \alpha'=(\psi_R,\phi_A^*),
\]

\[
\beta=(\psi_R,\phi_B),\quad \beta'=(\psi_R,\phi_B^*).
\]

The one-mode covariance matrices differ only through cross terms involving both the Alice and Bob overlaps. If \(\alpha=\alpha'=0\), the two output states coincide. Any nonzero exterior overlap with Alice’s mode can therefore create nonzero distinguishability for this selected family of states.

### Important qualification

The source paper demonstrates distinguishability for a particular detector construction, wave-packet family, infrared cutoff and stationary near-horizon approximation. It does not establish:

- optimality of the detector;
- a local finite-time measurement implementation;
- recovery of an arbitrary message or quantum state;
- information transfer from behind the horizon;
- scaling sufficient to purify Hawking radiation;
- compatibility with a Page curve in an evaporating black hole.

---

## 3. Proposed research gap

### Intuition

The paper proves that a particular “antenna” detects a difference. It does not determine the best antenna, the exact best achievable decision error, or the physical cost of performing that measurement.

### Gap A — detector-mode optimality

The source detector is built from selected positive- and negative-momentum Rindler components in order to obtain nonzero overlap with both initial packets. The authors explicitly describe this choice as not necessarily optimal.

The proposed optimization problem is

\[
D_{\mathcal C}^{\max}
=
\sup_{\psi_R\in\mathcal C}
\frac12\left\|
\rho_{\mathrm{ent}}(\psi_R)-
\rho_{\mathrm{sep}}(\psi_R)
\right\|_1,
\]

where \(\mathcal C\) is an explicitly defined class of exterior detector modes.

The minimum equal-prior error is

\[
p_{\mathrm{err},\mathcal C}^{\min}
=
\frac{1-D_{\mathcal C}^{\max}}{2}.
\]

The scientific content depends critically on how \(\mathcal C\) is defined. Candidate constraints include:

- unit Klein–Gordon norm;
- positive Rindler frequency;
- support in region I at the algebraic level;
- finite mean detector energy;
- finite bandwidth;
- finite interaction time;
- smooth spectral profile;
- implementability by an extended or Unruh–DeWitt-type detector.

### Gap B — exact or controlled discrimination

The source paper does not compute trace distance. It computes fidelity and then bounds Helstrom error. The first extension should determine whether, for this particular pair of one-mode zero-mean Gaussian states, one can obtain:

1. an analytic trace-distance formula;
2. a convergent numerical Fock-basis calculation with rigorous tail bounds;
3. improved trace-norm bounds specialized to this state family;
4. a comparison between unrestricted Helstrom measurements and experimentally plausible Gaussian measurements.

### Gap C — robustness

The observed effect may depend strongly on:

- the Gaussian packet profile;
- the infrared cutoff;
- symmetric packet placement;
- the squeezing parameter;
- the source detector ansatz;
- the stationary Rindler approximation.

A result is substantially stronger if the optimum persists over a broad parameter region rather than at a finely tuned point.

---

## 4. Preliminary novelty assessment

### Intuition

The relevant literature is divided into two areas that do not automatically solve the combined problem:

1. localized relativistic field detection across Rindler horizons;
2. discrimination and trace-norm bounds for Gaussian quantum states.

The research gap exists only if their intersection has not already been solved.

### Closely related horizon literature

- A. Dragan, J. Doukas and E. Martín-Martínez, “Localized detection of quantum entanglement through the event horizon,” *Phys. Rev. A* 87, 052326 (2013), arXiv:1207.4275. This paper studies localized projective detection and emphasizes mode mismatch and leakage through the horizon.
- A. Dragan, J. Doukas, E. Martín-Martínez and D. E. Bruschi, “Localized projective measurement of a quantum field in non-inertial frames,” *Class. Quantum Grav.* 30, 235006 (2013).
- A. R. Lee and I. Fuentes, “Spatially extended Unruh–DeWitt detectors for relativistic quantum information,” *Phys. Rev. D* 89, 085041 (2014), arXiv:1211.5261. This develops finite spatial detector profiles tailored to Minkowski or Rindler spectra.
- R. Falcone and C. Conti, “Observing single particles beyond the Rindler horizon,” *Phys. Rev. A* 107, L030203 (2023).

These works make detector realizability and mode mismatch central concerns. They may constrain or partially anticipate the proposed optimization.

### Closely related Gaussian discrimination literature

- H. Nha and H. J. Carmichael, “Distinguishing two single-mode Gaussian states by homodyne detection,” *Phys. Rev. A* 71, 032336 (2005).
- C. Weedbrook et al., “Gaussian quantum information,” *Rev. Mod. Phys.* 84, 621 (2012).
- F. A. Mele et al., “Learning quantum states of continuous-variable systems,” arXiv:2405.01431 and related published work on trace-norm estimates for Gaussian states.
- A. S. Holevo, “On estimates of trace-norm distance between quantum Gaussian states,” arXiv:2408.11400.

The preliminary search indicates that general exact trace-distance formulas for arbitrary mixed Gaussian states are not standard; current literature often derives bounds. This supports the relevance of a controlled numerical or specialized analytic calculation, but does not yet establish novelty for the precise covariance-matrix pair in the source paper.

### Current novelty status

**Unresolved.** The combination “optimize the exterior mode and compute exact/controlled Helstrom discrimination for the specific horizon-generated state pair” appears plausible as a new problem, but this must be confirmed by specialists and a systematic citation search.

---

## 5. Proposed mathematical programme for Paper 1

### Intuition

The strongest first paper should answer one coherent question: how much better can an optimal exterior measurement perform than the hand-constructed detector used in the source paper?

### Work package 1 — independent reconstruction

Reconstruct from first principles:

- Minkowski packet definitions;
- Rindler–Minkowski transformation coefficients;
- packet normalizations;
- \(\alpha,\alpha',\beta,\beta'\);
- Unruh occupation contribution;
- both output covariance matrices;
- fidelity and published error bounds.

Required controls:

- \(s=0\);
- zero-acceleration limit;
- large-acceleration limit;
- vanishing Alice overlap;
- covariance-matrix uncertainty condition;
- convergence in all numerical integrations and cutoffs.

### Work package 2 — exact or controlled trace norm

For each covariance matrix, construct the corresponding density operator in a truncated Fock basis. Compute

\[
\Delta\rho=\rho_{\mathrm{ent}}-\rho_{\mathrm{sep}},
\qquad
D=\frac12\operatorname{Tr}|\Delta\rho|.
\]

The truncation \(n\le n_{\max}\) is acceptable only with an explicit upper bound on the discarded probability mass. The result must include convergence plots and certified numerical uncertainty.

Alternative route: exploit special structure if both states can be reduced by a common Gaussian unitary to a simpler pair, for example squeezed thermal states with related principal axes.

### Work package 3 — optimize the mode

Parameterize the exterior mode either:

1. in a finite spectral basis;
2. by coefficients multiplying the projected Alice and Bob components;
3. through a variational Euler–Lagrange formulation;
4. as a generalized eigenvalue or matched-filter problem after linearization in the small Alice-tail regime.

A useful perturbative target is to derive the leading distinguishability for small exterior Alice overlap,

\[
\alpha,\alpha'=O(\varepsilon),
\]

and identify the detector profile maximizing the leading coefficient after accounting for Unruh noise.

### Work package 4 — compare measurement classes

Compare:

- unrestricted Helstrom measurement;
- Gaussian POVMs;
- homodyne detection at optimized quadrature angle;
- heterodyne detection;
- photon counting or another non-Gaussian receiver if numerically justified.

This distinguishes mathematical accessibility from realistic measurement accessibility.

---

## 6. Principal scientific risks

### Risk 1 — the proposed observable is too nonlocal

A region-I mode may still be extended over an arbitrarily large exterior region and require unlimited measurement time. If so, the ideal discrimination result may not describe an operational observer.

**Mitigation:** define two nested detector classes: an ideal exterior-mode class and a finite local detector class. Do not conflate their optima.

### Risk 2 — exact trace distance is computationally prohibitive

Highly squeezed states require large Fock cutoffs, and matrix truncation may produce misleading convergence.

**Mitigation:** use energy-dependent tail bounds, adaptive cutoffs, arbitrary precision where needed and comparison with independent trace-norm inequalities.

### Risk 3 — optimization reproduces a trivial matched mode

The optimal detector might simply converge to an already obvious projection of the covariance difference and add little conceptual value.

**Mitigation:** require either a theorem, a substantial quantitative improvement, or a physically constrained optimum that differs from the ideal mathematical one.

### Risk 4 — the effect is an artefact of the packet prescription

The initial packet profiles are treated as given after collapse, while actual propagation is neglected.

**Mitigation:** keep Paper 1 explicitly within the stationary Rindler model. Treat dynamical collapse as a separate programme, not as an implied conclusion.

### Risk 5 — overinterpretation as information recovery

Distinguishing two known preparations is not equivalent to decoding an arbitrary message and does not demonstrate restoration of unitarity.

**Mitigation:** prohibit “information paradox solved,” “information escapes,” and equivalent formulations unless later capacity and dynamical results justify them.

---

## 7. Questions requiring reviewer decisions

### Reviewer A — QFT in curved spacetime / relativistic quantum information

1. Is a detector mode built entirely from positive-frequency region-I Rindler modes an adequate definition of exterior accessibility for this purpose?
2. What additional locality or compact-switching restrictions are physically indispensable?
3. Does optimizing over region-I modes risk exploiting an unphysical global observable?
4. Are the source packet placement and neglect of propagation internally consistent enough for a first extension?
5. Which earlier work most directly threatens the novelty of detector optimization?

### Reviewer B — continuous-variable quantum information

1. Is the precise pair of zero-mean one-mode Gaussian states likely to admit a closed trace-distance formula?
2. What is the best rigorous method for Fock-space truncation and error certification?
3. Is unrestricted Helstrom discrimination a useful target if the optimal POVM is not physically implementable?
4. Which constrained measurement class should be analyzed first?
5. Are there known results that reduce mode optimization to covariance-matrix or quantum-Fisher-information optimization?

### Reviewer C — numerical analysis, optional

1. Are the nested Fourier/Bogoliubov integrals numerically stable under the infrared cutoff?
2. Which quadrature and precision strategy should be adopted?
3. How should errors from integration, basis truncation and optimization be propagated to the final Helstrom bound?

---

## 8. Decision rule after Stage 0

Proceed to replication if all of the following hold:

- no reviewer identifies a fatal causal or algebraic flaw;
- novelty remains plausible after literature review;
- a finite and testable detector class can be defined;
- trace-distance computation has a controlled numerical route;
- at least one qualified physicist agrees to inspect the formal derivations during the project.

Reformulate if the ideal detector problem is known but finite-time local detection remains open.

Stop this direction if the exterior-state difference relies on an observable inaccessible to any exterior algebra or if the proposed optimum is already a direct corollary of established results with no nontrivial physical consequence.

---

## 9. Requested review output

Reviewers should return:

1. a recommendation: proceed / reformulate / stop;
2. a list of fatal and nonfatal objections;
3. missing primary references;
4. corrections to terminology and formalism;
5. a proposed minimal publishable result;
6. an assessment of whether they would review the replication or join as a contributor.

The review is exploratory and confidential. No authorship commitment is implied by reviewing this memorandum.
