# Reviewer 1 — Targeted Prior-Art Check (follow-up to Stage 0 review)

**Scope:** the two novelty threats flagged in `reviews/reviewer_1_report.md` (Required change 3), plus a citation scan of the source paper. Web-search based; a systematic citation search (INSPIRE/Scopus back-citations) should still be run at Stage 1, but the blocking questions can now be answered at the Stage 0 level.
**Date:** 2026-07-11

## Threat (a) — detector-mode optimization side

**Verdict: N1/N2 — no prior solution of the discrimination-optimal constrained mode problem found; two lines of work must be cited and audited, one of them close.**

1. **Aspachs–Adesso–Fuentes, PRL 105, 151301 (2010), arXiv:1007.0389.** Confirmed content: quantum *parameter estimation* (quantum Fisher information) of acceleration/Unruh temperature; optimal strategy realized by photon counting for Fock-state probes. It optimizes the *measurement* for a one-parameter family, not the *detector mode* for binary discrimination of two fixed preparations across a horizon. Methodologically adjacent — cite, but not blocking. **Status: N1.**

2. **Partner-mode formalism.** The purification-partner formula for an arbitrary detected mode in a general Gaussian state is established (Hotta; Trevison–Yamaguchi–Hotta, "Spatially overlapped partners in quantum field theory", arXiv:1807.03467, and follow-ups; recent harvesting application arXiv:2504.18129). Critically, **arXiv:2512.18410, "Partner-mode overlap as a symplectic-invariant measure of correlations in Gaussian systems" (December 2025 — the same month as the source paper)** introduces a locally-symplectic-invariant correlation quantifier with a necessary-and-sufficient two-mode entanglement criterion, formalizing exactly the intuition that entanglement with a given mode "lives" on the spatial support of its partner. This is the closest existing formal machinery to the question "which exterior mode carries the Alice correlations": the exterior projection of Alice's partner structure is a natural candidate ansatz for the optimal detector mode, and the paper's invariant may bound or even generate the leading-order optimum. **It does not pose or solve the Helstrom/discrimination problem, and it imposes no physical detector constraints — the project's Gap A survives — but this reference is mandatory, and Work Package 3 should test the partner-based ansatz against the generalized-eigenvalue optimum. Status: N2 (partial overlap; narrows what can be claimed as new).**

3. Peripheral: "Event horizons are tunable factories of quantum entanglement" (arXiv:2209.09980) — harvesting across horizons; background citation only. **Status: N1.**

## Threat (b) — Gaussian-discrimination side

**Verdict: N1 for the state pair itself; the *methodology* of exact Helstrom via Fock truncation is established practice and must be cited as such.**

1. **No exact or closed-form treatment of one-mode thermal vs squeezed-thermal Helstrom discrimination was found.** The reduction identified in the review (any zero-mean one-mode pair → thermal vs aligned-axes squeezed-thermal via Williamson + rotation) therefore still points at an open computation. Consistent with Holevo (arXiv:2408.11400) and Mele et al. (arXiv:2411.02368) deriving *bounds* rather than exact values.

2. **Methodological precedents that must be cited (they preempt any claim that exact-Helstrom-by-truncation is itself new):**
   - A. Di Palma and J. Borregaard, "Minimum error probability of quantum illumination", *Phys. Rev. A* 98, 012101 (2018), arXiv:1802.02158 — exact Helstrom error for Gaussian-state pairs computed numerically in a Fock basis;
   - J. L. Habif et al., "Quantum-limited discrimination of laser light and thermal light" (2021), arXiv:1912.06718 — single-mode Helstrom computation plus receiver comparison (direct detection, homodyne, Kennedy), i.e. a template for Work Package 4.

3. Relevant to WP4 (receiver side, recent): "All-Gaussian state discrimination beyond the coherent Helstrom bound" (arXiv:2510.20096); "Near-optimal discrimination of displaced squeezed binary signals" (arXiv:2601.09073). Neither treats the horizon pair; both are useful benchmarks for the constrained-measurement comparison.

## Citation scan of the source paper

The paper was published 2026-07-07 in *Phys. Rev. A* (114, 012420); no follow-up or citing work addressing detector optimization or exact discrimination was found as of this check. The window for the proposed extension appears open, but note the temporal density of adjacent work (2512.18410 in the same month) — the Stage 1 systematic search should be repeated shortly before any submission.

## Consequences for the Stage 0 decision gate

- Overall novelty status can move from **N0/N1** to **N1/N2**: no direct prior solution (N3) found for either gap; one close formal predecessor (partner-mode overlap) narrows the claimable novelty of Gap A and supplies a candidate optimal-mode ansatz.
- Required updates to the literature matrix: add L-entries for arXiv:1807.03467, arXiv:2512.18410, arXiv:2504.18129, arXiv:1007.0389, arXiv:1802.02158, arXiv:1912.06718, plus the QCB references already listed in the main report (Pirandola–Lloyd arXiv:0806.1625; Calsamiglia et al. arXiv:0708.2343) and Banchi–Braunstein–Pirandola (PRL 115, 260501).
- Work Package 3 gains a concrete second candidate: compare (i) the two-sector reweighting family from the source Eq. (23), (ii) the generalized-eigenvalue optimum, and (iii) the exterior-projected partner-mode ansatz from arXiv:2512.18410/1807.03467. Agreement or disagreement among the three is itself a publishable finding.
- **The reviewer's recommendation is unchanged: proceed after the reformulation specified in the main report.** From this reviewer's side, novelty-blocking checks are now satisfied at Stage 0 level; the residual obligation is the systematic (database-backed) search at Stage 1.
