# Reviewer 1 — Computational Spot-Check

**Status:** reviewer verification aid. This is *not* the project's independent
replication (roadmap Stage 2), which must still be performed and documented
under `02_replication/`. This code may serve there only as a cross-check
reference, not as the primary implementation.

## What is implemented

`spot_check.py` — independent implementation of Eqs. (13)–(35) of
arXiv:2512.24424v2 in units \(c = L = 1\), with the paper's figure parameters
\(N = 6\), \(\Lambda = c/2L\):

1. packet spectra (Eq. 29), Bogoliubov kernel (Eqs. 30–31, principal branch of
   \((l/a)^{ik/a}\) in the left-moving sector), overlap integrals (Eqs. 24–28);
2. covariance matrices (Eqs. 13–14), Gaussian fidelity (Eq. 15) and the
   error-probability bounds (Eqs. 16–17) — the paper's pipeline, for comparison
   with its Figs. 4–6;
3. **beyond the paper:** the Gaussian quantum Chernoff bound
   (Pirandola & Lloyd, PRA 78, 012331 (2008)); the **exact trace distance and
   Helstrom error** via truncated-Fock construction of both density operators
   (Williamson + rotation + squeeze of a thermal state, covariance-validated);
   and a two-parameter reweighting \(\psi_R(c_A, c_B)\) of the paper's Eq. (23)
   detector, testing whether the equal-weight ansatz is optimal within its own
   two-sector family.

## Outputs

- `results.json` — all numerical results;
- `fidelity_check.png` — fidelity and Unruh-occupation curves vs \(aL/c^2\)
  (to be compared with the paper's Figs. 4–5);
- `results.md` — reviewer's summary and interpretation.

## Caveats

- Quadrature is fixed-grid trapezoidal with convergence spot-checks, not
  certified quadrature; the Stage 2 replication should use certified error
  propagation as specified in the memorandum (WP1/WP2 controls).
- The branch convention in Eq. (30) for the left-moving sector is inferred
  (principal logarithm); agreement with the paper's Fig. 4 shapes validates it
  a posteriori, and disagreement would indicate a convention issue to audit at
  Stage 1 against the paper's Zenodo dataset (10.5281/zenodo.20801173).
- Fock truncation error is monitored via trace deficit and cutoff doubling,
  not via a formal tail bound (which WP2 requires).
