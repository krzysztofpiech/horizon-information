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

## C3 — Zenodo comparison

**Status: could not be executed from this environment; required data listed
below.** Retrieval of DOI `10.5281/zenodo.20801173` was attempted on
2026-07-12 via (i) the container's egress proxy (`zenodo.org:443` —
CONNECT denied 403, same policy class as `arxiv.org`) and (ii) the hosted
fetch tool (HTTP 403). This is an environment network-policy limitation, not
a data-availability problem.

What the comparison needs, once the data are available:

- numerical fidelity curves F(aL) for s = 1, 2, 3 (paper Fig. 4);
- the Unruh-occupation curve (paper Fig. 5);
- the error-bound curves for s = 3 (paper Fig. 6);
- if present: the covariance-matrix entries or the overlap integrals
  (α, α′, β, β′, ⟨n̂⟩_U) at tabulated aL values, which would allow a much
  sharper diagnosis than curve-level comparison.

**Proposed remedy:** commit the Zenodo files to
`01_source_paper/archive/data/` with checksums, exactly as was done for the
source PDF; `code/run_all.py` then needs only a small comparison stage (the
hook is trivial to add since all our curves are already saved as JSON on the
same aL grid). Until then, every reproduction statement in this package
remains at the *preliminary reproduction against figures* level, per the
mandated terminology.

---

## C4 — Direct truncated-Fock-D optimization (magnitude × phase × acceleration)

**Method.** Coarse deterministic grid scan of the truncated-Fock trace
distance D (not fidelity, not QCB) over |c_A/c_B| ∈ [0.5, 2.0] step 0.05,
phase ∈ [0, π] step π/12, aL ∈ {30…40}, at `nmax=400`; then three rounds of
shrinking-grid local refinement at `nmax=800`; final candidates re-evaluated
at `nmax=2200` with certified truncation error; half-step grid-stability check
per `TOLERANCES.md`. Full numbers: `results/optimization.json`.

**Results (final, `nmax=2200`, certified):** see the claim table at the end —
placeholders here are filled from `results/optimization.json`:

- source detector at its fidelity minimum: D and p with certified error;
- direct-D optimum within the two-sector family: (|c_A/c_B|, phase, aL),
  D and p with certified error;
- agreement/disagreement between the exact-D optimum and the fidelity/QCB
  optimum, and whether the improvement exceeds combined numerical
  uncertainty.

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
3. **Quadrature sensitivity:** doubling each of nl, nk, kmax_fac, lspan
   changes (α, β, ⟨n̂⟩_U, F, D) by the amounts tabulated in
   `results/sensitivity.json` (see claim table).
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
| (T1) Paper Figs. 4–6 reproduced | **Corrected (wording)** | "preliminary reproduction agrees with the paper's figures"; Zenodo comparison blocked from this environment, data request filed | `results/replication.json`; §C3 |
| (T2) Sweet spot at aL = 34.375, F = 0.19901 | **Corrected (refined)** | golden-section refinement; see `results/convergence.json` `aL_star`, `F_star` | §C6.5 |
| (T3) "Exact Helstrom" p = 0.1045 at source detector | **Corrected (terminology + certification)** | "truncated-Fock estimate with certified truncation error"; value confirmed at `nmax=2200` within certificate; see `results/optimization.json` `final.source_at_fid_min` | §C2.1, §C5 |
| (T4) QCB p ≤ 0.1789 | **Retained** | unchanged formula; re-evaluated at refined sweet spot | `results/convergence.json` `qcb` |
| (T5) c_A ≈ 1.1 is "best in-family" | **Corrected (method + terminology)** | direct D optimization over (mag, phase, aL) at `nmax=800→2200`; result in `results/optimization.json` `final.optimum`; described as direct-D optimum of the two-sector family with stated uncertainty | §C4 |
| (T6) Equal-weight detector not optimal in-family | **Retained (now properly supported)** | improvement exceeds certified numerical uncertainty (see `results/optimization.json`) | §C4 |
| (T7) Covariance error ~2×10⁻⁷ at nmax=1400 | **Corrected** | that was relative; absolute 3.4×10⁻⁵; both now tabulated per nmax | `results/convergence.json` |
| (T8) Left-sector principal branch valid | **Retained (now properly supported)** | derivation + branch-independent x-space check at ≤3×10⁻⁸ | `DERIVATION_NOTES.md` §1; `results/xspace_check.json` |

## Prohibited-action compliance

No self-approval of the result as independent evidence; no spectral/multi-mode
optimization started; no manuscript title/abstract drafted; no black-hole
information-recovery claims. The words "exact", "optimal" and "replication"
appear in this package only inside quoted provisional claims or with the
mandated qualifiers.
