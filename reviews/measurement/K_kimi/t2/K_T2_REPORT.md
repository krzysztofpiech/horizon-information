# K / T2 — homodyne and heterodyne discrimination at SRC and L1

- **Reviewer ID:** K
- **Model/provider:** Kimi / Moonshot AI; exact deployed model version not exposed
- **Date:** 2026-12-17
- **Task identifier:** T2 — realistic measurements, producer report
- **Source files and versions reviewed:** `reviews/TASK_BOARD.md` at base commit `930a4c87832cb56bf43fad959c2610620999832a`; `reviews/optimization/X_codex/o2b3/X_O2B3_BLIND.json` (blob `1fde9a0f27c3549014f5f7c00339327ab7e8e40b`, file SHA-256 `513583b0f5838fd72d4a745fc2b19f2d1530643fd151e54390be5824a54ec449`)
- **Full source paper available:** the frozen paper was not needed; this computation uses only the task equations and the independently replicated covariance matrices
- **Tools used:** GitHub repository access; local Python 3.12.16, NumPy 2.4.4, SciPy 1.18.1 and mpmath 1.3.0; no other model's measurement implementation
- **Declared limitations:** ideal, noiseless one-mode measurements at fixed replicated covariances; no detector efficiency, dark counts or propagation model; numerical quadrature is convergence-checked, not interval-certified; producer result awaiting blind Z verification and project-lead acceptance
- **Record type:** new report

## 1. Executive verdict

**Derived and numerically verified within this producer task; not yet a two-model project result.** L1 still has lower discrimination error than SRC under both restricted measurements:

- **Homodyne:** the absolute reduction is **0.023316210435**, or **22.6973%** relative to SRC.
- **Heterodyne:** the absolute reduction is **0.006013634831**, or **4.8663%** relative to SRC.

Homodyne at its minimizing angle is close to Helstrom at both points. The heterodyne advantage of L1 remains positive but is much narrower than the Helstrom advantage.

## 2. Direct answers to the assigned questions

### 2.1 Results

| point | p_H | θ* (rad) | p_hom* | p_het | F | FvG lower | FvG upper | QCB/2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SRC | 0.101005464600 | 3.088581257318 | 0.102726941621 | 0.123577165895 | 0.191239979081 | 0.050344570555 | 0.218654967404 | 0.173550334759 |
| L1 | 0.078125004900 | 1.862266556193 | 0.079410731186 | 0.117563531063 | 0.141712607677 | 0.036780993394 | 0.188223675236 | 0.137152728084 |

Angles are reported modulo π. The likelihood-ratio thresholds and outcome variances at θ* are included in `K_T2_RESULTS.csv`.

### 2.2 Gap to Helstrom

| point | p_hom* − p_H | p_het − p_H | homodyne excess / p_H | heterodyne excess / p_H |
|---|---:|---:|---:|---:|
| SRC | 0.001721477021 | 0.022571701295 | 1.7043% | 22.3470% |
| L1 | 0.001285726286 | 0.039438526163 | 1.6457% | 50.4813% |

The required inequalities **p_H ≤ p_hom*** and **p_H ≤ p_het** hold at both points. All four restricted-measurement errors also lie numerically inside the corresponding Fuchs–van de Graaf intervals and below QCB/2. Those fidelity and QCB bounds constrain unrestricted Helstrom error; their numerical containment of a restricted-measurement error is not used as a proof.

### 2.3 Homodyne method

**Derived.** For n_θ = (cos θ, sin θ), the outcome variances are v_E = n_θᵀEn_θ/2 and v_S = n_θᵀSn_θ/2. Writing v_< and v_> for the smaller and larger variance, the symmetric likelihood-ratio threshold t satisfies

\[
t^2=\frac{v_<v_>\ln(v_>/v_<)}{v_>-v_<},\qquad
p_{\rm hom}=\frac12\left[\operatorname{erfc}\frac{t}{\sqrt{2v_<}}+
\operatorname{erf}\frac{t}{\sqrt{2v_>}}\right].
\]

The limiting case v_E = v_S gives p_hom = 1/2. The implementation scans 4096 angles, refines every coarse local minimum over the periodic domain, and checks the selected value by direct numerical integration of the two densities.

### 2.4 Heterodyne method

**Derived.** With A = (E+I)/2 and B = (S+I)/2, the E-favoured log-likelihood region is the conic

\[
x^T(B^{-1}-A^{-1})x > \ell,\qquad \ell=\ln(\det A/\det B).
\]

In polar coordinates, define q_A(u) = uᵀA⁻¹u and q_B(u) = uᵀB⁻¹u. Each radial Gaussian integral is elementary; only a one-dimensional angular integral remains. The implementation splits the integration at the conic roots and evaluates TV with mpmath at 50 and 70 decimal digits. The absolute changes in p_het were 4.40×10⁻⁵² for SRC and 1.34×10⁻⁵¹ for L1. A separate direct-Bayes-error angular quadrature agreed within 2.8×10⁻¹⁷ at both points.

### 2.5 Key comparison

| measurement | SRC error | L1 error | SRC − L1 | relative reduction |
|---|---:|---:|---:|---:|
| Helstrom reference | 0.101005464600 | 0.078125004900 | 0.022880459700 | 22.6527% |
| Homodyne | 0.102726941621 | 0.079410731186 | 0.023316210435 | 22.6973% |
| Heterodyne | 0.123577165895 | 0.117563531063 | 0.006013634831 | 4.8663% |

Thus the answer is **yes for both measurements**, with the qualification that heterodyne preserves only a modest advantage.

## 3. Fatal objections

None identified in this computation. In particular, no restricted-measurement error falls below the supplied Helstrom reference. This does not replace blind verification by Z.

## 4. Nonfatal objections

1. The measurement model is idealized; experimental loss and detector noise can change the gaps.
2. The calculation is conditional on the replicated E/S matrices and does not reassess the underlying detector physics.
3. The supplied Helstrom references are task inputs; T2 does not independently recompute the truncated-Fock values.
4. Extra digits in the CSV support numerical reproduction and do not imply physical accuracy beyond the input matrices.

## 5. Corrections to project documents

None proposed within T2. The separate T1 correction is stored in `reviews/optimization/K_kimi/o2b2a_sensitivity/`.

## 6. Prior-art threats

Not assessed; literature review was outside this task.

## 7. Proposed tests/calculations

1. Z must independently reproduce θ*, p_hom* and p_het blind, using the task tolerances.
2. After the two-model comparison, evaluate homodyne and heterodyne efficiency/dark-count robustness if experimental performance is to be claimed.

## 8. Minimal publishable result

After blind verification and project-lead acceptance: “At the fixed replicated covariance matrices, optimized-angle ideal homodyne gives p = 0.10272694 at SRC and 0.07941073 at L1, while ideal heterodyne gives 0.12357717 and 0.11756353, respectively. L1 therefore retains a lower error under both restricted measurements.” Do not describe any detector point as an optimum.

## 9. Confidence and limitations

Numerical confidence is high: the homodyne analytic threshold passed direct quadrature checks below 4.2×10⁻¹⁷, heterodyne agreed across precision levels and an independent direct-error implementation, and all physical ordering constraints passed. Confidence in experimental relevance is narrower because the measurement model excludes imperfections. This remains a producer result until Z verifies it.

## 10. Machine-readable action list

```yaml
reviewer: K
stage: measurement
task: T2
verdict: proceed
actions:
  - id: K-T2-01
    priority: blocking
    target: reviews/measurement/K_kimi/t2/K_T2_RESULTS.csv
    action: Z independently computes and commits Z_T2_BLIND.json before comparing theta_hom_star_rad, p_hom_star and p_het with this producer output.
    reason: The two-model rule requires blind verification by a different provider.
  - id: K-T2-02
    priority: high
    target: reviews/measurement/K_kimi/t2/K_T2_REPORT.md
    action: Project lead records acceptance only after Z's comparison reaches an acceptable verdict and all discrepancies are explained.
    reason: A producer cannot accept its own result.
```
