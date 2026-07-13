# Claude Spot-Check Manifest

## Frozen reference

- Reviewer/model: C — Claude
- Branch: `claude/github-repo-access-hw6bmg`
- Result commit: `bd7d633d6a6c56d633fad9aa5eb2c6da58a40e14`
- Directory: `reviews/reviewer_1_spot_check/`
- Source paper: `01_source_paper/archive/Michalski_Dragan_2026_arXiv_2512.24424v2.pdf`
- Source-paper SHA-256: `87c5fa3bb6d763a613de0cf4b89f4b50e33e36d25d20cdfce0d65176aca208f1`

## Provisional numerical claims

For `N=6`, `Lambda=1/2`, `c=L=1`, `s=3`:

- source-detector fidelity minimum near `aL = 34.375`: `F = 0.1990085893`;
- fidelity error window: `[0.0525094, 0.2230519]`;
- Gaussian QCB upper estimate: `p <= 0.1789033`;
- truncated-Fock trace-distance estimate at `nmax=1400`: `D = 0.7910823`;
- corresponding provisional Helstrom estimate: `p = 0.1044589`;
- candidate reweighting `c_A/c_B = 1.1`, phase `0`: provisional `p = 0.0942571`.

## Known limitations requiring correction or verification

1. The report calls the Fock result `exact`; it is not mathematically exact until the tail/truncation error is certified.
2. The direct exact-D objective was not optimized over the full magnitude/phase grid. Fidelity and QCB were optimized, then exact D was evaluated at the fidelity-optimal point. Therefore `c_A=1.1` is an improving candidate, not yet the proved exact-D optimum.
3. Reproduction was compared primarily with figures read visually. Zenodo data comparison is still required.
4. Fixed-grid trapezoidal quadrature was convergence-checked but not certified.
5. The Fock trace deficit and two-cutoff agreement are useful diagnostics but are not by themselves a rigorous trace-distance error bound.
6. The reported covariance reconstruction error at `nmax=600` is substantial; the `nmax=1400` absolute error is about `3.4e-5`, described as about `2e-7` only after relative scaling. Both absolute and relative metrics must be reported.
7. The acceleration minimum was located on a relatively sparse refinement grid and must be optimized more accurately.
8. The left-sector principal-logarithm convention must be checked analytically and against Zenodo outputs, not only validated by visual curve similarity.

## Integrity rule

Independent validators may inspect Claude's outputs and code, but their primary numerical implementation must be written independently. Any copied function or formula must be explicitly identified.
