# T4 | Coordinator review of M's D1–D7 submission

A, OpenAI Codex (exact model unconfirmed), 17 Dec 2026. Nonblind Stage 1 addendum. Full frozen [arXiv:2512.24424v2](https://arxiv.org/pdf/2512.24424v2) available to A. GitHub, web, handwritten algebra. No Lean compilation. I wrote the earlier D1 audit and coordinated X. The independent T4 review remains open.

**Provenance.** The owner relayed [M's original response](https://github.com/krzysztofpiech/horizon-information/blob/8df7ef5c485e8ac839bca17a9559a8bcf9f46b09/reviews/formal/M_meta/t4/M_T4_BLIND.md). The coordinator archived it verbatim before review. SHA-256 `310025d59ff13a67ce2b19ea95e27702c5402150598125f7915b6d9aa044db1b`. M used transcribed inputs. The separate D1 v1 and v2 records remain intact. This is a technical review, without acceptance.

## D1 | Discrepancy supported at fixed conventions

See [the earlier comparison](A_D1_META_v2_NOTE.md) for all signs and the two-output versus one-output distinction. M supplied no new D1 derivation in this installment. Neither author intent nor historical propagation is established.

## D2 | Correct convention, incomplete derivation

**Literature-supported.** M's thermal and pure-state checks give the correct squared fidelity. For a general equal-mean pair, [Marian & Marian, Eq. (5.1)](https://arxiv.org/pdf/1111.7067#page=5) uses covariances V=σ/2. Their invariants reduce to Δ/4 and δ/4 in the project's notation, yielding (15). For squared fidelity, $1-\sqrt F\le D\le\sqrt{1-F}$. Thus $(1-\sqrt{1-F})/2\le p_H\le\sqrt F/2$ for equal priors. M omitted this explicit two-sided implication in D2 and assumed the general Gaussian formula. The large-occupation limit needs a specified second state. Identical hot states retain F=1.

## D3–D4 | Correct interval and tail bound, missing extension argument

**Derived.** For $0\le z<1$, $(1-z)z^{\hat n}$ is a normalized thermal state of covariance $(1+z)I/(1-z)$. The trace overlap of two centered Gaussian states is $2/\sqrt{\det(V_1+V_2)}$ in vacuum-I units, by Gaussian integration. Divide by $1-z$ to obtain D3. This overlap is a Hilbert–Schmidt product. For general mixed pairs it differs from D2.

Let $u\ge v>0$ be the eigenvalues of σ. Then $uv\ge1$ and $u\ge1$. With $q_x=(x-1)/(x+1)$, the result factors as

$$G(z)=G(0)(1-q_u z)^{-1/2}(1-q_v z)^{-1/2}.$$

Physicality gives $|q_v|\le q_u$ (if $v<1$, use $uv\ge1$). The product has a Taylor series throughout $|z|<1/q_u$, with coefficients fixed by equality on $[0,1)$. These coefficients are the photon probabilities. This proves convergence and equality for $1<z<1/q_u$ without assuming a Wigner transform of an unbounded operator. At the positive endpoint the expression diverges, and nonnegative coefficients imply divergence beyond. If u=1, v=1 and G is identically 1. In general G is algebraic, not rational. The board already includes the interval. M's D4 is correct, excluding the vacuum from its finite-endpoint divergence example.

## D5 | False intermediate inequality, valid projection bound

**Counterexample.** M line 196 requires $\sqrt e+2\sqrt{1-e}\le 2$. At $e=1/4$ this is $1/2+\sqrt 3>2$. Consequently M's block estimate does not complete the proof.

**Replacement proof.** For a density operator on a separable Hilbert space, purify to a unit vector u and put $v=(P\otimes I)u$. With $e=1-\|v\|^2$, orthogonality gives $\|u-v\|=\sqrt e$. Decompose the difference of the two rank-one operators as $|u-v\rangle\langle u|+|v\rangle\langle u-v|$. The rank-one trace norm equals the product of vector norms. Contractivity under partial trace for Hermitian trace-class operators now gives

$$\|\rho-P\rho P\|_1\le(1+\sqrt{1-e})\sqrt e\le 2\sqrt e.$$

The reverse triangle inequality applied to the two differences gives the stated D5 bound for D, with a further factor 1/2 for the error probability. For $e<1$, normalized $v/\|v\|$ has squared overlap $1-e$ with u, so normalized trace distance is also at most $\sqrt e$ after partial trace. The extra $e/2$ claimed necessary by M is optional slack. At $e=1$ the normalized projection is undefined. The discarded mass of only one state equaling 1 does not force both projections to vanish. Compare [Wilde, §9.4](https://markwilde.com/qit-notes.pdf#page=276).

**Implementation limit.** This controls exact $P\rho P$. A squeezed state built by exponentiating a generator cut off first requires a separate construction-error analysis. Trace deficits below the working arithmetic precision cannot be inferred by clipping $1-\mathrm{Tr}$ to zero.

## D6–D7 | One intermediate error

**Derived.** M's D6 conclusion holds. Line 248's first inequality fails with $E=E'=S'$ and S orthogonal to E. The correct path is $D(E,S)\le D(E,E')+D(E',S')+D(S',S)$ and the reverse direction follows by exchanging the pairs. Apply the upper Fuchs–van de Graaf inequality separately and divide by two. D7 passes with the explicitly chosen boundary value $\mathrm{Arg}(-x)=+\pi$. Taking the other value multiplies the comparison by $\exp(-2\pi\kappa/a)$.

## Formal verification and next steps

The Lean library [CslibFrontier GentleMeasurement](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Quantum/DensityMatrix/GentleMeasurement.html) documents finite-dimensional theorems for both normalizations. Check that the formal statement matches our half-trace-distance convention. For D5 on Fock space retain an explicit trace-class argument or prove the limiting step. Start with D4 and the metric parts of D5–D6. Add D1's noncommutative identity $[a,a^\dagger b^\dagger-ab]=b^\dagger$ from the canonical relations on a common invariant core. This alone does not prove the unbounded exponential identity. A faithful source transcription, operator domains and unverified assumptions require separate review. Pin the toolchain and dependencies, check the axioms and archive a successful build before claiming any formal verification.

**Disposition.** Request a separate addendum from M on D2, D3, D5 and D6. Keep the independent verifier blind to all records above until its own dated lock.
