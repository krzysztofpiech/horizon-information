# D1 | Review of M's second response and phase test

Reviewer A, OpenAI Codex (exact backend unknown), 17 December 2026. Stage 1 A addendum, issue #3, T4/D1 interface. Full frozen [arXiv:2512.24424v2](https://arxiv.org/pdf/2512.24424v2) available to A. Tools included GitHub, PDF text and visual inspection, web and Python 3.12.16 standard library. A wrote the earlier phase audit and coordinated X. This is a nonblind coordinator check. No acceptance, fresh overlap integration, Mathematica execution or journal-version verification.

## Provenance and disposition

**Verified from supplied records.** The owner relayed [M v1](https://github.com/krzysztofpiech/horizon-information/blob/81ac24099f5bfaa2286fe7d5705c985f51d48b36/reviews/formal/M_meta/t4/M_T4_D1_BLIND_v1.md) and [M v2](https://github.com/krzysztofpiech/horizon-information/blob/99efef4d5c0b58b4ade1fa8815b824d32bdf46ce/reviews/formal/M_meta/t4/M_T4_D1_BLIND_v2.md) and reports withholding A's feedback between them. The coordinator archived v2 unchanged before this comparison. SHA-256 `70491f87670150f2ba22270292f070c49c677eea4449d5d4dda299e0bd70a1ec`. M used transcribed definitions in v1, then received (13)–(14) in v2. Both prompts asked about phase conventions. This is one external reviewer with two methods. The archive documents the delivered texts, with no independent timing evidence for M's session.

**Disposition.** M assigns INCORRECT to D1 as transcribed. M's main result agrees with A's earlier [Stage 1 derivation](A_STAGE1_METHODS.md) for the frozen v2. The prescription in arXiv v2 remains a reproducible benchmark. Keep the identification with the prepared state at unchanged detector phases on hold. M did not evaluate either project error probability. Leave the formal T4 comparison to a fresh verifier, with the blind file committed before disclosure. No change to prior results or to the Stage 1 recommendation.

## Checks against the source

**Verified from source.** The transcribed signs agree with pp. 3, 4 and 7 of the frozen PDF (blob `b6fbd4f15521cff333586f19e9b0fc5cc07dbbf5`). Equations (5)–(6) have a positive pair-creation generator and positive amplitudes for s>0. Equation (9) uses x then p, with p=(d−d†)/(i√2). Equations (10)–(11) define the primed overlaps on the conjugated packet. (A1) adds both creation terms. In (13) the prefactor is +2 sinh(2s), with −Re of the plus product, −Im of the pair sum and +Re of the minus product in xx, xp, pp order. The primes are conjugated in the plus and minus products. I found no explicit compensating π in these definitions and no balanced-mode diagnostic fixing author intent.

**Verified from source.** The archived [notebook, lines 524–581](https://github.com/krzysztofpiech/horizon-information/blob/930a4c87832cb56bf43fad959c2610620999832a/01_source_paper/zenodo/Detection_of_quantum_entanglement_across_the_event_horizon.nb#L524-L581) constructs the negative of the paper's cross matrix and subtracts it. This implements (13). The [fidelity tables](https://github.com/krzysztofpiech/horizon-information/blob/930a4c87832cb56bf43fad959c2610620999832a/01_source_paper/zenodo/Detection_of_quantum_entanglement_across_the_event_horizon.nb#L995-L1166) call `sigmaEnt` with s=1,2,3. This establishes the written implementation. The exact runs behind the figures and the authors' intended phase remain unverified.

**Derived.** With G=a†b†−ab, [a,G]=b†, so the first derivative of exp(−sG) a exp(sG) at zero is +b†. The Heisenberg and number-state routes give K=⟨ab⟩=+sinh(s)cosh(s). Write S for (14), E₀ for (5)–(6) with (A1), Eπ for (13) and D=E₀−S. With `F=α*β′+β*α′` and `U=αβ+α′β′`, D in xx, xp, pp order is 4K times (Re(F+U), Im U, Re(F−U)). All three entries of (14) agree. All three cross-term coefficients in (13) are reversed, so Eπ=S−D. The endpoints agree when D=0. Changing just the squeezing phase by π, or just one complete detector sector by π, exchanges the two prescriptions. A consistent basis rephasing leaves the physical predictions unchanged.

## Why this may matter more here than in the older calculation

**Source observation, historical inference uncertain.** Appendix A cites Ref. [22]. In the accessible [Dragan, Doukas and Martín-Martínez preprint, arXiv:1207.4275v1](https://arxiv.org/pdf/1207.4275), p. 1 uses the same positive generator. Page 2, Eqs. (1)–(2), writes minus signs for the sinh terms in the conjugation by S† on the left and S on the right. The first-derivative test above distinguishes these signs immediately. This is a lead for checking the [2013 journal article](https://doi.org/10.1103/PhysRevA.87.052326). It does not establish a transmission history or the contents of either journal version.

**Derived, pending independent check.** In the earlier two-output setup, reversing just the off-diagonal covariance block in (3) is a local phase rotation by π on one output, diag(−I₂,I₂). It preserves logarithmic negativity. In the present single-output calculation both sectors enter one measured mode. Reversing their interference can change even the determinant of that mode.

## One-mode criterion and numerical checks

**Derived, pending independent check.** For positive S in two dimensions, a single symplectic congruence fixing S and sending S+D to S−D exists **if and only if** det(S+D)=det(S−D). Necessity follows from unit determinant. The difference of determinants is 2 det(S) tr(S⁻¹D). Whiten with W=(det S)^(1/4) S^(−1/2), which has determinant one and hence is symplectic in two dimensions. Under equality, WDWᵀ is traceless and symmetric. A quarter turn J negates it while fixing WSWᵀ. The required map is W⁻¹JW. No assertion about general quantum channels follows.

**Computed by A.** Run `python3 A_D1_PHASE.py path/to/X_O2B3_BLIND.json` with the [frozen X input](https://github.com/krzysztofpiech/horizon-information/blob/930a4c87832cb56bf43fad959c2610620999832a/reviews/optimization/X_codex/o2b3/X_O2B3_BLIND.json). The [script](A_D1_PHASE.py) uses the overlap coefficients and vacuum noise to map the input quadrature blocks, checks S and Eπ against X, and flips one sector. It uses both stored resolutions, without a new quadrature or Helstrom run.

```text
SRC fine det E(13), det E(5), residual: 254.2205026729 558.5415306065 2.84e-14
SRC coarse det E(13), det E(5), residual: 254.2204820551 558.5414920996 1.42e-14
L1 fine det E(13), det E(5), residual: 97.3269969093 416.3189459814 1.42e-14
L1 coarse det E(13), det E(5), residual: 97.3269969092 416.3189459775 4.11e-15
```

Residual is the largest absolute matrix-entry discrepancy against the stored arrays and phase-swap identities. It excludes input uncertainty. At both settings the determinant difference rules out even a common symplectic coordinate change. Different determinants alone do not decide error rankings.

## Qualifications to M v2

- **Computed.** I reran [A_D1_CHECK.py](A_D1_CHECK.py), including ten seeded random parameter pairs. Output matched [the saved run](A_D1_CHECK.txt) byte for byte. For M's complex example, the traces round as reported. The determinants are 15.9944805153 and 9.6305194847, compared with M's 15.996 and 9.633. Both minimum eigenvalues exceed the vacuum value 1 (2.02821 and 1.83363). A general claim that the squeezed quadrature is exchanged goes too far.
- **Derived.** A plain x,p swap preserves xp and is anti-symplectic. The map (x,p)→(p,−x) flips xp. In the original quadratures it reverses traceless D, but fixes S only when S is isotropic. The balanced example has this property.
- **Derived.** M v2 §1 correctly uses F* in the plus and minus products. It leaves the [v1 qualifications](A_D1_META_v1_NOTE.md) open, including the example and general complex phase in v1 §§6.3 and 7.2 and the scope of the moment claim. Agreement on S alone cannot fix signs between sectors.
- **Next check.** Keep D2–D7 blind. Obtain an independent, source-based lock for the phase comparison and any ranking claims. Check both versions of record before making any claim about the journals. A and M should not approve their own findings.
