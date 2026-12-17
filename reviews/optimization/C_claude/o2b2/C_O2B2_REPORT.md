# C_O2B2 — Certification of the O2b1 best-ranked candidate

- Reviewer ID: C (Claude, Anthropic; session model `claude-opus-5-5`)
- Date: 2026-12-17
- Branch: `claude/github-repo-access-hw6bmg` (brought up to date with
  `ai/K-o2b2a-local-direct-d-sensitivity-v01`; see `C_O2B2_ENVIRONMENT.md`)
- Document type: new report (computational certification stage)
- Source paper available: yes (frozen PDF in `01_source_paper/archive/`)
- Tools: Python + numpy/scipy/mpmath; frozen Stage 1A physics core,
  SHA-256 `31c926fc…ce26ea`, verified at load time
- Evidence labels follow `reviews/REVIEW_PROTOCOL.md`

## 1. Scope

No project-lead task file existed for this stage; the scope below was set by
reviewer C on the project owner's instruction to proceed to the next stage,
following issue #6 items 7–8 and the K3 audit's "next step".

In scope: certify the direct-D Helstrom estimate of the O2b1 best-ranked
candidate L1 (with runner-up L2) against the canonical source control SRC,
and report truncation, covariance-quadrature and optimizer-location errors
separately.

Out of scope: any new candidate search, continuous optimization, change of
the detector family, physical parameters or formulas, the independent
end-to-end replication (issue #6 item 9 — must be done by another model),
the Stage 1 formalization, and any manuscript text.

Points (coordinates copied verbatim from O2b1 `points.json`):

| id | aL | \|c_A/c_B\| | phase |
|---|---|---|---|
| L1 | 4.7890625 | 1.8140625 | 2.638219114160645 |
| L2 | 4.6640625 | 1.8640625 | 2.711281997314977 |
| SRC | 38.7005 | 1 | 0 |

Model: N = 6, Λ = c/2L, s = 3, c = L = 1. Production quadrature: geometric k
grid, nk = 4000, nl = 6000, kmax_fac = 25, lspan = 9.

## 2. Input verification

**O2b1 reproduction [verified].** Recomputing the O2b1 reference values in a
fresh environment with the same (direct truncated) construction reproduces
them to machine precision: L1 and L2 at nmax = 1400 differ by
−1.7×10⁻¹⁶ and −1.1×10⁻¹⁶; SRC at nmax = 1000 by +2.2×10⁻¹⁶.

**O2b2a (Kimi) sensitivity table [correction of an earlier record].** All 14
rows of `K_kimi/o2b2a_sensitivity/K_O2B2A_RESULTS.csv` were recomputed
(`C_O2B2_INPUT_CHECKS.csv`):

- the objective `p_600` is correct in every row (largest difference
  3.8×10⁻¹¹, i.e. rounding to the 10 reported digits); the verdict "both
  centers locally stationary on the tested cross" therefore stands;
- the diagnostic columns `F`, `qcb_half`, `nu_ent`, `nu_sep`, `lam_min_*` of
  all 12 neighbour rows were **not computed for those points**: they repeat
  the centre's values (rounded), and the two `aL` rows share one value. The
  true fidelities differ from the reported ones by 2.3×10⁻⁵ to 3.4×10⁻⁴
  (e.g. L1 `a_minus`: reported 0.14212116, recomputed 0.14242450).

Recommendation: record the O2b2a diagnostic columns as defective in its
project audit; no conclusion of O2b2a depends on them.

## 3. Method correction: exact projections for the certificate [derived + verified]

The gentle-measurement certificate bounds |D(ρ₁,ρ₂) − D(Pρ₁P, Pρ₂P)| for the
**exact** projections PρP. The construction used in Stage 1A and O2b1 builds
the squeezed thermal state directly in the truncated space
(`gaussian_rho_fock(σ, nmax)`), which is not exactly PρP: the truncated
squeeze generator differs from the true one at the cutoff edge.

Here every state is built in an enlarged space (nmax + 600) and projected to
nmax. Checks (`results/fock.json`):

- direct truncated build vs exact projection at nmax = 1400: Δp = 1.3×10⁻⁹
  (L1), 9.9×10⁻¹⁰ (L2), 7.9×10⁻¹⁰ (SRC) — small, but outside the
  certificate's hypotheses, so earlier "certified" values were certified up
  to this construction effect;
- projection margin 600 vs 1200 at nmax = 3000: Δp ≤ 6×10⁻¹⁵ — the
  projections are exact to machine precision.

The conclusions of Stage 1A and O2b1 are unaffected (the effect is ~10⁻⁹),
but all certified values below use the exact-projection construction.

## 4. Fock-truncation certification [derived; rigorous given σ]

Certified half-width on p = (√ε_ent + √ε_sep)/2, with ε from the
generating-function Markov bound (`DERIVATION_NOTES.md` §2–4 of Stage 1A).
Full table: `C_O2B2_FOCK.csv`.

| point | nmax | p | certified half-width |
|---|---|---|---|
| L1 | 1400 | 0.078125006229 | 3.2×10⁻⁴ |
| L1 | 2200 | 0.078125004882 | 2.7×10⁻⁶ |
| L1 | 2600 | 0.078125004882 | 2.5×10⁻⁷ |
| L1 | 3000 | **0.078125004882** | **2.3×10⁻⁸** |
| L2 | 3000 | **0.078157139895** | **1.7×10⁻⁸** |
| SRC | 3000 | **0.101005464595** | **2.7×10⁻⁸** |

All assertions held at every cutoff: retained traces ≤ 1, p ≤ Q/2 within the
tail allowance, D inside the Fuchs–van de Graaf interval.

## 5. Covariance-quadrature propagation [derived; rigorous relative to the refined references]

For each refined grid, the covariance pair (σ′_ent, σ′_sep) is compared with
the production pair. The p shift is bounded rigorously by the triangle
inequality for trace distance and the Fuchs–van de Graaf upper bound:

  |Δp| ≤ ½[√(1 − F(σ_ent, σ′_ent)) + √(1 − F(σ_sep, σ′_sep))],

with the Gaussian fidelity evaluated in 50-digit arithmetic (the standard
double-precision formula is cancellation-limited at 1 − F ~ 10⁻¹⁴). The
observed shift is the direct-D difference at nmax = 1400. Full table:
`C_O2B2_QUADRATURE.csv`.

| point | refined grid | max\|Δσ\| | rigorous bound on \|Δp\| | observed Δp |
|---|---|---|---|---|
| L1 | 2× points (12000/8000) | 3.4×10⁻⁵ | 1.2×10⁻⁷ | 1.3×10⁻⁸ |
| L1 | 2× k range (kmax_fac 50, nk 8000) | 2.9×10⁻⁵ | 1.0×10⁻⁷ | 1.2×10⁻⁸ |
| L1 | 2× l range (lspan 18, nl 12000) | 4.7×10⁻⁹ | 1.5×10⁻¹⁰ | 3.5×10⁻¹² |
| L2 | 2× points | 3.4×10⁻⁵ | 1.2×10⁻⁷ | 1.3×10⁻⁸ |
| SRC | 2× points | 7.0×10⁻⁵ | 2.2×10⁻⁷ | 4.4×10⁻⁹ |

These agree with the independent K3 piecewise-grid cross-check (observed
1.6×10⁻⁸ at L1, 2.8×10⁻⁷ at SRC). **Limitation [declared]:** the bound is
rigorous for the difference between production and refined covariance
matrices; the refined matrices are themselves not interval-certified, so the
quadrature component remains a convergence-based estimate, not a proof.

## 6. Local direct-D model and location [diagnostic]

A full 3×3×3 stencil (steps aL 0.0625, mag 0.0125, phase 0.025; scaled
coordinates u) around L1 and L2 at nmax = 1000, with a 10-coefficient
quadratic least-squares model (`C_O2B2_STENCIL.csv`, `results/stencil.json`):

| | L1 | L2 |
|---|---|---|
| Hessian eigenvalues (p per u²) | 1.5×10⁻⁶, 9.4×10⁻⁶, 9.3×10⁻⁴ | 1.6×10⁻⁶, 9.0×10⁻⁶, 9.6×10⁻⁴ |
| positive definite | yes | yes |
| best of 27 stencil points | the centre | the centre |
| model minimiser u* | (−0.21, 0.55, 0.82), inside stencil | (2.5, −4.8, −2.7), outside |
| predicted gain at u* | 1.3×10⁻⁶ | 3.2×10⁻⁵ |
| direct p at u*, relative to centre | **+2.2×10⁻⁶ (worse)** | −2.6×10⁻⁵ (better) |
| fit residual max | 9.6×10⁻⁶ | 1.0×10⁻⁵ |

Findings:

1. **L1 is locally stationary at the resolution of this test.** It is the
   best of its 27 stencil points, and the one-step model prediction does
   not improve on it. This extends O2b2a's one-axis cross to all diagonal
   directions.
2. **The landscape is a strongly anisotropic, nearly flat valley.** Two
   Hessian eigenvalues are 100–600 times smaller than the third. The
   flattest direction, (−0.37, 0.73, 0.58) in (aL, mag, phase) step units,
   is the aL↓/mag↑/phase↑ valley first seen at the covariance level in
   O1–O2a2. Along it, p changes by only ~10⁻⁶ per stencil step. The fit
   residuals (~10⁻⁵) exceed these changes, so a quadratic model cannot
   locate the valley floor more precisely than the stencil itself.
3. **L2's model points back to L1.** Its minimiser (4.82, 1.803, 2.643) lies
   next to L1, and the direct value there is still ~6×10⁻⁶ above L1's at
   the same cutoff. The two candidates are mutually consistent samples of
   one valley, with L1 the lower.

Location statement: no point within the tested neighbourhood improves on L1.
Within the flat valley, an improvement of a few ×10⁻⁶ cannot be excluded. The
exact location of the valley minimum is not determined, and none is claimed.

## 7. Error budget and result

| component | L1 | SRC | status |
|---|---|---|---|
| p (nmax = 3000, exact projection) | 0.0781250049 | 0.1010054646 | — |
| Fock truncation | 2.3×10⁻⁸ | 2.7×10⁻⁸ | certified given σ |
| projection construction | 6×10⁻¹⁵ | 1×10⁻¹⁶ | verified |
| covariance quadrature | 1.2×10⁻⁷ | 2.2×10⁻⁷ | rigorous vs refined grids; convergence-based overall |
| **total (conservative sum)** | **1.4×10⁻⁷** | **2.5×10⁻⁷** | |
| optimizer location (L1 only) | ≲ few×10⁻⁶ below L1 not excluded | n/a | diagnostic; affects only "best located" claims |

**Result.** At the stated detector configuration L1, in the stated model:

  p_H(L1) = 0.0781250 ± 0.0000002, p_H(SRC) = 0.1010055 ± 0.0000003,

an absolute reduction of **0.0228805** (**22.65 %** relative), which exceeds
the combined conservative error 3.9×10⁻⁷ by a factor of about 6×10⁴.

Note [uncertain, flagged for transparency]: p_H(L1) − 5/64 = 4.9×10⁻⁹, below
the error bar. L1 is not a distinguished point (neighbouring valley points
differ by ~10⁻⁶), so this coincidence carries no meaning and must not be
used.

## 8. What this does not establish

- No exact, family-wide or global optimum. The valley is nearly flat, and
  the location of its minimum is not determined.
- Quadrature is not interval-certified (§5).
- Only one configuration (N = 6, Λ = c/2L, s = 3) has been studied.
- The physical interpretation of the low-acceleration family is open: at
  aL ≈ 4.8, Alice's packet centre lies only ≈ 0.21 L behind the horizon for
  a packet of width L. This is Stage 1 / issue #3 work.
- No independent end-to-end replication: K3 was independent only at the
  k-grid level.
- No black-hole information-recovery claim of any kind.

## 9. Recommended next steps

1. Independent finalist-only replication of L1 and SRC by another model
   (issue #6 item 9). Required for promotion to a verified result.
2. Project audit of O2b2a's diagnostic columns (§2).
3. Stage 1 formalization (issue #3): detector classes C_alg / C_op, the
   distinguishability hierarchy, and the physical interpretation of the
   low-acceleration valley.
4. Paper-content items from the Stage 0 minimal target:
   - homodyne/heterodyne performance at L1 and SRC;
   - robustness in N, Λ and s;
   - an updated literature search.

## 10. Verdict

**L1 CERTIFIED BELOW SOURCE**

Required wording: *the best-ranked O2b1 candidate L1 has a Helstrom error
certified (truncation) and quadrature-checked below the canonical source
detector, p_H = 0.0781250 ± 2×10⁻⁷ versus 0.1010055 ± 3×10⁻⁷, a 22.65 %
reduction within the two-sector reweighting family at N = 6, Λ = c/2L, s = 3.*
"Optimum" remains prohibited.
