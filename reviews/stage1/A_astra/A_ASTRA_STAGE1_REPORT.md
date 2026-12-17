# Stage 1 | Critical audit of the one-mode benchmark

- Reviewer A, assigned Astra slot, OpenAI Codex. Exact backend version unavailable to the reviewer. Date 2026-12-17. New review, v01, task A, issue #3.
- Base `krzysztofpiech/horizon-information`, `claude/github-repo-access-hw6bmg` at `930a4c87832cb56bf43fad959c2610620999832a`. Output only on `ai/A-stage1-critical-audit-v01` under `reviews/stage1/A_astra/`. The specific task's file and scope rules take precedence over general status edits.
- Reviewed the project status, newest reviewer changelog, protocol, task board, Stage 1 briefs, issue #3, Stage 0 memorandum, research question, claims, paper map, literature matrix, reviewer 1, Stage 0 registry, synthesis and objections, Stage 1A decision, O2b2 report and stencil, O2b3 acceptance, X inputs and implementation.
- Full source available. Michalski & Dragan, [arXiv:2512.24424v2](https://arxiv.org/abs/2512.24424v2), frozen PDF blob `b6fbd4f15521cff333586f19e9b0fc5cc07dbbf5`. Checked `sigmaEnt` in the archived [Zenodo notebook](https://doi.org/10.5281/zenodo.20801173), blob `bc7226ee4f608c8847c9dcb96171419d86ea2fd2`, lines 524–581, by inspection. No Mathematica execution.
- Tools included GitHub, PDF text and visual inspection, web searches, Python, NumPy and SciPy. **Conflict and limits.** This session coordinated X's earlier replication and produced the preliminary homodyne result. This is a nonblind review from the same provider. I reused the X data and routines for targeted diagnostics. I do not accept my own results. All new derivations and numbers await a different provider under the task board rule. No new search for a detector, alteration of O2b results, operational simulation or interval certification.
- [Derivations and reproduction](A_STAGE1_METHODS.md) · [Code](A_STAGE1_CHECK.py) · [Run output](A_STAGE1_OUTPUT.txt) · [Literature assessment](A_STAGE1_LITERATURE.md) · [Input-only verification brief](A_BLIND_HANDOFF.md)

## Executive verdict

**REFORMULATE.** Keep the accepted calculation as a benchmark for the covariance prescription (13)–(14) and the notebook. Block the unqualified interpretation of that calculation as the literal state (5) with unchanged phases. Also distinguish the unregularized ideal modes from finite-energy detectors, and a comparison across packet geometries from a change of receiver at fixed inputs. All three corrections are testable. The benchmark remains a viable basis for a paper.

### The phase check comes first

**Verified from source.** Equations (5)–(6) have positive pair amplitudes, (A1) adds both creation contributions, and (13) uses a negative xx cross term. The notebook implements (13). The accepted O2b3 agreement concerns that last prescription.

**Derived, pending independent D1 check.** With the stated basis (6) gives $\langle ab\rangle=+\sinh s\cosh s$. Equation (13) corresponds to the opposite squeezing phase. The [direct quadrature derivation](A_STAGE1_METHODS.md#1-phase-bookkeeping-and-a-falsifiable-check) gives $E_0=2S-E_\pi$ at fixed overlaps. Matrix reconstructions for both signs agree with these expressions to within 6e−14. Reversing one detector sector, $\phi\mapsto\phi+\pi$, interchanges them exactly. This also changes the reference receiver. A global quadrature rotation alone cannot do it.

| Convention, same two detector settings | SRC error | L1 error | Evidence |
|---|---:|---:|---|
| Helstrom, (13) and notebook | 0.10100546 | 0.07812500 | O2b2, accepted via O2b3 |
| Helstrom, literal (5)–(6) and (A1) | 0.13865575 | 0.14146475 | New diagnostic, 3200 retained levels |
| Homodyne, (13) | 0.10272694 | 0.07941073 | New diagnostic |
| Homodyne, literal (5)–(6) | 0.14136346 | 0.14428485 | New diagnostic |

With the literal sign L1 is **worse by about 0.002809** in unrestricted error at the unchanged settings. The last two cutoffs agree within 1e−10 in each opposite-sign test. Absolute tail allowances at 3200 are approximately 4.3e−10 and 8.8e−12 conditional on the matrices. No total error bar follows. Neither an erratum nor author intent is inferred. Before submission a fresh D1 derivation should check phase conventions in the published version and, if necessary, the authors should be asked which convention they intended.

## 1. Which class contains the detector?

**Derived.** Fix the geometry, $c=L=1$, the region-I wedge and $\Lambda>0$. Use $H_\Lambda=L^2(\{k:|k|\ge\Lambda\},dk)$ with $f\mapsto\int f(k)w_{Ik}\,dk$. Both signs of momentum have positive Rindler frequency. The KG metric here is the ordinary $L^2$ metric. Require regular one-mode Weyl observables obtained as wedge smearings or their regular limits. The lower cut bounds the thermal multiplier in (12).

- $\mathcal C_{\rm ideal}$ is the unit sphere of these modes. $\mathcal C_{\rm alg}(E_*)$ adds $\int |k||f(k)|^2\,dk\le E_*<\infty$ in the detector's time units. A fixed band $|k|\le K$ is sufficient with $E_*=K$. Specify caps in common units when comparing different accelerations.
- $\mathcal C_{\rm op}(T,R,B,\delta,g_*)$ consists of channels to an ancilla and readout with real smooth switching of duration at most $T$, smooth spatial smearing of proper diameter at most $R$ in a world tube strictly inside region I and bounded integrated coupling (for example $\|g\|_{L^2}\le g_*$). Use a derivative coupling to the massless field or an explicit IR prescription. Require the squared response outside a specified passband of width $B$ to be at most a fraction $\delta$ of its total in the calibrated frequency response. State the trajectory, gap, initial ancilla and readout. Compact coupling and exact spectral compactness are generally incompatible. Finite switching can mix both frequency signs and multiple modes. Homodyne presupposes access to the selected mode.

**Verified from source and derived.** Put $P_A,P_B$ equal to the raw projected modes in (23), $I_j=\|P_j\|^2$. They are orthogonal by disjoint signed support. Use $f=(c_AP_A+c_BP_B)/\sqrt{|c_A|^2 I_A+|c_B|^2 I_B}$. On normalized sectors $P_j/\sqrt{I_j}$ the unit coefficients are proportional to $c_j\sqrt{I_j}$. Equal raw weights need not give equal normalized amplitudes. Both SRC and L1 are ideal wedge modes.

**Blocking qualification.** For the exact sharp Minkowski cutoff, the high-frequency norm density is proportional to $\Omega^{-2}$ with nonzero coefficient, $\Omega=|k|/a$. The first spectral moment is logarithmically divergent despite the small prefactor. The ideal modes therefore fail the stated finite-mean-energy condition. This follows from the endpoint calculation in Methods §5. A finite projection, renormalized before calculating covariances, belongs to the band-limited algebraic class. There is no demonstration of membership in the operational class.

**Derived numerical check.** With $0.5\le|k|\le192a$ the conditional lower bound for SRC is 0.09880097 and an achievable ideal quadrature upper bound for L1 is 0.07941073 by Methods §4. The caps differ in proper frequency but both modes lie in the same broad class with $K=192\times38.7005$. The same ordering holds at $96a$. The test does not impose equal energy consumption or finite interaction time. A common absolute cap and a smooth edge remain desirable robustness controls.

## 2. What is actually bounded?

**Derived.** For equal priors and one copy define $D_{\rm ext}=\sup_{0\le M\le I,\ M\in\mathcal A(I)}|\omega_E(M)-\omega_S(M)|$. This avoids a density-matrix assumption for the whole wedge. Define $D_k$ by taking the supremum of the effect distance over admissible k-mode subalgebras, $D_1(\mathcal C)$ over the one-mode class, and $D_{\rm restricted}$ by restricting the latter's POVMs and allowing classical postprocessing. Then

$$D_{\rm ext}\ge D_k\ge D_1(\mathcal C)\ge D_{\rm restricted}.$$

Restriction of effects gives the first inequality. Extension of every eligible single mode to an eligible k-tuple and ignoring the other outputs gives the second. It can fail for a fixed arbitrary k-tuple or incompatible resource budgets. Restricting POVMs gives the third. For normal single-mode states $D=\|\rho_E-\rho_S\|_1/2$ and $p_H=(1-D)/2$. A general finite apparatus acting on several modes is bounded by the exterior distance, without necessarily factoring through the chosen one mode. Repeated copies require a separate problem.

**Verified from source.** O2b2/O2b3 evaluate two particular one-mode pairs. Each gives a lower bound on the corresponding ideal one-mode supremum. T2 addresses the last link at fixed mode. No full exterior distance is computed. Changing $a$ also changes the hypotheses, so use a separate hierarchy for each geometry.

## 3. Small overlap, finite span and normal form

**Derived.** For smooth perturbations of a strictly mixed common covariance $V$, write $E-S=\epsilon H+O(\epsilon^2)$. At fixed squeezing, $H$ is the symmetrized cross block linear in the leading Alice overlaps and zeroth-order Bob overlaps. For $H\ne0$, $D=\Theta(|\epsilon|)$ and $1-F=\Theta(\epsilon^2)$. The proof uses a Weyl observable lower bound and expansion of (15), with all coefficients in Methods §2. Cancellation, a vanishing Bob projection or approach to the pure boundary invalidate unconditional scaling. A single nonzero overlap does not suffice.

**Correction of an earlier statement.** The Stage 0 review says the linearized problem “does reduce to a generalized eigenvalue problem”. Methods §3 establishes the noise-weighted finite-span reduction for homodyne variance ratios on a fixed band without another active constraint. The Helstrom objective depends on the baseline and a trace norm. Its conditional stationarity equation has unknown multipliers. Keep C-004 as a conjecture for unrestricted measurements.

**Derived.** In one mode a real determinant-one congruence is symplectic. Take $(\det S)^{1/4}S^{-1/2}$ and a proper rotation to obtain $S'=\nu I$ and diagonal $E'$. The eigenvalues of $S^{-1}E$ are approximately (0.01044, 1.9772) and (0.005662, 1.9760) for SRC and L1. Neither pair is proportional. A strictly mixed thermal density has simple number spectrum. A squeezed thermal state with anisotropic covariance has nonzero $\langle d^2\rangle$, hence cannot be diagonal in that number basis. For a concrete counterexample take $S=2I$, $E=\mathrm{diag}(1,4)$. Simultaneous covariance diagonality does not yield commuting density operators or a classical photon-counting formula. No impossibility theorem about other closed forms is asserted.

## 4. How much of Alice's packet is on each side?

**Derived at t=0.** Use the positive one-particle excess Minkowski energy of the projected chiral wave packet. This is a specified observable on the chosen slice, not a universal particle position probability. Methods §5 integrates (20)–(21), (29) by Parseval. The two quadrature orders agree within 2e−15 for this diagnostic.

| Setting | Centre distance / L | Energy at x<0 | Energy at x>0 | Bare (18) intensity at x>0 |
|---|---:|---:|---:|---:|
| SRC | 0.02584 | 52.05% | 47.95% | 47.94% |
| L1 | 0.20881 | 66.08% | 33.92% | 33.81% |

The centres are on opposite sides, with substantial support on both sides. At t=0 the negative half-line belongs to the opposite wedge. Describing the measured effect as arising from an exponentially small or asymptotically remote tail is misleading at both points. These percentages do not quantify inaccessible entanglement or a dynamical flux.

## 5. Geometry, propagation and controls

**Verified from source.** Section II freezes the packet profiles at the measurement slice and drops propagation through collapse. In (20)–(21) the centres are $\pm1/a$. The proper-time band expressed in boost units also changes with $a$. The accepted 22.65% is a comparison of **two configurations**. It cannot all be attributed to changing the mixing coefficients on a fixed state. Within free Minkowski evolution, KG inner products of solutions are conserved under a common change of Cauchy slice with appropriate boundaries. This does not model a changed coupling, propagation on a different geometry or a different preparation.

**Derived control, (13).** Swap only the two pre-existing weight choices at fixed geometry. No parameter sweep. At $aL=4.7890625$ the equal-raw-weight detector has $F=0.73652433$, implying $p_H\ge0.24335059$. The L1 weights permit $p_{\rm hom}=0.07941073$ there. At $aL=38.7005$ the L1 weights instead give $F=0.63958596$, hence $p_H\ge0.19982753$, versus the SRC benchmark 0.10100546. Geometry alone does not explain the improvement. The chosen weights are strongly geometry-dependent. Check these controls with the final phase convention before using them.

**Uncertain.** A propagated profile can change overlaps, loss, chirality mixing and effective noise. No robustness under collapse follows. Test the same packet centres with independent acceleration, the same absolute spectral cap, and then finite switching and propagation. Report a loss of advantage if it occurs.

## 6. The shallow direction

**Verified from source.** O2b2 §6 uses step units (0.0625, 0.0125, 0.025) in acceleration, magnitude and phase. A curvature ratio near 600 depends on these units. The maximum fitted residual 9.6e−6 exceeds the smallest fitted curvature scale 1.5e−6, and the proposed model step worsened the direct error.

**Derived diagnostic.** A simultaneous Gaussian unitary preserves both determinants and the generalized spectrum. Along the reported normalized soft direction, the derivative of $(\log\sqrt{\det E},\log\sqrt{\det S},\log\lambda_{\min})$ is approximately $(−0.00176,−0.00190,+0.000048)$ per stencil unit on the finer check. Both determinants change appreciably compared with the ratio. The smaller singular value of the full scaled Jacobian shifts between resolutions. No exact degeneracy is inferred.

**Plausible hypothesis.** Changes in overall scales partly track each other while the strongest variance contrast changes slowly. This explains why one quadrature can remain effective, without identifying an exact invariant for $D$. Verify with a smaller, converged stencil in a declared parameter metric before interpreting the curvature quantitatively.

## 7. Priority and measurement interpretation

**Literature-supported and uncertain.** See the [dated primary-source comparison](A_STAGE1_LITERATURE.md). The single-overlap construction was already solved in 2013. Neither partner-mode optimization, Unruh parameter estimation, loss discrimination, fidelity-optimal homodyne, max-relative entropy nor asymptotic Stein testing directly sets this one-shot error. No direct replacement for the present joint calculation was located. Do not claim first use of mode optimization, Gaussian detection or the truncation method.

**Derived auxiliary table, not a T2 acceptance.** The homodyne angle is defined modulo π. Equal priors, zero means, vacuum covariance I. Errors are on the probability scale.

| (13) | Angle in rad | Larger/smaller variance | Homodyne | Heterodyne | Common-seed lower bound on p_H |
|---|---:|---:|---:|---:|---:|
| SRC | 3.08858125 | 95.7625 | 0.10272694 | 0.12357717 | 0.09880097 |
| L1 | 1.86226656 | 176.6261 | 0.07941073 | 0.11756353 | 0.07465573 |

Both ideal readouts favor L1 under (13). The homodyne gaps from O2b2 are about 0.172 and 0.129 percentage points. The common-seed bound already implies a gap below 0.48 percentage points at either point, conditional on numerical inputs. Its derivation uses a common displaced-state preparation and classical data processing. No assertion about all Gaussian receivers is needed.

## Objections, corrections and publication decision

**Fatal to the unqualified claim.** Pairing the literal positive pair amplitudes with the unchanged labels and the claimed advantage fails the sign diagnostic. Calling the sharp continuum modes finite-mean-energy detectors fails the endpoint test. Neither issue invalidates the stored comparison of the stated matrices.

**Nonfatal to a limited paper.** Input quadrature lacks certified intervals. There is one baseline, geometry changes, the shallow direction is underresolved, the readout is idealized and the novelty search is bounded. The opposite sign and all new tests here are single-provider diagnostics. Confidence is high in the conditional nature of the accepted comparison, lower in the physical interpretation until independent review.

**Proposed document corrections only.** In C-003 and C-005 append “for the covariance prescription of Eqs. (13)–(14) and the archived notebook”. For C-005 label the gain as a joint change of geometry and weights. Keep C-004 and C-006 open. Replace the whole-wedge density-matrix assumption in `research_question.md` by effect distinguishability. In the paper map qualify “any nonzero” by the cross-matrix test. Do not mark issue #3 complete until the requested C, K and G reviews and owner decision.

**Five calculations, ranked by information per cost.** (1) Re-derive covariance signs and confirm KG overlaps, low cost and blocking. (2) Check fidelity and the two swapped controls, low cost. (3) Evaluate the restricted receivers and the finite-band bound, low cost. (4) Recheck the Gaussian Chernoff expression as a sanity bound, low cost, already done for (13). (5) Only after conventions are frozen, repeat controlled Fock projections for the final configurations and robustness sample, highest cost. Defer any further two-weight search until then.

**Minimal paper after checks.** Report the source-prescription one-mode Helstrom benchmark, the two-configuration improvement with fixed-geometry controls, and a reproducible restricted-measurement comparison. Include the two-phase identity and the short common-seed bound if verified. The three results stand or fall under a stated common convention. A general near-saturation theorem and a finite-time detector model are separate projects. Proceed to a preprint only after the blockers below are adjudicated by the owner and a qualified physicist.

```yaml
reviewer: A
stage: stage1
task: critical_audit
verdict: reformulate
actions:
  - id: A-A01
    priority: blocking
    target: "T4 D1, source (5), (6), (9), (13), (A1)"
    action: "M and Z derive independently, check published text and record the chosen phase and reference detector."
    reason: "Changing only the input sign reverses the fixed-setting ranking."
  - id: A-A02
    priority: blocking
    target: "C_alg, source (20)–(23) and (29)–(35)"
    action: "Distinguish ideal limits from regulated modes and independently check the endpoint and band tests."
    reason: "KG normalization alone does not control the first spectral moment."
  - id: A-A03
    priority: high
    target: "C-005 and T3"
    action: "G checks geometry controls and energy fractions, then C, K and G review issue 3 before T3 restarts."
    reason: "The two endpoints move the prepared packets."
  - id: A-A04
    priority: high
    target: "T2"
    action: "K produces and Z verifies in fresh sessions before reading A's numerical files."
    reason: "The auxiliary script shares provider and inputs with X."
  - id: A-A05
    priority: medium
    target: "C-004, C-006, discussion"
    action: "Keep unrestricted span and operational robustness open. Review prior art and update the status after owner approval."
    reason: "A homodyne pencil and a spectral cap resolve only restricted questions."
```

REFORMULATE
