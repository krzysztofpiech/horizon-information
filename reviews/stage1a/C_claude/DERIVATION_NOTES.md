# Derivation Notes — Task C (author response)

- Reviewer ID: C (Claude, Anthropic; model `claude-fable-5` per session configuration)
- Date: 2026-07-12
- Task: `reviews/stage1a/tasks/C_CLAUDE_AUTHOR_RESPONSE.md`, items C5–C6
- Source: frozen PDF `01_source_paper/archive/Michalski_Dragan_2026_arXiv_2512.24424v2.pdf`
- Status: author derivations supporting the reproducibility package; each item labelled per `reviews/REVIEW_PROTOCOL.md` evidence classes.

## 1. Left-sector branch of Eq. (30) [derived + verified from source]

Eq. (30) of the source paper contains the factor \((l/a)^{ik/a}\), which is
ambiguous for the left-moving sector (\(k<0,\ l<0\)) until a branch of the
complex logarithm is chosen. The provisional code used the principal branch,
\(\ln(-\lambda/a) = \ln(\lambda/a) + i\pi\) for \(\lambda>0\).

**Consistency argument (derived).** Write \(k=-\kappa,\ l=-\lambda\) with
\(\kappa,\lambda>0\). Under the principal branch,

\[
(w_{I,-\kappa}, u_{-\lambda})
= \frac{i}{4\pi}\frac{e^{-\pi\kappa/2a}}{\sqrt{\kappa\lambda}}
  \left(\tfrac{\lambda}{a}\right)^{-i\kappa/a} e^{\pi\kappa/a}\,(-2)\,
  \Gamma(1+i\kappa/a)
= \overline{(w_{I\kappa}, u_{\lambda})},
\]

i.e. the left-sector coefficient is the complex conjugate of the right-sector
coefficient with the same \((\kappa,\lambda)\). This is exactly the symmetry
required physically: left-moving Rindler modes in the wedge are the conformal
mirror of right-moving ones, so the mixing magnitudes must coincide sector by
sector, and the physical Alice/Bob asymmetry enters only through the packet
position phases \(e^{-il x_0}\) in Eq. (29) (Bob's phase produces a stationary
point of the combined phase \(-\lambda/a + (\kappa/a)\ln\lambda\) at
\(\lambda=\kappa\); Alice's phase is monotonic, so her overlap is
tail-suppressed). The alternate branch \(\ln(-1)=-i\pi\) would instead multiply
the left-sector coefficient by \(e^{-2\pi\kappa/a}\), destroying this symmetry
and (at the sweet spot) suppressing \(\alpha\) by factors \(e^{2\pi\kappa/a}
\in[2.5, 1500]\) over the contributing \(\kappa\) range.

**Decisive numerical verification (verified from source + derived).** The
smeared overlaps \((w_{Ik},\phi_{A,B})\) were recomputed as direct \(t=0\)
Klein–Gordon integrals over region I in position space
(`core.xspace_overlap`), which never touches Eq. (30) or any complex power.
The horizon end (\(u=\ln(ax)\to-\infty\)) of the integral is a constant-amplitude
oscillation \(C e^{-ik_{\rm sgn}u/a}\); its improper part is Abel-summable in
closed form,
\(\int_{-\infty}^{u_1} C e^{-iku/a}\,du = C e^{-iku_1/a}\,(ia/k_{\rm sgn})\),
after which the remainder decays like \(x\) and the integral is ordinary. The
x-space and spectral values agree to \(\lesssim 3\times10^{-8}\) relative in
**both sectors** for \(k\in\{5,15,40\}\) at the sweet-spot acceleration, stable
under changes of integration range, matching point and taper
(`results/xspace_check.json`). This validates the principal branch directly,
not via visual curve similarity.

## 2. Photon-number generating function of a zero-mean Gaussian state [derived]

For one mode with covariance \(\sigma\) (convention \(\sigma_{\rm vac}=\mathbb 1\)),
define \(G(z)=\operatorname{Tr}[\rho\, z^{\hat n}]\). For \(0\le z<1\),
\(z^{\hat n} = \tfrac{1}{1-z}\,\rho_{\rm th}(\nu_z)\) with
\(\nu_z = \tfrac{1+z}{1-z}\) (from the thermal Fock form
\(\rho_{\rm th}(\nu) = \tfrac{2}{\nu+1}\big(\tfrac{\nu-1}{\nu+1}\big)^{\hat n}\)),
and the Gaussian overlap formula
\(\operatorname{Tr}[\rho(\sigma_1)\rho(\sigma_2)] = 2/\sqrt{\det(\sigma_1+\sigma_2)}\)
gives

\[
G(z) = \frac{2}{\sqrt{\det\!\big[(1-z)\,\sigma + (1+z)\,\mathbb 1\big]}} .
\]

The right-hand side is analytic and positive for all \(0\le z < z_{\max}\),
\(z_{\max} = \tfrac{\lambda_{\max}+1}{\lambda_{\max}-1}\), where
\(\lambda_{\max}\) is the largest eigenvalue of \(\sigma\) (the matrix
\((1-z)\sigma+(1+z)\mathbb 1\) stays positive-definite exactly on that
interval), so the identity extends there by analytic continuation of both
sides. Checks: \(G(1)=1\); thermal case reproduces the geometric sum; against
the constructed Fock states the formula agrees to \(3\times10^{-15}\)
(`results/tests_output.json`).

## 3. Rigorous truncation (tail) bound [derived]

For any \(1<z<z_{\max}\), Markov's inequality applied to \(z^{\hat n}\) gives

\[
\varepsilon(n_{\max}) \equiv \Pr[\hat n > n_{\max}]
\le z^{-(n_{\max}+1)}\, G(z),
\]

and the bound is optimized numerically over \(z\) (`core.tail_bound`). It is
rigorous (no asymptotics) and validated to upper-bound the actual constructed
tail mass in benchmark cases (`results/tests_output.json`, factor ~20–75
conservative). Note the binding constraint is
\(z<(\lambda_{\max}+1)/(\lambda_{\max}-1)\): the *anti-squeezed* quadrature
variance controls how slowly the number tail can decay.

## 4. Certified trace-distance error [derived + literature-supported]

Let \(P\) project onto \(\{|0\rangle,\dots,|n_{\max}\rangle\}\) and
\(\varepsilon_i = \operatorname{Tr}[(\mathbb 1-P)\rho_i]\). The
gentle-measurement lemma (A. Winter, IEEE Trans. Inf. Theory 45, 2481 (1999);
M. Wilde, *Quantum Information Theory*, 2nd ed., CUP 2017, Lemma 9.4.2) gives
\(\|\rho_i - P\rho_i P\|_1 \le 2\sqrt{\varepsilon_i}\). By the triangle
inequality for the trace norm,

\[
\big|\,D(\rho_1,\rho_2) - D(P\rho_1 P, P\rho_2 P)\,\big|
\;\le\; \sqrt{\varepsilon_1} + \sqrt{\varepsilon_2},
\]

with \(\varepsilon_i\) bounded by §3. This is the certified error reported for
every trace-distance value in `results/convergence.json` and
`results/optimization.json`. The observed two-cutoff agreement is far smaller
than the certificate (the certificate pays a square root); the certificate is
what licenses the phrase *numerically converged truncated-Fock estimate with
certified error*, and it is why `exact Helstrom value` was retired.

## 5. Absolute vs relative covariance error [correction of an earlier statement]

The Stage 0 note reported the \(n_{\max}=1400\) covariance reconstruction error
as \(\approx 2\times10^{-7}\); that figure was the error *relative to*
\(\max|\sigma_{ij}|\approx165\). The absolute maximum error is
\(\approx 3.4\times10^{-5}\). Both metrics are now reported side by side in
`results/convergence.json` for every \(n_{\max}\le1400\) (the check is
\(O(n_{\max}^2)\) matrix products and is not run above 1400).

## 6a. Notebook audit and the k-quadrature correction [correction of an earlier statement]

The authors' archived Mathematica notebook (input cells only) was audited and
translated (`code/notebook_translation.py`). Two convention confirmations —
Mathematica `Power` gives the principal branch for negative real bases
(§1 confirmed from the authors' code), and α′ = β′ by symmetry — and one
material correction: the provisional uniform k-grid over [Λ, 60·max(a,1)]
under-resolved the ⟨n̂⟩_U integrand near k → Λ (weight ≈ a/2πk), producing
systematic errors up to 6.7×10⁻³ in F at the sweet spot and 6.5×10⁻² at
aL = 100 relative to the adaptive-quadrature reference. Corrected by a
geometric k-grid with kmax = 25·max(a,1) (the authors' own staged ωmax is
≈ (16–23)·a); post-fix agreement with the reference ≤ 8×10⁻⁶ over
aL ∈ [2, 100]. Earlier claim corrected: the provisional statement that the
fixed-grid quadrature was "convergence-checked" was true only of the l-grid;
the k-grid convergence check was inadequate because it doubled the point
count over an over-extended range instead of testing local resolution.

## 6. What remains uncertified [declared limitation]

The quadrature of the Bogoliubov overlap integrals (Eqs. 24–28, 32–35) is
fixed-grid trapezoidal with doubling-based sensitivity checks
(`results/sensitivity.json`), not interval arithmetic or certified quadrature.
The certified trace-distance error of §4 is therefore conditional on the
covariance matrices themselves; propagating a rigorous quadrature error into
\(\sigma\) is Stage 2 work. All Stage 1A claims are phrased accordingly.
