# O2b3 independent replication | X

- Reviewer X, OpenAI Codex (GPT-6 family, exact backend revision unconfirmed), 2026-12-17. New report.
- Task O2b3. Base krzysztofpiech/horizon-information @ 2358a025087a701378cbafccd91457544dc33ab8, branch claude/github-repo-access-hw6bmg.
- Coordinator reviewed 00_project/PROJECT_STATUS.md, reviews/optimization/tasks/O2B3_INDEPENDENT_REPLICATION.md, reviews/REVIEW_PROTOCOL.md and reviews/CHANGELOG_FOR_REVIEWERS.md. File names follow the specific task.
- Full frozen Michalski & Dragan arXiv:2512.24424v2 available, SHA-256 87c5fa3bb6d763a613de0cf4b89f4b50e33e36d25d20cdfce0d65176aca208f1. Tools used include GitHub connector, local PDF extraction and Python.
- Blinding limitation. The coordinator saw §5 and project status at intake. A separate worker started without chat history and received the frozen paper and task cut before §5. No reference numbers were sent to that worker. Blinding applies to the computational worker only. This is a separate implementation within one provider.

## Executive finding [derived]

All seven numerical comparisons pass. At 2200 levels, L1 lowers the equal-prior error by 0.0228804482 (22.6527% relative to SRC). Only the two prescribed detectors were evaluated. This conclusion concerns this fixed-background model and these parameters.

## Method [verified from source and derived]

The worker used Eqs. (10)–(35) of the frozen PDF, with N=6, cutoff 0.5, s=3 and c=L=1. SRC uses (38.7005,1,0) and L1 uses (4.7890625,1.8140625,2.638219114160645) for acceleration, weight ratio and phase. No prior implementation was used. The locked JSON (commit 0117c65951c3b5fab16fcf5ce73cf19e1d504dc2) contains the complex overlaps as real/imaginary pairs, Unruh populations, both covariances and diagnostics for both resolutions.

For y=log(2|l|), Ω=|k|/a, the two sectors reduce to Fourier integrals with opposite signs in Ωy and the same translation phase −|l|/a. The principal log on negative l contributes exp(πΩ) for negative k. Gamma reflection leaves the common squared weight 1/[2π(1−exp(−2πΩ))] including the Jacobian. Alice's bra carries the conjugate detector weight. The squared weight enters the norm and Unruh population. E and S denote entangled and separable covariances in vacuum-I units (13–14).

Composite Gauss–Legendre used eight y panels up to |l|=20 with 48 then 96 nodes each. Ω panels used 16 then 32 nodes each up to 96 then 192. Integration by parts at the sharp lower packet edge gives the leading squared-amplitude tail g(0)²/(2πΩmax) for normalized g in y. Higher terms and the Gaussian upper tail are not interval bounded.

F uses rationalized Eq. (15). For symplectic eigenvalue ν, let p=2/(ν+1), h=1−(1−p)^t. The trace of the state power is p^t/h and its normalized covariance is V(2/h−1)/ν. Multiplying the two traces at t and 1−t and dividing by sqrt(det(Vt+W1−t)) gives the half-bound. Only the scalar exponent defining Q/2 was minimized. Detector parameters were fixed.

The Gaussian Bargmann kernel generates Fock entries by differentiating its exponential quadratic. The recurrence removes and restores the squeezing phase. Even and odd Hermitian difference blocks give D as half the sum of absolute eigenvalues. Compression retains original levels 0 through nmax−1 without trace normalization. The CSV gives all six D values, traces and tails.

## Comparison [derived, relative to task §5 at 3000 levels]

|Point|F|Q/2|p at 1000|p at 1400|p at 2200|
|---|---:|---:|---:|---:|---:|
|SRC|0.1912399791|0.1735503348|0.1010057717|0.1010054720|0.1010054703|
|L1|0.1417126077|0.1371527281|0.0781252288|0.0781250234|0.0781250221|

|Computed minus reference|F|Q/2|p at 2200|
|---|---:|---:|---:|
|SRC|+9.08e−9|−5.24e−9|+5.67e−9|
|L1|+3.77e−8|+2.81e−8|+1.72e−8|
|Allowed absolute difference|1e−5|1e−5|2e−6|

Reduction differs from 0.0228804597 by −1.15e−8, within 2e−6. Positive eigenvalues passed for both states. Determinants (E,S) were (254.22,12312.77) and (97.33,8699.62). All projected errors fall inside the respective Fuchs–van de Graaf intervals [0.05034,0.21865] and [0.03678,0.18822] and below Q/2.

## Uncertainty and objections [derived, limitations uncertain]

Fine minus coarse changes in (F,Q/2,p at 2200) were (7.38e−9,5.12e−9,3.29e−9) for SRC and (5.21e−14,3.88e−14,1.02e−14) for L1. The coordinator ran the coarse Fock test after lock. These shifts measure sensitivity only. They do not explain all differences from §5. No rigorous total numerical uncertainty is claimed.

With omitted masses εE, εS, gentle measurement and the triangle inequality give 0 ≤ p_projected−p_full ≤ (√εE+√εS)/2 for exact compressions. At 2200 the estimated ceilings are 3.42e−7 and 2.58e−7 rounded upward. Actual 1400 to 2200 shifts are 1.74e−9 and 1.36e−9. The 55-digit photon generating function recurrence was checked at 80 digits using det[(1+z)I+(1−z)V] and all 12 tails agreed within 1e−10 relative. Both use the same analytic identity. Binary64 retained traces overshoot unity by up to 2.2e−14 at 2200, so direct trace subtraction is unreliable. The inequality is rigorous in exact arithmetic for fixed inputs. Floating-point computations and input quadrature lack directed rounding.

No blocking numerical objection found. Prior art and detector-class completeness were outside scope. Keep the claim restricted to this pair. Have the project lead review blinding provenance before changing the project-wide status.

```yaml
reviewer: X
stage: optimization
task: O2b3
verdict: proceed
actions:
  - id: X-A01
    priority: high
    target: 00_project/claims_register.md
    action: Review the locked artifact and record the two-point result.
    reason: Separate worker blinding from coordinator access.
  - id: X-A02
    priority: medium
    target: Eqs. (24)–(35)
    action: Enclose integration and endpoint remainders before claiming full certification.
    reason: Refinement alone gives no absolute guarantee.
```

REPLICATED
