# Stage 0 Internal Review — Reviewer 1 Report

**Project:** Horizon Information  
**Source paper:** P. Michalski & A. Dragan, *Phys. Rev. A* 114, 012420 (2026), arXiv:2512.24424v2  
**Date of review:** 2026-07-12  
**Reviewer role:** independent Stage 0 assessor  
**Confidentiality:** private repository; not for circulation outside the agreed review group.

---

## Reviewer expertise

- **Primary field:** quantum optics, continuous-variable quantum information, quantum detection theory
- **Relevant methods:** Gaussian-state discrimination, trace-distance bounds, Helstrom error, quantum receiver optimization
- **Conflicts of interest:** none

---

## Materials reviewed

- [x] `README.md`
- [x] `reviews/stage_0_memorandum.md`
- [x] `reviews/REVIEWER_1_INSTRUCTIONS.md`
- [x] `01_source_paper/paper_map.md`
- [x] `00_project/preliminary_literature_matrix.md`
- [x] `00_project/research_question.md`
- [x] `00_project/assumptions_register.md`
- [x] `00_project/claims_register.md`
- [x] Source paper: arXiv:2512.24424v2 (read in full)

---

## Review questions — detailed answers

### 1. Physical validity of the exterior detector class

**Is the proposed restriction to exterior observables physically and algebraically coherent?**

Yes, with an important distinction that must be sharpened before any computation begins.

The detector mode defined by a single positive-frequency region-I Rindler wave packet is mathematically well-defined as an element of the exterior observable algebra. However, it is **not** a local measurement in the operational sense. A Rindler wave packet has noncompact support on the spacelike hyperboloid of region I and extends over all space at fixed Rindler time. It therefore represents an idealized *global* exterior mode, not a finite-time, finite-size detector.

**This is the central physical tension of the proposal.** The memorandum acknowledges it as Risk 1, but the research programme does not yet resolve it into a computable hierarchy. I strongly recommend defining **two nested detector classes** explicitly and computing their optima separately:

1. **Class C_ideal:** single-particle excitations of the region-I algebra, with constraints only on Klein–Gordon norm, positive Rindler frequency, and finite mean energy/bandwidth. This is the mathematical optimization target.
2. **Class C_local:** modes implementable by a Unruh–DeWitt or Lee–Fuentes-type detector with compact switching function, finite interaction time, and finite spatial profile. This is the operational target.

The scientific value of the project depends on whether the optima in C_ideal and C_local differ materially. If they coincide (or are close), the result is stronger. If they differ drastically, the ideal-mode optimization may be physically misleading.

**Hidden nonlocality assessment:**
Optimizing over region-I modes does *not* grant access to region-II observables or violate causality in the algebraic sense. The danger is more subtle: an optimal ψ_R could require arbitrarily large spatial extent or arbitrarily long measurement time, making the ideal-mode optimum operationally unattainable. This is a **remediable weakness**, not a fatal flaw, provided the two-class hierarchy is adopted.

**Indispensable constraints:**
The following are physically indispensable and should appear in every optimization:
- Klein–Gordon unit norm (mathematical necessity);
- positive Rindler frequency (exterior algebra membership);
- finite mean detector energy ⟨n̂_U⟩ (prevents divergence);
- compact or exponentially localizable switching (operationally necessary).

The following are desirable but can be treated parametrically:
- finite bandwidth;
- smooth spectral profile;
- implementability by UDW detector.

---

### 2. Mathematical formulation

**Is trace-distance optimization over detector modes the correct formulation?**

Yes. For equal priors, the Helstrom error is p_err = (1 − D)/2, where D is the trace distance. Maximizing D over the detector class is the correct decision-theoretic formulation. The expression

D_C^{max} = sup_{ψ_R ∈ C} (1/2) ||ρ_ent(ψ_R) − ρ_sep(ψ_R)||_1

is well-defined provided C is a subset of the unit sphere in the one-particle Hilbert space of region I.

**Is the detector class too broad, too narrow, or ill-defined?**

Currently **ill-defined** in one respect: the memorandum lists candidate constraints but does not commit to a specific set or ordering. This is acceptable for Stage 0, but the first computational step must fix C. I recommend starting with C_ideal (unit norm, positive frequency, finite mean energy) because it is mathematically clean, and then progressively tightening to C_local.

**Obvious reduction to a known problem?**

For small exterior Alice overlap (α, α′ = O(ε)), the trace distance can be expanded perturbatively. To leading order, the distinguishability is proportional to a quadratic form in the overlap vector (α, α′, β, β′) weighted by the inverse covariance. After linearization, the mode optimization **does** reduce to a generalized eigenvalue problem or matched-filter problem: find ψ_R that maximizes a signal-to-noise ratio defined by the covariance difference.

This perturbative reduction is known in the Gaussian discrimination literature (see Missing Literature below). The nontrivial content lies in the **nonlinear** regime and in whether the optimal mode under physical constraints differs from the perturbative optimum.

---

### 3. Novelty

**Has this precise optimization already been solved?**

Not to my knowledge, but the **Dragan–Doukas–Martín-Martínez 2013** works (L-002, L-003 in the literature matrix) come closest and must be audited with extreme care. Those papers studied localized projective detection through a Rindler horizon, analyzed mode mismatch, and discussed optimal mode choices for entanglement detection. The key difference is that they focused on entanglement extraction (witnessing) rather than binary hypothesis testing with a separable comparator, and they did not frame the problem as trace-distance optimization over detector modes.

Whether this distinction is sufficient for novelty is **borderline** and depends on:
- whether the 2013 optimization choices (mode shape, frequency profile) already include the ansatz of Michalski & Dragan;
- whether the perturbative matched-filter limit was already derived in those works.

**Primary missing references:**

The literature matrix is a good start but omits several directly relevant areas:

| Missing area | Suggested references | Relevance |
|---|---|---|
| Optimal quantum receivers for Gaussian hypothesis testing | R. S. Kennedy (1973); S. Dolinar (1973); more recently M. Takeoka & M. Sasaki reviews | Benchmark for non-Gaussian receiver performance vs. Helstrom bound |
| Quantum Fisher information (QFI) for mode parameters | S. L. Braunstein & C. M. Caves (1994); M. G. A. Paris (2009) | Mode optimization may be rephrased as QFI maximization; known results could constrain or accelerate the optimization |
| Gaussian state fidelity and trace-distance formulas | J. Twamley (2008); M. M. Wolf, G. Giedke & J. I. Cirac (2006) | May contain closed or semi-closed expressions applicable to the specific covariance pair |
| No-go theorems for localization in RQFT | J. J. Bisognano & E. H. Wichmann (1976); G. L. Sewell (1982); R. Brunetti, D. Guido & R. Longo (2002) | These set fundamental limits on what positive-frequency localized observables can achieve; may constrain C_local or invalidate certain detector ansätze |
| Optimal mode decomposition for field discrimination | J. Schliemann et al. (machine-learning approaches to CV state discrimination, 2023–2025) | Modern variational methods could provide a numerical route to mode optimization |

**Does the 2013 localized-detection literature already imply the main proposed result?**

Probably not directly, but it may imply the **perturbative** result. If Dragan et al. (2013) already optimized a localized mode for maximum entanglement detection through a horizon, and if their optimal mode coincides with the perturbative trace-distance maximizer, then the linear-regime result would not be new. The nonlinear (finite-α) optimization and the exact trace-distance calculation would still add value.

**Recommendation:** before proceeding, the project must complete a systematic comparison of the 2013 detector ansatz with the Michalski–Dragan detector, equation by equation. If the 2013 optimization subsumes the source paper's construction, the project scope must narrow to the finite-α nonlinear regime or to exact trace distance.

---

### 4. Operational meaning

**Does the proposed measurement correspond to an ideal global-mode observable, a realizable local detector, or neither?**

As noted above, it corresponds to an **ideal global-mode observable** within region I. It does not yet correspond to a realizable local detector. The minimum modifications needed are:

1. Replace the single Rindler wave packet with a switching function convolved with the field (UDW detector);
2. Impose finite interaction time and spatial profile;
3. Accept that the optimal POVM for Helstrom discrimination may not be Gaussian and may require nonclassical resources (e.g., photon counting, Dolinar receiver, or conditional dynamics).

The memorandum correctly identifies this gap in Gap B and Work Package 4. I endorse this structure but urge that C_local be defined **before** any optimization results are presented as "physical."

---

### 5. Numerical feasibility

**Can the proposed trace-distance calculation and Fock-space truncation be performed with controlled error?**

**Exact analytical trace distance:** For the specific pair of zero-mean one-mode Gaussian states generated by the source-paper construction, a closed formula is **not guaranteed** but is **plausible**. The two covariance matrices differ only through cross-terms proportional to α and α′. If both states can be simultaneously diagonalized by a symplectic transformation (e.g., if they share a common symplectic eigenbasis after a suitable rotation), then the trace distance reduces to a known expression for diagonal Gaussian states (thermal or squeezed thermal states).

This should be the **first analytical attack**: attempt to find a common Gaussian unitary that diagonalizes both covariance matrices, or determine whether the covariance difference has rank 2 (which would allow a reduction to a 2-mode problem). If successful, this would eliminate the need for Fock-space truncation entirely.

**Controlled Fock-space truncation:** If no closed form exists, truncation is defensible for moderate squeezing (s ≲ 3 as in the source paper). For a single-mode Gaussian state with mean photon number n̄, the probability mass outside the Fock sector n ≤ n_max is bounded by tail estimates for the thermal or squeezed thermal distribution. A certified bound can be derived using energy truncation: Tr(ρ P_{>n_max}) ≤ n̄ / (n_max + 1) (Markov-type) or tighter log-Sobolev bounds.

The trace distance itself satisfies |D_trunc − D_exact| ≤ ||Δρ − Δρ_trunc||_1 ≤ 2 max_i ||ρ_i − ρ_i^{trunc}||_1, so truncation error can be bounded by the larger of the two tail errors. This is standard and defensible.

**Most likely failure mode:** Risk 3 in the memorandum — the optimal detector converges to a trivial projection of the covariance difference, yielding only a marginal quantitative improvement. To mitigate this, the project should:
- report the perturbative (linear) optimum analytically;
- compare it to the nonlinear numerical optimum;
- if they coincide, reframe the result as a **theorem** about the perturbative optimality of the matched mode, rather than as a numerical optimization paper.

---

### 6. Scope discipline

**Which claims are justified, which are overstated, and which should be prohibited?**

The claims register (C-001 through C-008) is admirably disciplined. I agree with the current status assignments and add the following assessments:

| Claim | Assessment |
|---|---|
| C-001 (source exhibits nonzero distinguishability) | Correctly marked as Source claim. Requires independent numerical verification before use. |
| C-002 (source detector not optimal) | Correctly marked. Textually confirmed in the source paper. Safe. |
| C-003 (exact trace distance improves fidelity bounds) | Hypothesis. Plausible but not guaranteed. The fidelity bounds may already be tight for this state family. Test with Holevo (L-010) bounds before committing. |
| C-004 (optimal mode in finite span) | Conjecture. Do not state as result. Could be proved or disproved in the perturbative regime. |
| C-005 (optimization yields materially lower error) | Open empirical claim. This is the main bet of the project. Worth testing. |
| C-006 (effect survives finite constraints) | Open physical claim. Should be a **separate paper** (Paper 2), not part of Paper 1. |
| C-007 (sufficient for black-hole entropy) | Correctly prohibited. Keep prohibited. |
| C-008 (contributes to information paradox) | Correctly prohibited. Keep prohibited. |

**Overstated elements in the current documents:**
- The memorandum occasionally writes as if the detector mode is "chosen" or "optimized" without specifying C. This must be tightened: every optimization result must carry the constraint set explicitly.
- The term "physically admissible" is used before C is fully defined. Recommend replacing with "algebraically admissible" or specifying the constraint set in the same sentence.

**Prohibited claims (should remain prohibited):**
- Any statement implying information transfer from behind the horizon.
- Any claim that the mechanism contributes to unitarity restoration without capacity and scaling analysis.
- Any claim of "optimality" without specifying the constraint set C.

---

## Summary answers to the 16 instruction questions

| # | Question | Brief answer |
|---|---|---|
| A1 | Physically meaningful detector class? | Yes for ideal global modes; no for local detectors without additional constraints. Define C_ideal and C_local separately. |
| A2 | Hidden nonlocal access? | No causal violation, but optimal mode may require noncompact support. Remediable by the two-class hierarchy. |
| A3 | Correlation vs. transmission distinction? | Correctly stated in the memorandum. Maintain this discipline throughout. |
| A4 | Indispensable constraints? | KG norm, positive frequency, finite energy, compact switching. |
| B5 | Correct optimization formulation? | Yes. Standard Helstrom formulation. |
| B6 | Class too broad/narrow/ill-defined? | Ill-defined in one respect: constraint set not yet fixed. Fix before computation. |
| B7 | Reduction to known problem? | Perturbative reduction to generalized eigenvalue / matched-filter problem is likely. Nonlinear regime is the novel part. |
| C8 | Already solved? | Not directly, but Dragan et al. 2013 may subsume the perturbative limit. Audit required. |
| C9 | Missing primary references? | Yes: optimal receiver theory, QFI mode optimization, no-go localization theorems, machine-learning variational methods. See list above. |
| C10 | 2013 literature implies the result? | May imply the perturbative result. Not yet determined. Requires equation-by-equation comparison. |
| D11 | Closed trace-distance formula likely? | Plausible if common symplectic diagonalization exists. Should be attempted first. |
| D12 | Controlled truncation defensible? | Yes for s ≲ 3. Use energy tail bounds. |
| D13 | Most likely failure mode? | Optimal mode is trivial or perturbatively obvious; or effect vanishes under local constraints. |
| E14 | Smallest publishable result? | Exact or rigorously bounded trace distance for the source state pair + perturbative optimal mode theorem. |
| E15 | Overstated claims? | "Physically admissible" used before C is defined; detector described as operational without local constraints. |
| E16 | Proceed, reformulate, or stop? | **Proceed after specified reformulation.** See below. |

---

## Recommendation

**Proceed only after specified reformulation.**

The project is physically coherent, mathematically well-formulated, and potentially novel. However, three issues must be resolved before substantial computation begins:

1. **The detector class must be split into C_ideal and C_local**, with the ideal-mode optimization performed first and the local-detector constraint added as a separate work package. Do not present ideal-mode optima as operational results.
2. **The 2013 Dragan–Doukas–Martín-Martínez literature must be systematically compared** to determine whether the perturbative mode optimization is already implied by prior work.
3. **A closed trace-distance formula must be attempted first** via common symplectic diagonalization before resorting to Fock-space truncation.

If these three steps are completed and the results remain nontrivial, the project should proceed to full replication and Paper 1.

---

## Required changes before proceeding

1. **Define C_ideal and C_local explicitly** in `research_question.md` or a new `detector_classes.md`. Every optimization result must state which class it belongs to.
2. **Audit Dragan et al. 2013 equations** against the source-paper detector ansatz. Document whether the perturbative optimum is new.
3. **Attempt symplectic diagonalization** of the two output covariance matrices. If successful, derive closed trace-distance formula. If unsuccessful, document why and proceed to truncation with certified bounds.
4. **Add missing literature** to the matrix: Kennedy/Dolinar receivers, QFI for mode optimization, Bisognano–Wichmann/Sewell localization no-go theorems, recent variational CV discrimination methods.
5. **Reframe C-006** (finite-constraint robustness) as Paper 2, not part of Paper 1.

---

## Optional extensions

1. **Reformulate mode optimization as QFI maximization** — this may connect to established literature and provide bounds on the discrimination error via quantum Cramér–Rao bounds.
2. **Include entanglement-of-formation or negativity comparison** — if the optimal mode also maximizes a known entanglement measure, the result links hypothesis testing to entanglement quantification.
3. **Consider the anti-de Sitter / Rindler analogue** — the same mathematics applies to AdS-Rindler wedges, where the exterior algebra has a well-known holographic interpretation. This could broaden the paper's audience.

---

## Confidential reviewer notes

- The source paper's claim that the detector is "not necessarily optimal" is a genuine opening, but the size of the opening is unknown. The fidelity-based bound p_e ≲ 0.22 could be far from tight. The most valuable first result would be to determine whether the exact Helstrom error is significantly lower (e.g., < 0.15) or nearly saturated by the fidelity bound.
- The risk that the optimal mode is "obvious" is real but manageable. Even if the perturbative optimum is a simple matched filter, proving that it remains optimal into the nonlinear regime would be a nontrivial theorem.
- I would be willing to review the formal derivations during the replication phase and would consider substantive contribution if the project proceeds. No authorship is claimed or expected from this review.

---

*End of report.*
