# Stage 0 Internal Review — Reviewer 1

**Review of:** draft PR #2, branch `stage-0-review-memorandum`, head commit `3b73701`
**Date:** 2026-07-11

## Reviewer expertise

- Primary field: AI reviewer (Claude, Anthropic). Working knowledge of relativistic quantum information (Rindler/Unruh physics, localized detection, Unruh–DeWitt detectors) and continuous-variable quantum information (Gaussian states, state discrimination, trace-norm estimates), literature to January 2026.
- Relevant methods: Gaussian covariance formalism, Helstrom/Chernoff discrimination theory, Fock-truncation numerics, variational mode optimization.
- Conflicts of interest: none.
- **Disclosure of access limitation (superseded):** the initial review was written without access to the full text of arXiv:2512.24424 (network policy blocked arXiv), relying on the abstract, the repository's equation map, and the surrounding literature. The full text (v2, dated 2026-07-08) was subsequently provided and the review was verified against it — see the **Addendum** at the end of this report. The recommendation is unchanged; one technical remark is corrected there.

## Materials reviewed

- [x] `README.md`
- [x] `00_project/research_question.md`
- [x] `00_project/roadmap.md`
- [x] `00_project/assumptions_register.md`
- [x] `00_project/claims_register.md`
- [x] `00_project/preliminary_literature_matrix.md`
- [x] `00_project/glossary.md`
- [x] `01_source_paper/paper_map.md`, `01_source_paper/references.bib`
- [x] `reviews/stage_0_memorandum.md`
- [x] Source paper arXiv:2512.24424v2 — full text (initially abstract only; full text verified afterwards, see Addendum)

---

## Review questions

### 1. Physical validity

**Established fact.** The premise of the source paper is sound physics, not an artifact. A positive-frequency solution of the field equation cannot vanish on an open spatial region without vanishing identically (Paley–Wiener/Hegerfeldt-type localization obstructions). A Minkowski wave packet "concentrated behind the horizon" therefore necessarily has a nonzero exterior tail. The *magnitude* and *cutoff-sensitivity* of that tail in a 1+1 massless model is a separate question (see §5), but its existence is guaranteed.

**Exterior restriction is algebraically coherent.** A detector mode built as a normalized packet of positive-Rindler-frequency region-I modes defines an annihilation operator in the right-wedge algebra. Quadratures and number operators of such a mode are exterior observables. No hidden region-II access enters *at the algebraic level*, provided (i) the mode functions used are genuinely supported in region I, and (ii) the infrared cutoff is imposed in Rindler frequency in a way that does not silently break wedge support. Condition (ii) should be an explicit Stage 1 audit item; it is currently implicit in `paper_map.md` audit priority 2.

**Hidden nonlocality: no fatal problem, one real caveat.** The genuine issue is not spatial nonlocality but *operational idealization*: a single-shot projective (or Gaussian) measurement of a global wedge mode is not implementable by a finite-time, finite-energy local process, and QFT measurement theory shows that some idealized measurements are causally inadmissible (Sorkin's "impossible measurements"; the Fewster–Verch measurement framework). Because the protocol compares two fixed preparations under the *same* measurement and claims no signalling, this is an interpretation constraint, not an inconsistency. The memorandum's Risk 1 mitigation (two nested detector classes: ideal algebraic class vs finite operational class) is the correct response and should be **mandatory, not optional** (see Required changes).

**Correlation vs transmission.** Correctly and repeatedly stated (memorandum §1, glossary "Tail", `paper_map.md` "Statements requiring restraint"). One sharpening is recommended: state explicitly that the two wedge restrictions \(\rho_{\mathrm{ent}}|_I \neq \rho_{\mathrm{sep}}|_I\) differ *already at preparation*; nothing propagates outward, and no interior agent modulates exterior statistics. A signalling question would arise only if an interior operation were claimed to change exterior statistics — the protocol contains no such step. Assumption A-008 can be discharged by this one-paragraph argument.

**Indispensable constraints on the detector class** (question A4 of the instructions):
1. unit Klein–Gordon norm (defines a bona fide mode);
2. positive Rindler frequency (defines an annihilation operator; excludes region II);
3. region-I support at the level of the symplectic/one-particle structure;
4. an energy-type coercivity constraint — and here the *choice of energy matters*: modes arbitrarily close to the horizon can have finite Rindler (boost) energy but divergent Minkowski energy. A physically motivated class should bound Minkowski energy or an equivalent proxy (distance of support from the horizon, bandwidth), otherwise the optimization can chase horizon-hugging sequences (see §2);
5. finite bandwidth / interaction time — indispensable only for the *operational* class, not the ideal class.

Constraints 1–3 define the ideal class; constraint 4 is needed to make the optimization well-posed; constraint 5 defines the nested operational class.

### 2. Mathematical formulation

**Main structural gap (nonfatal, must be fixed before computation).** The project documents currently conflate three inequivalent quantities:

- \(D_{\mathrm{ext}}\) in `research_question.md` — trace distance between the *full* exterior (wedge) restrictions, i.e. optimal discrimination with the whole exterior algebra;
- \(D^{\max}_{\mathcal C}\) in the memorandum (Gap A) — Helstrom discrimination of the two *one-mode* reduced states of a single detector mode, optimized over the mode;
- restricted-measurement performance (homodyne, heterodyne, photon counting) on that one mode.

These obey a strict hierarchy
\[
D_{\mathrm{ext}} \;\ge\; D_{k\text{-mode}} \;\ge\; D_{1\text{-mode}}(\mathcal C) \;\ge\; D_{\text{restricted meas.}},
\]
and multi-mode detectors can strictly beat any single mode. "Maximum operational distinguishability" (README, research question) must always name the class; Paper 1 as scoped computes the third quantity. This is a definitional fix, but a necessary one: without it, the headline claim of Paper 1 ("optimal") is ambiguous and reviewers of the eventual manuscript will object.

**Attainability of the supremum.** The unit-KG-norm sphere in the one-particle space is not compact, and the map \(\psi_R \mapsto \frac12\|\rho_{\mathrm{ent}}(\psi_R)-\rho_{\mathrm{sep}}(\psi_R)\|_1\) is continuous but has no a priori coercivity. Without constraint 4 above, the supremum may fail to be attained and may be approached by IR- or horizon-degenerate sequences whose value depends on the infrared cutoff — which is precisely the numerical failure mode to fear. Either (a) impose an energy bound that restores the needed compactness, or (b) accept the supremum as cutoff-dependent and report \(\varepsilon\)-optimal sequences with explicit cutoff scans. Option (a) is scientifically cleaner.

**Reduction to known problems — yes at leading order, and this is the paper's backbone.** In the physically central regime of small exterior Alice tail, \(\alpha,\alpha'=O(\varepsilon)\), the covariance difference is linear in \((\alpha,\alpha')\) and bilinear in the overlaps, so maximizing the leading-order distinguishability over \(\psi_R\) subject to quadratic constraints is a Rayleigh-quotient / generalized-eigenvalue problem — a matched filter in Unruh noise, exactly as WP3 route 4 anticipates. Consequences:

- Conjecture C-004 (optimal mode lies in the noise-weighted span of the exterior projections of \(\phi_A,\phi_A^*,\phi_B,\phi_B^*\)) is very plausibly a *provable first-order theorem*, reducing the infinite-dimensional optimization to an explicit ≤4-real-parameter problem. **Prove or refute this first.** If true, it is the core theorem of Paper 1; if false, the counterexample is itself informative.
- The abstract optimization mathematics is standard. The novelty budget must therefore be spent on (i) the physically constrained class, (ii) exact/controlled discrimination, and (iii) the horizon phenomenology — not on the variational formalism itself.

**A useful structural observation** *(route corrected after full-text verification — see Addendum item 3)*. The separable output covariance \(\sigma_s\) (paper's Eq. (14)) is a general zero-mean one-mode Gaussian, not a thermal \(\propto\mathbb 1\) matrix. Nevertheless the reduction holds in full generality: Williamson-transform \(\sigma_s\) to \(\nu\mathbb 1\) with a symplectic \(S\); a further rotation (which preserves \(\nu\mathbb 1\)) then diagonalizes \(S\sigma S^{\mathsf T}\). For *every* detector mode the discrimination pair therefore reduces, by a common Gaussian unitary, to **(thermal state) vs (squeezed thermal state with aligned principal axes)**. This (a) simplifies the trace-distance computation (one squeezing parameter and two symplectic eigenvalues), and (b) sharpens the novelty search: the question "has one-mode thermal vs squeezed-thermal Helstrom discrimination been computed?" is much more searchable than the general problem. It plausibly has been treated at least numerically in the squeezing-verification / quantum-illumination-adjacent literature; this must be checked before novelty claims (see §3). Note this is exactly the memorandum's WP2 "alternative route", which should be promoted from alternative to the default first step.

### 3. Novelty

**Assessment: plausible but unconfirmed (N1/N2), with two specific unchecked threats.** I found no evidence that the combined problem — physically constrained exterior-mode optimization + exact/controlled Helstrom error for the horizon state pair — has been solved. The 2013 localized-detection literature (L-002, L-003, L-004) optimizes *entanglement visible to localized modes* and studies mode mismatch; it does not pose or solve constrained minimum-error discrimination, and does not compute trace distance. It constrains the narrative but does not imply the proposed result.

**Threat (a) — mode-optimization side.** The entanglement-harvesting "partner mode" formalism and recent work explicitly constructing an *optimized detector mode* that upper-bounds the coupling of any region-I mode to a given field mode (e.g. the partner-formula line of work, arXiv:2504.18129 and references therein) is close in spirit to Gap A. Also directly relevant in method: M. Aspachs, G. Adesso, I. Fuentes, "Optimal quantum estimation of the Unruh–Hawking effect", PRL 105, 151301 (2010) — an optimality analysis (QFI/optimal POVM) in the same Rindler setting. Neither appears in the literature matrix. Neither, to my knowledge, solves the discrimination problem, but both must be audited before claiming Gap A is open.

**Threat (b) — Gaussian-discrimination side.** After the rotation reduction (§2), the problem is thermal vs squeezed-thermal one-mode discrimination. A targeted search of the squeezing-detection and Gaussian-discrimination literature (Olivares/Paris-type binary Gaussian discrimination; quantum illumination numerics, which routinely compute one-mode/two-mode Helstrom errors by Fock truncation) is required. If an exact or numerical treatment of precisely this pair exists, Gap B narrows to "certified error control + horizon parameter dependence", which is still publishable but must be scoped as such.

**Missing primary references** (should enter `references.bib` and the matrix):
1. S. Pirandola and S. Lloyd, "Computable bounds for the discrimination of Gaussian states", *Phys. Rev. A* 78, 012331 (2008), arXiv:0806.1625 — quantum Chernoff bound for Gaussian states in closed form from symplectic data; often much tighter than fidelity-based bounds and directly applicable to the source state pair *now*, before any Fock-space numerics.
2. J. Calsamiglia, R. Muñoz-Tapia, Ll. Masanes, A. Acín, E. Bagan, "Quantum Chernoff bound as a measure of distinguishability between density matrices: Application to qubit and Gaussian states", *Phys. Rev. A* 77, 032311 (2008).
3. L. Banchi, S. L. Braunstein, S. Pirandola, "Quantum fidelity for arbitrary Gaussian states", *Phys. Rev. Lett.* 115, 260501 (2015) — the standard exact multimode Gaussian fidelity; needed for the replication audit of the paper's Eq. (15).
4. F. A. Mele et al., "Optimal estimates of trace distance between bosonic Gaussian states and applications to learning", arXiv:2411.02368 — **note:** entry L-009 and `references.bib` currently cite the companion learning paper arXiv:2405.01431; the trace-distance-estimates results the matrix attributes to L-009 are in 2411.02368. Fix the citation.
5. M. Aspachs, G. Adesso, I. Fuentes, PRL 105, 151301 (2010) — see threat (a).
6. Partner-mode / optimized-detector-mode literature (Hotta–Trevison–Yamaguchi line; arXiv:2504.18129 as a recent entry point) — see threat (a).
7. For the operational class: C. J. Fewster and R. Verch, "Quantum fields and local measurements", *Commun. Math. Phys.* 378, 851 (2020), and R. Sorkin's impossible-measurements argument — to ground which idealized measurements are causally admissible.

### 4. Operational meaning

The proposed measurement is an **ideal global-mode observable**, not a realizable local detector. This is acceptable for Paper 1 *if and only if* the nested-class structure is adopted up front:

- \(\mathcal C_{\mathrm{alg}}\): constraints 1–4 of §1 — the class Paper 1 optimizes over;
- \(\mathcal C_{\mathrm{op}}\): additionally finite interaction time and bandwidth, implementable by spatially extended Unruh–DeWitt-type detectors (Lee–Fuentes, L-005; switching-function analysis, L-012).

Minimum modifications for physical interpretation: (i) present all Paper 1 results as statements about \(\mathcal C_{\mathrm{alg}}\), explicitly labelled; (ii) include at least a feasibility estimate (not a full analysis) of how much of the optimal distinguishability survives a crude member of \(\mathcal C_{\mathrm{op}}\), to preempt the obvious referee objection; (iii) align the README and research-question phrasing, which currently promise the "physically constrained detector" answer that Paper 1 as scoped does not deliver.

### 5. Numerical feasibility

**Feasible; the trace-distance step is not the hard part.** For the parameter range implied by the source paper (squeezing \(s\le 3\), so \(\bar n \sim \sinh^2 s + n_U \approx 10^2\)), zero-mean one-mode Gaussian states are comfortably representable in a truncated Fock basis: cutoffs of a few thousand give tail probabilities far below \(10^{-10}\), with rigorous tail bounds available from Markov-type inequalities on the number operator (thermal/squeezed-thermal photon-number distributions have known closed forms). Dense diagonalization at \(n_{\max}\sim 3\times 10^3\) is trivial on a laptop; \(\|\Delta\rho - \Delta\rho_{\mathrm{trunc}}\|_1\) is controlled by the sum of the two tail masses, giving certified error bars on \(D\). WP2 as written is sound.

**The genuinely fragile steps are upstream and in the optimization loop:**
1. the nested Bogoliubov/overlap integrals in 1+1 massless scalar theory, with oscillatory integrands and logarithmic IR sensitivity — integrate in \(\ln\Omega\), certify quadrature error, spot-check in arbitrary precision;
2. cutoff dependence of the *optimum*: the most likely conceptual failure mode of the whole project is that the optimizer migrates to the boundary of the admissible class (horizon-hugging, IR-dominated modes) so that \(D^{\max}_{\mathcal C}\) is a cutoff artifact rather than physics. The mitigation is constraint 4 of §1 plus a mandatory cutoff-scan demonstrating a plateau;
3. a mandatory analytic cross-check: the leading-order perturbative formula for \(D\) in the small-tail regime (from the C-004 theorem) must match the numerics in the appropriate limit.

**A quantitative argument that Gap B is real** (strengthens the memorandum; should be added to it). Fuchs–van de Graaf gives \(1-F \le D \le \sqrt{1-F^2}\). In the weak-tail regime the states differ at first order in \(\varepsilon\): \(D=\Theta(\varepsilon)\) while \(1-F=\Theta(\varepsilon^2)\) (Bures metric is quadratic). The fidelity-derived *lower* bound on distinguishability is therefore parametrically loose — it underestimates the effect by a full power of \(\varepsilon\) exactly where the physics is most delicate. Exact or Chernoff-level treatment does not merely tighten constants; it changes the scaling of what can be claimed. Conversely, at the source paper's reported sweet spot (unaudited \(p_{e,\min}\lesssim 0.22\), i.e. \(F\approx 0.44\)), the FvG window is \(p_{e,\min}\in[\,\approx 0.05,\;\approx 0.22\,]\) — a factor ≳4 of ignorance in the headline number. Closing that window is a concrete, quotable improvement. Note also that the Pirandola–Lloyd Chernoff bound (missing ref. 1) yields a better upper bound on \(p_{e,\min}\) from covariance data alone, at essentially zero computational cost — do this before any Fock-space work as a sanity anchor.

### 6. Scope discipline

The claims and assumptions registers are exemplary for this stage; C-007/C-008 prohibitions are correct and should be enforced verbatim. Additional discipline items:

- Every distinguishability statement must name the measurement class (per the §2 hierarchy) and the copy count. Single-shot \(D\) small means \(p_{\mathrm{err}} = \tfrac12 - D/2\): "distinguishable in principle" must not drift toward "detectable".
- Prohibit, additionally: "measurement of information behind the horizon", "entanglement escapes the black hole".
- README/research-question overstatement: "maximum operational distinguishability … physically constrained detector" is the Stage 6 target, not the Paper 1 result — reword (see §4(iii)).
- `paper_map.md` handles the \(p\lesssim 0.22\) number correctly (labelled as fidelity-derived bound). Keep that labelling everywhere.

---

## Recommendation

- [ ] Proceed substantially as proposed.
- [x] **Proceed only after specified reformulation.**
- [ ] Merge with an already known problem/result.
- [ ] Stop this direction because of a fundamental flaw.

**No fatal objection was identified.** The physical premise is sound, the correlation-vs-signalling distinction is correctly drawn, the numerical route is realistic, and the claims discipline is unusually good. The required reformulation is definitional and literature-side, not conceptual, and is listed below.

## Required changes

1. **Fix the object hierarchy.** Define \(D_{\mathrm{ext}} \ge D_{k\text{-mode}} \ge D_{1\text{-mode}}(\mathcal C) \ge D_{\text{restricted}}\) once, in `research_question.md`, and state explicitly that Paper 1 computes \(D_{1\text{-mode}}(\mathcal C)\). Reword README accordingly.
2. **Make the optimization well-posed.** Add an energy-type coercivity constraint (Minkowski energy or equivalent) to the definition of \(\mathcal C\); treat attainability of the supremum explicitly; make the two nested classes (\(\mathcal C_{\mathrm{alg}}\), \(\mathcal C_{\mathrm{op}}\)) part of the formulation rather than a risk mitigation.
3. **Close the two novelty threats before replication:** (a) partner-mode/optimized-mode harvesting literature + Aspachs–Adesso–Fuentes; (b) thermal-vs-squeezed-thermal one-mode Helstrom discrimination in the squeezing-verification / Gaussian-discrimination literature (search enabled by the rotation reduction in §2).
4. **Correct and extend the bibliography:** fix L-009 (arXiv:2411.02368, not 2405.01431); add Pirandola–Lloyd (arXiv:0806.1625), Calsamiglia et al. (arXiv:0708.2343), Banchi–Braunstein–Pirandola (PRL 115, 260501; arXiv:1507.01941), Aspachs–Adesso–Fuentes (arXiv:1007.0389), Fewster–Verch and Sorkin.
5. **Reorder Work Package 3:** attempt the proof of C-004 (finite-span, generalized-eigenvalue reduction at leading order) *before* large-scale numerical optimization; add the perturbative-vs-numerical cross-check and the cutoff-plateau demonstration as mandatory controls in WP2/WP3.

## Optional extensions

1. Compute the Pirandola–Lloyd quantum Chernoff bound for the source configuration immediately (covariance data only); it will likely beat the fidelity upper bound on \(p_{e,\min}\) and provides a free early result plus a strong sanity anchor for the later exact computation.
2. Exploit the thermal vs squeezed-thermal normal form for a possible semi-analytic trace distance (one rotation + Williamson data), before resorting to brute-force Fock diagonalization.

## Minimal publishable target

A single coherent paper containing: (i) the admissible-class definition with the leading-order optimality theorem (C-004 proven: matched-filter/generalized-eigenvalue solution with Unruh-noise weighting); (ii) certified Helstrom error (with rigorous truncation bounds) for the source configuration and for the optimized mode, with quantified improvement; (iii) the parametric-gap demonstration — \(D=\Theta(\varepsilon)\) vs fidelity-bound \(\Theta(\varepsilon^2)\) in the weak-tail regime, plus closure of the factor-~4 FvG window at the sweet spot; (iv) Helstrom vs homodyne/heterodyne comparison. If (i) turns out to be known or trivial, items (ii)–(iv) alone are borderline as a paper; in that contingency, promote the robustness scan (Gap C) into Paper 1.

## Suggested next step

A 1–2 week targeted prior-art check on the two novelty threats (Required change 3), concurrently with drafting the precise definition of \(\mathcal C\) (Required changes 1–2). If both threats clear, proceed to Stage 1 (source-paper audit) exactly as roadmapped; the decision gate in `roadmap.md` Stage 0 is then satisfied from this reviewer's side.

## Addendum — verification against the full text (arXiv:2512.24424v2, dated 2026-07-08)

The full text was provided after the initial review. Findings:

**1. The repository's equation map is accurate.** Spot-checked item by item against the paper: Eqs. (1)–(35) are mapped correctly in `01_source_paper/paper_map.md` (only the trivial Eq. (36), the Bose–Einstein distribution of Unruh particles, is unmapped). Verbatim confirmations: the detector ansatz Eq. (23) is described as "while not necessarily optimal for the discrimination task, suffices to demonstrate a finite degree of distinguishability" (confirms C-002 and Gap A); \(p_{e,\min}\lesssim 0.22\) at \(s=3\), \(N=6\), \(\Lambda = c/2L\) (Fig. 6); the localization grounding is the paper's own (it cites Paley–Wiener, Reeh–Schlieder and Hegerfeldt explicitly), matching §1 of this review; the open Zenodo dataset exists (10.5281/zenodo.20801173), so audit priority 4 is actionable.

**2. Fidelity convention.** The paper's Eq. (15) (Scutaru form) is the *squared-overlap* fidelity, and its Eqs. (16)–(17) are the standard fidelity bounds \(\tfrac12(1-\sqrt{1-F}) \le p_{e,\min} \le \tfrac12\sqrt F\). At the sweet spot, \(p\le\tfrac12\sqrt F = 0.22\) gives \(F\approx 0.19\). The FvG-window statement in §5 is unchanged: \(p_{e,\min}\in[\approx 0.05,\ 0.22]\), a factor ≳4 of ignorance. The weak-tail scaling argument is also confirmed structurally: by Eqs. (13)–(14), the covariance difference is *exactly* the \(2\sinh(2s)\) cross block, bilinear in the (Alice)×(Bob) overlaps — so \(\Delta\rho = \Theta(\varepsilon)\) with \(\alpha,\alpha'=O(\varepsilon)\), while \(1-F=\Theta(\varepsilon^2)\), as claimed.

**3. Correction to this review (§2, structural observation).** \(\sigma_s\) in Eq. (14) is *not* \(\propto\mathbb 1\): it retains the \(\sinh^2 s\) local terms (including \(\alpha\)-tail and Bogoliubov \(\beta'\) contributions) and an off-diagonal \(2\,\mathrm{Im}(\beta\beta'+\alpha\alpha')\) term. The claimed normal form (thermal vs squeezed-thermal, aligned axes) survives in full generality, but via Williamson + rotation rather than a single rotation. The novelty-search implication and the computational simplification are unchanged — in fact strengthened, since the reduction now applies to any zero-mean one-mode pair.

**4. The optimization target is sharper than the memorandum states.** Eq. (23) reveals that the source detector is the *equal-weight* superposition of the region-I projections of \(\phi_A\) (left-moving sector, \(k<-\Lambda\)) and \(\phi_B\) (right-moving sector, \(k>\Lambda\)); the paper notes (its Ref. [40]) that left- and right-movers decompose into disjoint Rindler sectors, so the two components are orthogonal. The minimal nontrivial optimization family is therefore explicit: \(\psi_R(c_A,c_B) = c_A\,\hat\psi_A + c_B\,\hat\psi_B\) with \(|c_A|^2+|c_B|^2=1\), plus Unruh-noise-weighted spectral reshaping within each sector. This family strictly contains the source ansatz \((c_A=c_B\) up to normalization), so optimizing over it yields a guaranteed, easily quantifiable improvement result — or a proof that equal weighting is optimal, which would be equally publishable content. This makes conjecture C-004 still more plausible and lowers the risk of WP3 substantially. Recommend recording this family in the memorandum as the WP3 starting point.

**5. Interpretation discipline.** The paper's conclusions ("this does not imply any violation of causality or signal transmission…") are aligned with the repository's restraint rules; no divergence found between the source paper's claims and the repo's characterization of them.

**Recommendation after full-text verification: unchanged** — proceed only after the reformulation specified in Required changes 1–5.

## Confidential reviewer notes

The project's epistemic infrastructure (claims/assumptions registers, prohibited-phrasing lists, staged decision gates) is well above community practice and materially reduces the overclaiming risk that usually attends horizon-information results. The main residual risk to the programme is not physics but positioning: the strongest defensible framing of Paper 1 is "optimal exterior mode and exact discrimination for a horizon-generated Gaussian pair", i.e. a quantitative operational result in relativistic quantum information — not a statement about black-hole information. The registers already encode this; hold that line in the manuscript stage.
