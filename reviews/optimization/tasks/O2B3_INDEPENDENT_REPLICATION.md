# O2b3: independent end-to-end replication of L1 and the source detector

**Assign to:** any model except C (Claude), e.g. K (Kimi) or G (Gemini).
**Written by:** reviewer C, 2026-12-17.
**Branch:** create `ai/<ID>-o2b3-independent-replication-v01` from
`claude/github-repo-access-hw6bmg`. Gemini cannot push: it returns
`<ID>_O2B3.zip` to the project owner instead.
**Output directory:** `reviews/optimization/<ID>_<model>/o2b3/`

## Purpose

O2b2 certified that detector L1 has a lower Helstrom error than the source
paper's detector. All numbers so far share one implementation of the physics
(the frozen Stage 1A core). This task checks them with a **genuinely
independent implementation**. It is the condition for promoting the result
from provisional to verified.

## Independence rule (binding)

1. Write your own code from the paper's equations: frozen PDF
   `01_source_paper/archive/Michalski_Dragan_2026_arXiv_2512.24424v2.pdf`,
   Eqs. (10)–(35) for overlaps and covariances, Eq. (15) for fidelity.
2. Do **not** import or copy `frozen_core_s1a.py`, `core.py` or any other
   Claude or Kimi code.
3. Use a different quadrature strategy than the frozen code (that code uses
   trapezoid rules on a geometric k grid and a linear l grid). For example,
   use adaptive Gauss–Kronrod or Gauss–Legendre on subintervals.
4. Use a different Fock construction. For example: closed-form Fock matrix
   elements of a squeezed thermal state, or a Wigner-function/characteristic-
   function route. Projecting from an enlarged space is acceptable only if
   the state is built by your own routine.
5. Write your blind results file **before** opening the reference values in
   §5, and commit it (or include it in the zip) as a separate file.

## Points

| id | aL | \|c_A/c_B\| | phase |
|---|---|---|---|
| SRC | 38.7005 | 1 | 0 |
| L1 | 4.7890625 | 1.8140625 | 2.638219114160645 |

Model: N = 6, Λ = 1/2 (units c = L = 1), s = 3, c_B = 1, c_A = mag·e^{i·phase}.
The detector mode is the two-sector reweighting of the paper's Eq. (23):
weight c_A on the left-moving (Alice) sector and c_B on the right-moving
(Bob) sector, normalized to unit Klein–Gordon norm.

Convention notes (all verified in Stage 1A):

- the left-sector factor (l/a)^{ik/a} in Eq. (30) uses the **principal
  branch** of the logarithm, as in the authors' Mathematica notebook
  (`01_source_paper/zenodo/`);
- the fidelity F is the squared-overlap convention of Eq. (15), so that
  (1 − √(1−F))/2 ≤ p_H ≤ √F/2;
- the covariance convention is σ_vac = 𝟙.

## Required outputs (per point)

1. Overlaps α, α′, β, β′, ⟨n̂⟩_U and both 2×2 covariance matrices.
2. Fidelity F and the corrected Gaussian quantum Chernoff bound Q/2.
3. Trace distance D and p_H = (1 − D)/2 at nmax ∈ {1000, 1400, 2200}.
4. A truncation-error estimate:
   - retained traces;
   - convergence across the cutoffs;
   - if possible, a rigorous tail bound.
5. A quadrature convergence check: at least one 2× refinement.
6. Physicality checks: σ positive definite, det σ ≥ 1, p_H within the
   Fuchs–van de Graaf interval, p_H ≤ Q/2.

## Files to create

- `<ID>_O2B3_REPLICATE.py`: the independent code.
- `<ID>_O2B3_BLIND.json`: results written before comparison.
- `<ID>_O2B3_RESULTS.csv`
- `<ID>_O2B3_REPORT.md`: identity header per `reviews/REVIEW_PROTOCOL.md`,
  method, results, comparison, verdict.
- `<ID>_O2B3_ENVIRONMENT.md`

## Acceptance tolerances

| quantity | tolerance |
|---|---|
| F | 1×10⁻⁵ |
| Q/2 | 1×10⁻⁵ |
| p_H at the largest converged cutoff | 2×10⁻⁶ |
| reduction p_H(SRC) − p_H(L1) | 2×10⁻⁶ |

## 5. Reference values — open only after writing the blind file

| id | F | Q/2 | p_H (nmax = 3000, certified) |
|---|---|---|---|
| SRC | 0.19123997 | 0.17355034 | 0.1010054646 |
| L1 | 0.14171257 | 0.13715270 | 0.0781250049 |

Source: `reviews/optimization/C_claude/o2b2/C_O2B2_REPORT.md`.

## Verdict (end the report with exactly one)

- `REPLICATED`: all tolerances met.
- `REPLICATED WITH DISCREPANCIES`: the qualitative result survives
  (L1 < SRC by more than 0.02), but a tolerance is missed; explain why.
- `NOT REPLICATED`: the result does not survive.

## Prohibited

- Do not search for new candidates.
- Do not run any optimization.
- Do not claim an optimum.
- Do not claim anything about black-hole information.
