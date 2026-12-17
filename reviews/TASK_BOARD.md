# Task board and the two-model verification rule

**Created:** 2026-12-17 by reviewer C (Claude), at the project owner's request.
**Base branch for all tasks:** `claude/github-repo-access-hw6bmg`.
Start every task by reading `00_project/PROJECT_STATUS.md`,
`reviews/CHANGELOG_FOR_REVIEWERS.md` and `reviews/REVIEW_PROTOCOL.md`.

## 1. Two-model verification rule (binding from 2026-12-17)

Every computational or mathematical result needs **two independent models**
before it may be cited as a project result.

1. **Producer.** The producer model computes or derives the result and
   commits it with code, parameters and environment.
2. **Verifier.** A second model from a **different provider** reproduces the
   result. The verifier must:
   - start from the task text and the source paper only;
   - write its own code or derivation, and never open the producer's code
     or numbers before step 3;
   - commit `<ID>_<TASK>_BLIND.*` **before** comparing.
3. **Comparison.** The verifier compares against the producer's committed
   values using the task's tolerance table, and ends with one verdict:
   `VERIFIED`, `VERIFIED WITH DISCREPANCIES` or `NOT VERIFIED`. Every
   discrepancy must be explained, not just reported.
4. **Machine-checked proof.** A Lean 4 proof that compiles against pinned
   Mathlib counts as an independent verifier for a mathematical statement,
   provided the formal statement is checked to match the informal one.
5. **Acceptance.** The project lead accepts. A model never accepts its own
   result, and a model that authored a result must declare that conflict
   when it reviews anything related to it.

Reviewer IDs:

| ID | model | ID | model |
|---|---|---|---|
| C | Claude | Z | GLM (Zhipu) |
| K | Kimi | M | Meta AI |
| G | Gemini | A | Astra |
| X | OpenAI Codex | | |

Branches: `ai/<ID>-<task-slug>-v01`. Outputs go only in your own directory.
A model that cannot push to GitHub returns a zip to the project owner.

## 2. Assignments

**Update 2026-12-17:**

- GLM (Z) is unavailable (no subscription). Its verifier roles are
  reassigned below; the verifier must still come from a different
  provider than the producer.
- **Astra (A) is now the coordinator.**
- The coordinator does not accept its own work. Acceptance of task A and
  of any task Astra produces stays with the project owner.

| Task | Producer | Verifier | Status |
|---|---|---|---|
| A — Stage 1 critical audit | A | (review task) | ready: `reviews/stage1/tasks/A_ASTRA_STAGE1_CRITICAL_AUDIT.md` |
| T1 — fix O2b2a diagnostic columns | K | C's O2b2 input check (exists) | ready |
| T2 — homodyne / heterodyne vs Helstrom | K | X (Codex); fallback G | ready |
| T3 — robustness in N, Λ, s | G | K (after T2) | wait for Astra's verdict if it is REFORMULATE |
| T4 — mathematical foundations (+ Lean 4) | M | X (Codex) or G, plus the Lean compiler | ready |

## 3. Task specifications

Common model for T2–T4 unless stated otherwise:

- N = 6, Λ = c/2L, s = 3, c = L = 1;
- detector ψ_R ∝ c_A ψ_A + c_B ψ_B, with c_B = 1 and
  c_A = mag·e^{i·phase};
- covariance convention σ_vac = 𝟙;
- fidelity F is the squared-overlap fidelity of the paper's Eq. (15);
- equal priors.

Points:

| id | aL | mag | phase |
|---|---|---|---|
| SRC | 38.7005 | 1 | 0 |
| L1 | 4.7890625 | 1.8140625 | 2.638219114160645 |

### T1 — Fix O2b2a diagnostic columns (K)

In `reviews/optimization/K_kimi/o2b2a_sensitivity/K_O2B2A_RESULTS.csv`, the
F, `qcb_half`, `nu_*` and `lam_*` columns of the 12 neighbour rows repeat
the centre's values. Recompute them, and publish a corrected
`K_O2B2A_RESULTS_v02.csv` with a short note. Do **not** overwrite v01.
Reference values for checking: `reviews/optimization/C_claude/o2b2/C_O2B2_INPUT_CHECKS.csv`.
Tolerance: 1×10⁻⁹.

### T2 — Realistic measurements: homodyne and heterodyne (K produces, Z verifies)

**Question.** How close do experimentally realistic Gaussian measurements
come to the Helstrom error at SRC and L1? This is the paper-content item
"Helstrom vs restricted measurements".

**Inputs.** Use the two 2×2 covariance matrices E (entangled) and S
(separable) for each point. Either take them from
`reviews/optimization/X_codex/o2b3/X_O2B3_BLIND.json`, which has been
verified by two models, or compute them yourself and show that they match
it to 1×10⁻⁸. Both states have zero mean.

**Compute, for each point:**

1. **Homodyne.** For each quadrature angle θ, the outcome is
   N(0, v_E(θ)) or N(0, v_S(θ)), with v(θ) = n_θᵀ σ n_θ / 2 and
   n_θ = (cos θ, sin θ); the vacuum variance is 1/2. Use the optimal
   likelihood-ratio test: two symmetric
   thresholds. The error is
   p_hom(θ) = ½[1 − TV(N(0, v_E), N(0, v_S))]. Minimize over θ ∈ [0, π)
   and report θ* and p_hom*.
2. **Heterodyne.** The outcomes are 2-D Gaussians with covariance (σ + 𝟙)/2
   in the same units. The error is
   p_het = ½[1 − TV] for these two 2-D zero-mean Gaussians. The optimal
   region is a conic, so integrate numerically to 1×10⁻¹⁰.
3. Compare with p_H (SRC 0.1010054646, L1 0.0781250049) and the fidelity
   bounds.
4. **Key question:** does L1 still beat SRC under homodyne and under
   heterodyne detection, and by how much?

**Tolerances (verifier vs producer):** p_hom* and p_het to 1×10⁻⁸; θ* to
1×10⁻⁴ rad. Each must satisfy p_H ≤ p_restricted, or the result is a fatal
error.

**Files:** `<ID>_T2_MEASURE.py`, `<ID>_T2_RESULTS.csv`,
`<ID>_T2_REPORT.md`, `<ID>_T2_ENVIRONMENT.md`; the verifier also
`<ID>_T2_BLIND.json`. Directory: `reviews/measurement/<ID>_<model>/t2/`.

### T3 — Robustness in N, Λ, s (G produces, K verifies)

**Question.** Is the ~23 % improvement specific to N = 6, Λ = 0.5, s = 3?

**Configurations.** Vary one parameter at a time from the baseline:
N ∈ {4, 8}, Λ ∈ {0.25, 1.0}, s ∈ {2, 4}. That gives six configurations,
plus the baseline as a control that must reproduce
p_H(SRC) = 0.101005 and p_H(L1) = 0.078125.

**Per configuration:**

1. Find the source working point: equal weights, aL minimizing F.
2. Run a covariance-level screen of the two-sector family over
   aL ∈ [2, 60], mag ∈ [0.5, 2.6] and periodic phase. Use phase wrapping,
   not clipping (see `reviews/optimization/C_claude/o2a2/`).
3. Compute the direct truncated-Fock Helstrom error at the source point
   and at the best screened point. Converge in nmax and report retained
   traces.
4. Report the relative improvement, the location of the best point, and
   whether it is interior to the domain.

**Tolerances (verifier):** p_H to 1×10⁻⁶. Best-point location: same basin
(ΔaL ≤ 0.5, Δmag ≤ 0.05, Δphase ≤ 0.1).

Directory: `reviews/robustness/<ID>_<model>/t3/`.

**Prohibited:** calling any point an "optimum".

### T4 — Mathematical foundations, formal derivations and Lean 4 (M produces, Z verifies; Lean optional but encouraged)

**Question.** Are the mathematical facts the certified result rests on
correct as used? Derive each item independently from first principles,
state its hypotheses precisely, and mark anything that is only assumed.

| # | statement | where it is used |
|---|---|---|
| D1 | Covariance matrices, paper Eqs. (13)–(14), from the decomposition of the detector operator (Appendix A): every sign, conjugation and factor of 2 | everything |
| D2 | Gaussian fidelity, Eq. (15), is the squared-overlap fidelity, and the Helstrom bounds (1 − √(1−F))/2 ≤ p_H ≤ √F/2 follow (Fuchs–van de Graaf) | bounds |
| D3 | For a zero-mean one-mode Gaussian state, G(z) = Tr[ρ z^{n̂}] = 2/√det[(1−z)σ + (1+z)𝟙], valid for 0 ≤ z < (λ_max + 1)/(λ_max − 1) | tail bound |
| D4 | P(n > N) ≤ z^{−(N+1)} G(z) for 1 < z < z_max (Markov) | tail bound |
| D5 | With P the projector onto n ≤ N and ε_i = Tr[(1−P)ρ_i]: \|D(ρ₁,ρ₂) − D(Pρ₁P, Pρ₂P)\| ≤ √ε₁ + √ε₂ (gentle measurement plus triangle inequality); state the exact version of the gentle-measurement lemma used | certification |
| D6 | \|Δp\| ≤ ½[√(1−F(σ_E, σ′_E)) + √(1−F(σ_S, σ′_S))] for covariance perturbations | quadrature budget |
| D7 | Left-sector branch identity: with the principal branch in Eq. (30), (w_{I,−κ}, u_{−λ}) equals the complex conjugate of (w_{Iκ}, u_λ) | overlaps |

**Lean 4 targets.** Mathlib must be pinned in `lakefile`/`lake-manifest`.
Ranked by feasibility:

1. D4 for a nonnegative summable sequence p_n with Σ p_n z^n = G < ∞;
2. the triangle-inequality steps in D5 and D6, given an abstract metric and
   the gentle-measurement and FvG bounds as hypotheses;
3. D3 in the thermal special case (geometric series).

Each Lean file must compile with `lake build`, contain no `sorry`, and have
a comment mapping the formal statement to the informal one.

**Files:** directory `reviews/formal/<ID>_<model>/t4/`, containing
`<ID>_T4_DERIVATIONS.md` (LaTeX/Markdown) and `lean/` for Lean files. The
verifier Z independently derives D1–D7 blind, then compares.

**Verdict per item:** `CORRECT AS USED` / `CORRECT WITH CAVEAT` / `INCORRECT`.

## 4. After each task

- Update `00_project/PROJECT_STATUS.md`: stage map and the open-problem
  list.
- Add an entry to `reviews/CHANGELOG_FOR_REVIEWERS.md`.
- The project lead records acceptance, as in
  `reviews/optimization/O2B3_ACCEPTANCE.md`.
