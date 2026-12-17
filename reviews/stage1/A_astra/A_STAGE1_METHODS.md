# A | Derivations and reproducibility notes

OpenAI Codex, reviewer A, 2026-12-17. Companion to the Stage 1 report. All results here are **derived, awaiting independent verification**, unless explicitly attributed. No claim of a new general theorem. Do not send this file to a blind verifier before lock.

## 1. Phase bookkeeping and a falsifiable check

Use the positive-sign sum in (6) with an optional factor $e^{in\chi}$. Direct summation gives $\langle ab\rangle=e^{i\chi}\sinh s\cosh s$, since $(1-t^2)\sum_{n\ge1}nt^{2n-1}=t/(1-t^2)$ for $t=\tanh s$. The number terms are $\sinh^2s$ and $\langle a^\dagger b\rangle=0$. With (9) and the plus signs in (A1), a contribution $u a+v a^\dagger$ has real quadrature matrix

$$
R(u,v)=\begin{pmatrix}
\Re(u+v)&-\Im(u-v)\\
\Im(u+v)& \Re(u-v)
\end{pmatrix}.
$$

Write $A=R(\alpha,\alpha')$, $B=R(\beta,\beta')$, $Z=\mathrm{diag}(1,-1)$, $Z_\chi=\left(\begin{smallmatrix}\cos\chi&\sin\chi\\\sin\chi&-\cos\chi\end{smallmatrix}\right)$. Subtract the vacuum contribution of the two packet modes before adding their prepared covariance. The orthogonal complement stays in its vacuum. Then

$$
S=(1+2n_U)I+2\sinh^2s(AA^T+BB^T),\quad
E_\chi=S+\sinh(2s)(A Z_\chi B^T+B Z_\chi A^T).
$$

For $\chi=0$, the 11 cross term is **positive** $2\sinh(2s)\Re[(\alpha+\alpha'^*)(\beta+\beta'^*)]$. The 12 term is $+2\sinh(2s)\Im(\alpha\beta+\alpha'\beta')$ and the 22 term is $-2\sinh(2s)\Re[(\alpha-\alpha'^*)(\beta-\beta'^*)]$. All three have the opposite sign in (13). Check with $d=(a+b)/\sqrt2$ and no negative-frequency component. Equation (6) gives $V_{xx}=e^{2s}$, (13) gives $e^{-2s}$. This example tests the algebra only. The physical inputs below distinguish the two pairs even under common rotations, since $\det E$ changes.

The authors' Zenodo notebook `sigmaEnt` subtracts the same matrix as (13). Hence the accepted numerical pair is $E_\pi,S$. At fixed overlaps $E_0=2S-E_\pi$. Multiplying **both** Alice overlaps by −1 exactly compensates the sign, because the two chiral sectors are separate and $A\mapsto-A$. This is a relative detector phase change by π. It changes the equal-plus benchmark into equal-minus. Rephasing an abstract basis consistently transforms state and overlaps together. Changing the state phase alone with fixed detector settings is a different experiment.

## 2. Conditional small-overlap statement

Take $A=\epsilon A_1+O(\epsilon^2)$, $B=B_0+O(\epsilon)$, fixed $\chi,s$ and $S=V+O(\epsilon)$ with $d=\det V>1$. Put $H=\sinh(2s)(A_1 Z_\chi B_0^T+B_0 Z_\chi A_1^T)$. Then $E-S=\epsilon H+O(\epsilon^2)$. The coefficient vanishes precisely when $s=0$ or $A_1 Z_\chi B_0^T$ is skew-symmetric, including a zero sector. For example $B_0=I$, $\chi=0$, $A_1=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ gives cancellation in the overlap algebra. Membership of this example in the physical two-sector family is not assumed.

For any fixed baseline $S$ let $T=E-S$, $b=\mathrm{tr}(\mathrm{adj}(S)T)$ and $c=\det T$. In (15), $\Delta=4\det S+2b+c$, $\delta=(\det S-1)(\det S-1+b+c)$. Taylor expansion about $T=0$ cancels the linear term for **every** $S$ in a strictly mixed neighbourhood. Thus for $r=\mathrm{tr}(\mathrm{adj}(V)H)$,

$$
1-F=\epsilon^2\left[\frac{r^2}{8(d^2-1)}-\frac{\det H}{4(d+1)}\right]+O(\epsilon^3).
$$

In a frame with $V=\sqrt d I$, write $H=hI+H_0$ with traceless eigenvalues $\pm g$ for $H_0$. The bracket equals $h^2/[4(d-1)]+g^2/[4(d+1)]$. It is strictly positive for nonzero $H$. Fuchs–van de Graaf gives $D\le\sqrt{1-F}$. For a lower bound take the difference of the expectations of the unitary $\exp(i t^T X)$, divide by two and use the Gaussian characteristic function. For fixed real $t$ with $t^THt\ne0$ this gives

$$
D\ge |\epsilon|e^{-t^TVt/4}|t^THt|/8+O(\epsilon^2).
$$

Hence $D=\Theta(|\epsilon|)$ and $1-F=\Theta(\epsilon^2)$ under the stated nondegeneracy. With $H=0$ one has only $D=O(\epsilon^2)$ and $1-F=O(\epsilon^4)$ under these remainder assumptions. The hypothesis $\alpha,\alpha'=O(\epsilon)$ alone promises no nonzero lower coefficient. At a pure boundary the expansion is singular. For $S=I$, $E=(1+\epsilon)I$, $\epsilon>0$, $1-F=\epsilon/(2+\epsilon)$. Neither measured point is asserted to be in this small-overlap regime.

## 3. What a finite span actually buys

Fix the geometry and an IR/UV band. Realify the two-sector $L^2$ space with inner product $\Re\int f^*g\,dk$. The continuous linear map $L$ collects real and imaginary parts of the four KG overlaps. For a fixed output quadrature, its entangled and separable variances for an unnormalized detector have the form $\langle f,Q_i f\rangle/2$ with

$$
Q_i=W+L^*M_iL,\qquad W(k)=1+2n_U(k).
$$

Here $M_i$ is the real quadratic form obtained by contracting the packet terms of §1 with the chosen quadrature. The common KG normalization cancels in the ratio. Free overall phase of $f$ absorbs the readout angle. On a fixed band with no additional active constraint, $Q_S\ge I$. The nontrivial extrema of the variance ratio solve $Q_E f=\lambda Q_S f$. Since $\lambda\ne1$, $f$ belongs to $W^{-1}\operatorname{ran}L^*$ by rearrangement. Equivalently whiten by $W^{1/2}$ and use the finite span of the whitened representers. In the $W$ inner product the representers are $W^{-1}L^*e_j$. Only finitely many eigenvalues differ from unity, by finite rank of the whitened difference. This solves the **homodyne ratio** question in that class. Additional active energy constraints change the pencil.

For the full Helstrom objective $J(Lf,\langle f,n_U f\rangle)$ even its first-order trace-norm coefficient depends on the baseline state. At a differentiable constrained extremum, stationarity with KG norm and energy multiplier gives
$(\lambda I+\eta |k|-\partial_U J\, n_U)f=L^*\nabla J/2$.
This is only a necessary condition, and the multiplier may have no bounded inverse. Without differentiability one needs a separate variational argument. It does not imply a predetermined noise weight, existence of a maximizer, or sufficiency of the two raw projections. Keep C-004 open for Helstrom. A fixed coercive spectral moment controls escape to high frequencies, not rapid oscillations inside a band.

## 4. Receiver calculation and a Fock-free check

For centered outcomes put $r=v_\mathrm{large}/v_\mathrm{small}\ge1$ and $x^2=\log(r)/(r-1)$ in units of the larger standard deviation. Choose the narrower density at $|y|<x$ in those units. With equal priors,
$p_{\rm hom}=[\mathrm{erfc}(x\sqrt{r/2})+\mathrm{erf}(x/\sqrt2)]/2$, continuously $1/2$ at equality. Differentiating cancels the moving boundary because the densities agree there. The remaining derivative is negative for $r>1$. Thus take the greater of $\lambda_{\max}$ and $1/\lambda_{\min}$ from $En=\lambda Sn$. Angle is measured from the x axis modulo π, using vacuum variance 1/2. For heterodyne replace the two matrices by $E+I,S+I$ in the classical two-dimensional likelihood test. The common factor 1/2 cancels.

For any two positive classical covariances whiten the second to I and diagonalize the first to $\mathrm{diag}(\lambda_1,\lambda_2)$. The decision for the first is $\sum_i(1/\lambda_i-1)y_i^2<-\sum_i\log\lambda_i$. For each law use its own standard polar coordinates, so the radial square is exponential with mean two. Integrate over angle, splitting at sign changes. Here $\lambda_1<1<\lambda_2$, enabling a separate Cartesian integral of the smaller density at each point. Both tests are implemented. The homodyne check uses a grid of 200001 angles and direct integration. These are numerical cross-checks within one provider.

**Sufficient bound.** Whiten $S$ by a determinant-one congruence and rotate with proper orientation to obtain $S'=\nu I$, $E'=\nu\,\mathrm{diag}(\lambda_1,\lambda_2)$, $\nu=\sqrt{\det S}$. Choose a common physical seed $T=\mathrm{diag}(0.05,20)$, $\det T=1$, lying strictly below both matrices here. Prepare its random displacements with classical covariances $(E'-T)/2$ or $(S'-T)/2$. Characteristic functions multiply to give exactly the target states. Access to the classical displacement label can only improve discrimination, by contraction of trace distance under the common preparation channel. Thus

$$
p_{\rm classical}(E'-T,S'-T)\le p_H\le p_{\rm hom}.
$$

This computable interval applies whenever a common seed exists. Its width bounds the possible gain over homodyne. It already separates the two configurations even with a finite band. Its lower endpoint is distinct from the Bayes error for the Wigner functions. The seed was chosen for convenience. Neither tightness nor priority is claimed.

## 5. Energy and location

Let $\ell=|l|$, $y=\log(\ell/\Lambda)$, $\Omega=|k|/a$. With (29)–(35), the unit-normalized Minkowski coefficient has modulus proportional to $(6+\ell)e^{-(\ell-6)^2/4}/\sqrt\ell$. The massless chiral packet derivative on $t=0$ has Fourier weight $g(\ell)=(6+\ell)e^{-(\ell-6)^2/4}$, supported on $[0.5,\infty)$. Its squared modulus in space gives the one-particle excess energy density up to a common factor. Reflection about the centre and Parseval yield the exterior energy fraction for $d=1/a$,

$$
P_{\rm out}=\frac12-\frac{\int_0^d|\int_{0.5}^\infty g(\ell)e^{-i\ell x}\,d\ell|^2\,dx}
{2\pi\int_{0.5}^\infty g(\ell)^2\,d\ell}.
$$

Integrate to 20 with 64 and 128 Gauss–Legendre nodes per variable. The residual spectrum beyond 20 is Gaussian suppressed. The bare (18) intensity gives $\mathrm{erfc}(\sqrt2 d)/2$ as a separate check. This quantity is neither a localization probability from the KG density nor the fraction of total energy of the two-packet state.

For a Rindler projection the same source gives a half-line Fourier transform of $h(y)\propto g(\Lambda e^y)e^{-i\Lambda e^y/a}$ with both frequency signs. Using $|\Gamma(1-i\Omega)|^2=\pi\Omega/\sinh(\pi\Omega)$ and the principal log, the spectral norm measure per sector is
$|\int_0^\infty h(y)e^{\pm i\Omega y}\,dy|^2 d\Omega/[2\pi(1-e^{-2\pi\Omega})]$ with the common normalization included in $h$. Integration by parts twice gives an amplitude $\mp h(0)/(i\Omega)+O(\Omega^{-2})$. The hard cut makes $h(0)\ne0$. Thus the norm tail is integrable but its first Rindler frequency moment diverges logarithmically. The signed sectors occupy disjoint momentum supports. A relative phase cannot cancel their positive spectral weights. This concerns the *detector* Rindler moment, distinct from the finite input Minkowski energy above. A smooth edge with vanishing endpoint or a finite upper band removes this divergence. The two fixes require their own normalization.

## 6. Reproduction and uncertainty

Run in this directory within the indicated repository checkout, with Python 3.12.16, NumPy 2.3.5 and SciPy 1.18.1 (tested macOS arm64). The directory contains the script and [the exact stdout](A_STAGE1_OUTPUT.txt). The GitHub base provides the two X files in `reviews/optimization/X_codex/o2b3/`, checked by SHA-256 inside the script. In a standalone ZIP, place this folder back at the corresponding path in the base checkout. The command used the bundled interpreter and a local SciPy wheel on the module path. Equivalent invocation in an environment with these packages:

```sh
VECLIB_MAXIMUM_THREADS=2 python3 A_STAGE1_CHECK.py
```

No detector optimization was run. The two cross controls, band caps, and finite differences are predefined diagnostics. The opposite-phase test uses X's Bargmann routine on a common symplectic frame with balanced largest diagonal entries. It retains levels zero through $n-1$, without renormalization. The tail allowance is $(\sqrt{\epsilon_E}+\sqrt{\epsilon_S})/2$ calculated from the photon generating function for those covariances. This controls compression in exact arithmetic. Neither input quadrature nor floating-point algebra has interval certification. The angular and slice quadratures agree to better than 1e−10 for the heterodyne and mixture tests. The two band checks change both cap and resolution. They are evidence for two concrete bands, not an isolated error estimate or a time-local detector simulation. The valley test uses the rounded stencil direction from O2b2 §6, rescaled to unit length, with centred differences of step 1/4 and 1/8 in stencil units on X's two quadratures.
