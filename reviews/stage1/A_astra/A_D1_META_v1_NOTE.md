# D1 | Coordinator check of M v1

Reviewer A, OpenAI Codex (exact backend unconfirmed), 17 December 2026. New technical addendum to Stage 1, not a decision on T4. Conflict disclosed: A wrote the earlier phase audit and coordinated X. M worked from the supplied source definitions only, not the full paper. A has the full frozen Michalski–Dragan arXiv:2512.24424v2. Tools: GitHub, Python 3.12.16 standard library. No independent formal proof or author clarification.

## Provenance [verified from source]

The owner supplied M's first answer and indicated that the second prompt had already been sent. I archived the exact supplied bytes before this comparison at [81ac240](https://github.com/krzysztofpiech/horizon-information/blob/81ac24099f5bfaa2286fe7d5705c985f51d48b36/reviews/formal/M_meta/t4/M_T4_D1_BLIND_v1.md), SHA-256 6cf1800d488eb7739184cc7a668a5a1c3c8157579508eda2301eb50a7e372ac3. This is a coordinator-side archive, not evidence that a remote commit preceded the second prompt. M reports no prior access to the comparison equations. A's derivation was already archived at d7ef767. M v2 and the independent review are pending.

## Finding [derived]

M §§1.2 and 5 give K = +sinh(s)cosh(s) for the positive coefficients in (6). M's separable matrix agrees with (14). Write U = αβ + α′β′ and F = α*β′ + β*α′ as in M §4.1 (here F is not fidelity). M obtains the three independent entries of E−S in xx, xp, pp order as 4K times (Re(F+U), Im U, Re(F−U)). Expanding (13) gives the negative of that vector at unchanged coefficients. Therefore E from M equals 2S minus E from (13). This supports the sign concern, conditional on definitions supplied. It does not determine author intent or validate numerical rankings.

## Direct check [derived]

Run `python3 A_D1_CHECK.py` in this folder. See [output](A_D1_CHECK.txt) and [code](A_D1_CHECK.py). The test applies annihilation and creation operators to a number-state sum for E and two independently purified thermal inputs for S. Covariances come from real Gram matrices of the quadrature vectors. The main test retains 80 amplitudes per input at s = asinh(1), with 64-term checks for phases 0, π/2 and π and five seeded random pairs of squeezing and phase per detector. The coefficient sets are algebraic tests, not asserted to be Rindler modes. Tolerance 1e−11, no interval certification.

The balanced mode interchanges its diagonal variances, a difference removable there by rotation. In M §6.3 the traces are 9.9142135624 (direct) and 7.0857864376 (13), with determinants 15.9944805153 and 9.6305194847. Even the determinant changes. A common quadrature rotation cannot implement that change. Changing the squeezing phase by π at fixed overlaps reproduces (13) in these tests.

## Corrections requested from M [derived]

- Line 163, “identyczne wszystkie momenty zachowujące liczbę cząstek”, must be restricted to the number-conserving second moments. For mean occupation N, the fourth-order expectation of n_a n_b is 2N²+N in E and N² in S.
- Lines 402 and 472 use the conjugate of F defined at line 224. In §6.3 F = (1+3i)/8. For (β, β′) multiplied by exp(iφ), F becomes exp(iφ) α*β′ + exp(−iφ) β*α′. The correction does not change Re F for real K. It matters for general complex K. A physical implementation must also account for the orthogonal sector when changing phases.
- Rounding in §6.3 and §7.3: Re of the E second anomalous moment is about 0.601727, E_xx rounds to 6.161 and its least eigenvalue to 2.028. The exact real-K formulas survive.
- The division by tanh(s) in §1.2 is for s>0, with s=0 handled separately.

Preserve v1. Request an addendum only after the next blind response is fixed. Keep D1 open for review and owner decision. No other tasks are accepted here.
