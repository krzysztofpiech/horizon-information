# O2b3 acceptance record

- **Decision:** ACCEPTED. The O2b2 result is independently replicated.
- **Date:** 2026-12-17
- **Decision by:** the project owner (project lead), on the basis of the
  technical check below.
- **Technical check by:** reviewer C (Claude; session model
  `claude-opus-5-5`).
- **Conflict of interest (declared):** reviewer C authored the O2b2 result
  that O2b3 replicates. C's role here is limited to a technical audit of the
  replication. The acceptance decision is the project lead's.
- **Replication reviewed:** reviewer X (OpenAI Codex), branch
  `ai/X-o2b3-independent-replication-v01`, head `4ea9df9`;
  files in `reviews/optimization/X_codex/o2b3/`.
- **Task:** `reviews/optimization/tasks/O2B3_INDEPENDENT_REPLICATION.md`.

## Technical audit findings

1. **Code independence [verified].** `X_O2B3_REPLICATE.py` contains none of
   the frozen-core identifiers:
   - no `w_u`, `sector_integrals`, `overlaps_from_sectors`,
     `covariance_pair` or `gaussian_rho_fock`;
   - no core import;
   - no trapezoid or geometric-grid quadrature;
   - no matrix-exponential squeeze.

   The method differs at every layer:
   - analytic reduction of both sectors to Fourier integrals in a
     logarithmic variable;
   - composite Gauss–Legendre quadrature;
   - Fock entries from a Bargmann-kernel recurrence instead of an
     exponentiated squeeze operator.

   It also comes from a different provider (OpenAI) than all earlier
   computations.
2. **Protocol [verified, with a disclosed limitation].** The blind file
   (`0117c65`) was committed before the code and the results. Blinding
   applied to the computational worker only. The coordinator saw the
   reference values; this is disclosed in the X report. As with K3, the
   blinding is procedural, not cryptographic.
3. **Acceptance tolerances [verified].** All task tolerances are met:

   | quantity | SRC difference | L1 difference | tolerance |
   |---|---|---|---|
   | F | 9.1×10⁻⁹ | 3.8×10⁻⁸ | 1×10⁻⁵ |
   | Q/2 | 5.2×10⁻⁹ | 2.8×10⁻⁸ | 1×10⁻⁵ |
   | p_H at nmax = 2200 | 5.7×10⁻⁹ | 1.7×10⁻⁸ | 2×10⁻⁶ |

   The reduction differs by 1.2×10⁻⁸ (tolerance 2×10⁻⁶). Physicality and
   the Fuchs–van de Graaf and QCB inequalities hold.
4. **The residual differences are explained, with the correct sign
   [derived].** X's quadrature is converged to ~10⁻¹⁴ at L1. O2b2 measured
   that refining the production grid moves p up by +1.33×10⁻⁸ (L1) and
   +4.35×10⁻⁹ (SRC), i.e. toward X's values. The remaining gaps are
   3.9×10⁻⁹ (L1) and 1.4×10⁻⁹ (SRC). The discrepancy is therefore the
   production quadrature error of O2b2, about 1.7×10⁻⁸ at L1. This lies
   inside O2b2's conservative quadrature component of 1.2×10⁻⁷, which the
   replication confirms.

## Accepted statement

In the source paper's model at N = 6, Λ = c/2L, s = 3, two independent
implementations agree on the following.

| detector | p_H |
|---|---|
| source (equal weights) | 0.101005 |
| L1, two-sector reweighting (aL = 4.7890625, \|c_A/c_B\| = 1.8140625, phase = 2.638219114160645) | 0.078125 |

L1 reduces the equal-prior Helstrom error by 0.022880 (22.65 %). The
agreement is within 2×10⁻⁸. Fock truncation is rigorously certified;
quadrature is convergence-checked in both implementations, not
interval-certified.

## Still not established

- an optimum of the detector family; the valley around L1 is nearly flat;
- interval-certified quadrature;
- any other parameter set (N, Λ, s);
- the physical interpretation of the low-acceleration family (Stage 1,
  issue #3);
- any statement about black-hole information.

## Follow-up actions

- **O2b2a:** record the defective diagnostic columns in its project audit
  (`C_O2B2_REPORT.md` §2).
- **Stage 1 / critical audit:** next major step; proposed reviewer: Astra.
  Questions are listed in `00_project/PROJECT_STATUS.md` §5.
- **Issue #6:** its completion criteria appear to be met; closing it is the
  project lead's decision.
