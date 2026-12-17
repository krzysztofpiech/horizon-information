# C_O2B2 environment

- Reviewer ID: C (Claude, Anthropic; session model `claude-opus-5-5`)
- Date: 2026-12-17
- Branch: `claude/github-repo-access-hw6bmg` (the session's designated
  development branch; it was brought up to date by merging
  `ai/K-o2b2a-local-direct-d-sensitivity-v01`, the most advanced project
  branch). The project lead may move this package to an `ai/C-…` branch per
  `reviews/REVIEW_PROTOCOL.md`.
- Task: O2b2 certification (scope stated in `C_O2B2_REPORT.md` §1, because no
  project-lead task file existed for this stage).

## Software

- Python 3.11, numpy 2.4.6, scipy 1.17.1 (scipy-openblas), mpmath 1.3.0
- Physics: `reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py`,
  SHA-256 `31c926fccb800abfea0bc466315913aa3d65531226e17c18e995539598ce26ea`,
  verified at load time (the script refuses to run on mismatch).
- Deterministic; no stochastic components.

## Run

```
cd reviews/optimization/C_claude/o2b2
pip install numpy==2.4.6 scipy==1.17.1 mpmath==1.3.0
python3 C_O2B2_CERTIFY.py --resume          # all stages, skips finished ones
python3 C_O2B2_CERTIFY.py --stage budget    # rebuild tables and verdict
```

Each stage writes `results/<stage>.json` atomically, so an interrupted run
continues from the last finished stage.

## Resources (4 vCPU, 15 GB container)

| stage | wall time | peak memory |
|---|---|---|
| inputs (17 covariance + 17 Fock evaluations at nmax ≤ 1400) | ~40 s | < 1 GB |
| fock (3 points × 4 cutoffs, projection from nmax+600; 4200-dim margin check) | ~6 min | ~2 GB |
| quadrature (3 points × 3 refined grids) | ~3 min | < 2 GB |
| stencil (2 × 27 + 2 direct-D evaluations at nmax = 1000) | ~4 min | < 1 GB |
| budget | < 1 s | — |

Measured total for `fock quadrature stencil`: 811 s.
