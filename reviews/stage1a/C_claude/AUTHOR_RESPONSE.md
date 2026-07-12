# Author Response — Stage 1A, Task C

## Identity header (per `reviews/REVIEW_PROTOCOL.md`)

- Reviewer ID: **C** (author of the provisional spot-check under review)
- Model/provider: Claude (Anthropic); session model `claude-fable-5`
- Date: 2026-07-12
- Task: `reviews/stage1a/tasks/C_CLAUDE_AUTHOR_RESPONSE.md`
- Sources reviewed: frozen PDF `01_source_paper/archive/Michalski_Dragan_2026_arXiv_2512.24424v2.pdf` (SHA-256 `87c5fa3b…a208f1`); frozen provisional commit `bd7d633`; `reviews/stage1a/*` instructions
- Full source paper available: **yes** (frozen repository copy)
- Tools: Python 3.11.15 + numpy/scipy/matplotlib (pinned in `code/requirements.txt`); no web access needed except the attempted Zenodo retrieval (blocked; §C3)
- Declared limitations: §C3 (Zenodo unreachable), §C5/§C6 (quadrature not certified — sensitivity-checked only)
- Document type: **author response and correction** to the provisional spot-check (not independent validation; the independent implementations are tasks K and G)

---

## C2 — Terminology corrections (applied throughout this package)

Every statement of the provisional report affected by the mandated language is
listed here with its corrected form:

1. **Was:** "exact Helstrom error / exact trace distance" (spot-check
   `results.md` §2, §3; PR #2 comments).
   **Now:** *numerically converged truncated-Fock Helstrom estimate with
   certified truncation error* (the certificate is derived in
   `DERIVATION_NOTES.md` §3–4 and computed for every reported value).
2. **Was:** "best in-family" / "the equal-weight ansatz is not optimal, best
   at c_A ≈ 1.1" (spot-check `results.md` §3).
   **Now:** *improving candidate* until this package's direct exact-D
   optimization (§C4) — after which the optimum may be described as the
   *direct truncated-Fock-D optimum within the two-sector reweighting family,
   with stated numerical uncertainty*, never as a global detector optimum.
3. **Was:** "Replication passes / A-004 passes at spot-check level"
   (PR #2 comment title; `results.md` §1, §4).
   **Now:** *preliminary reproduction agrees with the paper's figures*;
   promotion to "replication" requires the Zenodo numerical comparison (§C3),
   which could not be executed from this environment.
4. **Was:** "the true minimum error … is 0.104" (PR #2 comment, "implication"
   paragraph).
   **Now:** *the truncated-Fock estimate of the minimum error is 0.104 with
   certified truncation error given below; subject to independent validation
   (K, G) and quadrature-error propagation (Stage 2)*.
5. **Was (Stage 0 spot-check, corrected already in the manifest):** covariance
   reconstruction error "2×10⁻⁷" — that was the *relative* figure; the
   absolute figure at `nmax=1400` is 3.4×10⁻⁵. Both are now reported per
   `nmax` in `results/convergence.json` (see §C5).

The spot-check directory `reviews/reviewer_1_spot_check/` is left frozen as
required; this package supersedes its wording.

---

## C1 — Reproducibility package

See `REPRODUCIBILITY.md` (environment pins, exact commands, runtimes, memory,
determinism statement) and `code/params.json` (machine-readable parameters).
Result-file hashes: `results/SHA256SUMS.txt`. No stochastic components; no
seeds needed.

---

## C3 — Zenodo comparison (via the archived notebook)

**Status: executed against the authors' archived Mathematica notebook**
(`01_source_paper/zenodo/…nb`, SHA-256 `498c12b9…a15f6`), which the project
lead committed after direct retrieval of DOI `10.5281/zenodo.20801173` was
blocked by this environment's network policy (CONNECT 403 to `zenodo.org`,
verified 2026-07-12 via both the egress proxy and the hosted fetch tool).
The notebook contains input cells only — no saved numerical outputs — so the
comparison was performed by **faithful translation and execution**
(`code/notebook_translation.py`): adaptive Gauss–Kronrod in k, 512-node
Gauss–Legendre in l (512 vs 1024 agreement 1.4×10⁻¹⁵), using the notebook's
own staged integration limits (ωmax0 = 20; ωmax = 40 → 2500 staged in a) and
its exact formulas.

**Notebook audit findings (formulas and conventions):**

1. `wIkUl` implements Eq. (30) with Mathematica `Power`, whose value for a
   negative real base is the **principal branch** — confirming the pipeline's
   left-sector convention *from the authors' own code* (independently of the
   x-space check, §C6.2).
2. The notebook asserts and uses **α′ = β′ "by symmetry"**; the pipeline's
   independently computed J_A ≡ J_B agrees exactly.
3. The covariance cells match paper Eqs. (13)–(14) and `core.covariance_pair`
   sign by sign (sigmaEnt = sigma − 2 sinh 2s · M with the same M).
4. The fidelity cell matches Eq. (15).
5. Parameters match: L = 1, 𝒩 = 6, ωcut = 1/(2L); packet spectra match
   Eq. (29) including the (𝒩+|l|L) prefactor and e^{∓il/a} position phases.
6. The paper's Figs. 4–6 sample the sweet-spot region at ΔaL = 5
   (aVals = {25, 30, 35, 40, 45, 50}); the golden-section refinement of this
   package is finer than anything the notebook evaluates.

**Numerical comparison (translation = independent quadrature reference):**

| aL | F(s=3), notebook method | F(s=3), production code *before* audit fix | after fix |
|---|---|---|---|
| 2.0 | 0.969563 | 0.969561 (Δ 2×10⁻⁶) | Δ 1.3×10⁻⁸ |
| 10.0 | 0.401906 | 0.401896 (Δ 1×10⁻⁵) | Δ 5.8×10⁻⁷ |
| 34.244 | 0.192348 | 0.199007 (**Δ 6.7×10⁻³**) | Δ 1.5×10⁻⁸ |
| 100.0 | 0.236360 | 0.301223 (**Δ 6.5×10⁻²**) | Δ 7.6×10⁻⁶ |

The pre-fix discrepancy is a genuine quadrature-design error of the
provisional code (§C6.3): the uniform k-grid over [Λ, 60·max(a,1)]
under-resolved the low-k region that dominates ⟨n̂⟩_U at large aL (Δ⟨n̂⟩_U up
to 1.0 at aL = 100). The fix (geometric k-grid, kmax = 25·max(a,1), same
point count) brings the production pipeline into ≤ 8×10⁻⁶ agreement with the
notebook-method reference across aL ∈ [2, 100]. **All headline numbers were
recomputed with the corrected grid; the provisional values carried a
systematic error of order 5×10⁻³ in F and D at the sweet spot** (claim table,
rows T2/T3/T5).

Residual C3 gap: the translation validates method-to-method agreement, but
executing the original notebook in Mathematica (any license) to pin reference
numbers from the authors' own kernel remains desirable; recommended as a
Stage 2 item or a project-lead action.

---

## C4 — Direct truncated-Fock-D optimization (magnitude × phase × acceleration)

**Method.** Coarse deterministic grid scan of the truncated-Fock trace
distance D (not fidelity, not QCB) over |c_A/c_B| ∈ [0.5, 2.0] step 0.05,
phase ∈ [0, π] step π/12, aL ∈ {30…40}, at `nmax=400`; then three rounds of
shrinking-grid local refinement at `nmax=800`; final candidates re-evaluated
at `nmax=2200` with certified truncation error; half-step grid-stability check
per `TOLERANCES.md`. Full numbers: `results/optimization.json`.

**Results (final, `nmax=2200`, certified, corrected quadrature):**

- source detector at its fidelity minimum (aL\* = 38.700):
  D = 0.7979891 ± 7.2×10⁻⁶ → **p = 0.1010055 ± 3.6×10⁻⁶**;
- **direct-D optimum of the two-sector family:** aL = 28.2 ± 0.3,
  |c_A/c_B| = 1.088 ± 0.006, phase = 0.065 ± 0.033:
  D = 0.8278211 ± 8.1×10⁻⁶ → **p = 0.0860895 ± 4.1×10⁻⁶**
  (−14.8 % relative to the source's best configuration; exceeds combined
  uncertainties by > 3 orders of magnitude);
- the direct-D optimum does **not** coincide with the fidelity/QCB working
  point: the D-maximal acceleration (≈ 28.2) differs from the F-minimal one
  (≈ 38.7) by ΔaL ≈ 10, and the optimal phase is small but resolved
  (ΔD = +4.1×10⁻⁴ over phase 0, vs certificate 8.4×10⁻⁵). The provisional
  candidate (mag 1.1, phase 0 at the F-min aL, p ≈ 0.094) was an improving
  candidate but not the family optimum;
- grid stability per `TOLERANCES.md`: half-step spread 3.2×10⁻⁴ in D with a
  flat aL direction; the objective near the optimum is tabulated in
  `results/optimization.json` (`grid_stability_half_step`).

**Scope guard:** the optimum is claimed only within the stated two-sector
reweighting family at (N=6, Λ=c/2L, s=3); nothing is claimed about spectral
reshaping, multi-mode detectors, or global optimality, and the source paper is
described as *not proven optimal*, not as "suboptimal", except in the strictly
family-relative sense established by the direct comparison.

---

## C5 — Fock truncation control

`results/convergence.json` tabulates, for `nmax ∈ {200 … 2200}` at the source
detector and refined sweet spot: traces of both truncated states, D(nmax),
p(nmax), the rigorous tail bounds ε₁, ε₂, the certified trace-distance error
√ε₁+√ε₂, and covariance-reconstruction errors in **both absolute and
relative** form (for `nmax ≤ 1400`, where the O(n³) check is affordable).

The mathematical error bound is derived in `DERIVATION_NOTES.md` §2–4:

- closed-form photon-number generating function
  G(z) = 2/√det[(1−z)σ+(1+z)𝟙] (derived; validated to 3×10⁻¹⁵);
- rigorous tail bound ε(n_max) ≤ min_z z^−(n_max+1) G(z) (Markov; validated
  conservative by factors ~20–75 on benchmarks);
- |D_true − D_trunc| ≤ √ε₁+√ε₂ via the gentle-measurement lemma (Winter 1999;
  Wilde, *QIT* 2nd ed., Lemma 9.4.2).

What remains uncertified: propagation of quadrature error in the overlap
integrals into σ (declared; Stage 2 scope).

---

## C6 — Integration and branch-convention audit

1. **Branch derivation:** `DERIVATION_NOTES.md` §1 derives the parity identity
   (w_{I,−κ}, u_{−λ}) = conj((w_{Iκ}, u_λ)) under the principal branch and
   explains why the physical Alice/Bob asymmetry lives in the packet position
   phases, not in the sector magnitudes.
2. **Decisive independent check:** the smeared overlaps were recomputed as
   direct t=0 Klein–Gordon x-space integrals (Abel-regularized at the horizon
   end), which are branch-independent by construction. Agreement with the
   spectral formula is ≤ 3×10⁻⁸ relative in both sectors across k ∈ {5,15,40},
   stable under integration-range/taper/step variations
   (`results/xspace_check.json`). A wrong left-sector branch would change
   those values by factors e^{2πκ/a} ∈ [2.5, 1500] — excluded.
3. **Quadrature sensitivity — material correction found and applied.** The
   doubling audit on the *provisional* grid exposed a real error: nk-doubling
   shifted D by +4.2×10⁻³ and kmax-doubling by −1.15×10⁻², dominated by the
   low-k region of the ⟨n̂⟩_U integrand (weight ~ a/2πk peaked at k → Λ),
   which a uniform dk = 0.5 grid under-resolved at large aL. The independent
   notebook-translation reference (§C3) confirmed the size and sign. The
   production grid was changed to geometric spacing with kmax = 25·max(a,1)
   (matching the authors' staged ωmax ≈ (16–23)·a), after which the doubling
   audit and the notebook reference agree at the ≤ 8×10⁻⁶ level
   (`results/sensitivity.json`, post-fix rerun). **This correction shifts the
   provisional headline values by ~5×10⁻³ (F) at the sweet spot**; corrected
   values in the claim table.
4. **IR cutoff:** Λ ∈ {0.4 … 0.6} scan in `results/sensitivity.json`
   documents smooth, non-singular dependence of F and D near the working
   point (Λ is a *model* parameter of the source construction, so this is a
   sensitivity statement, not an error bar).
5. **Acceleration refinement:** the fidelity sweet spot is re-located by
   golden-section search to tolerance 2×10⁻⁴ in ln(aL)
   (`results/convergence.json`), replacing the sparse-grid location of the
   provisional report; the direct-D optimization treats aL as a free variable
   near that point (§C4).
6. **Why agreement is not accidental phase cancellation:** the x-space check
   validates each smeared overlap *individually* (magnitude and phase) in each
   sector; the replication agreement then follows from validated inputs, and
   the limiting cases (aL→0: α→0, F→1; large-aL Unruh recovery; s=0 ⇒ F=1)
   are all reproduced.

---

## Claim table (mandated closing table)

Filled from `results/*.json`; see `RESULTS_SUMMARY.md` for the same numbers
in context.

| Provisional claim | Retained / corrected / withdrawn | Updated value or wording | Evidence |
|---|---|---|---|
| (T1) Paper Figs. 4–6 reproduced | **Corrected (wording + quadrature)** | "preliminary reproduction agrees with the paper's figures" after the k-grid correction (pre-fix curves were off by up to 6.5×10⁻² in F at aL = 100); method-level comparison against the authors' notebook executed via translation, ≤ 8×10⁻⁶ agreement | `results/replication.json`, `results/notebook_comparison.json`; §C3 |
| (T2) Sweet spot at aL = 34.375, F = 0.19901 | **Corrected (quadrature + refinement)** | **aL\* = 38.7005, F\* = 0.191240** (flat basin ≈ 35–50); provisional location was a quadrature artifact | `results/convergence.json`; §C3, §C6.3 |
| (T3) "Exact Helstrom" p = 0.1045 at source detector | **Corrected (terminology + quadrature + certification)** | "truncated-Fock estimate with certified truncation error": **p = 0.101005 ± 0.000004** at aL\* = 38.700, n_max = 2200 | `results/convergence.json`, `results/optimization.json` `final.source_at_fid_min`; §C2.1, §C5 |
| (T4) QCB p ≤ 0.1789 | **Corrected (quadrature)** | **p ≤ 0.173550** at the corrected working point; formula retained and benchmark-validated | `results/convergence.json` `qcb`; `results/tests_output.json` |
| (T5) c_A ≈ 1.1, phase 0 is "best in-family" (p ≈ 0.0943) | **Corrected (method + value)** | direct-D optimization moves the optimum to **(aL = 28.2 ± 0.3, \|c_A/c_B\| = 1.088 ± 0.006, phase = 0.065 ± 0.033), p = 0.086090 ± 0.000004**; the D-optimal aL differs from the F-minimal aL by ≈ 10; provisional point was an improving candidate only | `results/optimization.json`; §C4 |
| (T6) Equal-weight detector not optimal in-family | **Retained (now directly supported)** | −14.8 % in p vs the source's best configuration; exceeds all stated uncertainties by > 3 orders of magnitude | `results/optimization.json`; §C4 |
| (T7) Covariance error ~2×10⁻⁷ at nmax=1400 | **Corrected** | that was relative; absolute 3.0×10⁻⁵ (corrected pipeline); both metrics tabulated per n_max | `results/convergence.json` |
| (T8) Left-sector principal branch valid | **Retained (doubly supported)** | (i) authors' notebook uses Mathematica `Power` = principal branch; (ii) branch-independent x-space check ≤ 3.8×10⁻⁸ | `DERIVATION_NOTES.md` §1, §6a; `results/xspace_check.json` |
| (T9, new) Provisional quadrature adequate ("convergence-checked") | **Withdrawn** | the k-grid convergence check was inadequate (range-doubling, not resolution); corrected design validated against the notebook-method reference | §C6.3; `DERIVATION_NOTES.md` §6a |

## Prohibited-action compliance

No self-approval of the result as independent evidence; no spectral/multi-mode
optimization started; no manuscript title/abstract drafted; no black-hole
information-recovery claims. The words "exact", "optimal" and "replication"
appear in this package only inside quoted provisional claims or with the
mandated qualifiers.
