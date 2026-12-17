# Claude O2b1 — Moderate-cutoff direct trace-distance ranking

## Purpose

O2a2 closed the covariance-screening domain and produced eight physically distinct finalists. This task determines whether any shortlisted family-L or family-M candidate actually improves the Helstrom error relative to the canonical source detector.

This is a **ranking and convergence-diagnostic task**, not final certification and not continuous optimization.

## Work branch and output directory

Work only on:

`ai/C-two-sector-o2b1-direct-d-ranking-v01`

Write only to:

`reviews/optimization/C_claude/o2b1/`

Do not modify O1, O2a, O2a2 or the frozen Stage 1A packages.

## Inputs

Read:

- `reviews/optimization/C_claude/o2a2/C_O2A2_SHORTLIST.csv`
- `reviews/optimization/C_claude/o2a2/C_O2A2_REPORT.md`
- `reviews/optimization/C_claude/o2a2/C_O2A2_PROJECT_AUDIT.md`
- `reviews/stage1a/STAGE1A_DECISION.md`
- accepted Stage 1A Fock and tail-bound implementation on `ai/C-stage1a-claude-author-response-v01`

## Points to evaluate

Evaluate all eight O2a2 shortlist points plus two external controls:

1. canonical source detector: `(aL=38.7005, mag=1, phase=0)`;
2. former Stage 1A reweighted point: `(aL=28.25, mag=1.0875, phase=0.06545)`.

Recompute every covariance matrix from the coordinates with production quadrature. Do not copy rounded covariance values or objective values from earlier CSV files.

## Covariance requirements

For every point use at least:

- geometric `k` grid, `nk=4000`;
- linear `l` grid, `nl=6000`;
- `kmax_fac=25`;
- `lspan=9`.

For the best two ranked shortlist points and the source control, cross-check the covariance objectives with one independent nonuniform quadrature implementation, preferably the piecewise grid validated in Gemini G1b. Report componentwise covariance differences, not only fidelity differences.

Check:

- positive definiteness;
- `det(sigma) >= 1`;
- Hermiticity;
- fidelity and corrected QCB;
- phase represented canonically and compared with the intended shortlist coordinate.

## Fock construction

Use the accepted Stage 1A construction, with these binding rules:

1. Construct projected, **unnormalized** Fock matrices `P rho P`.
2. Never renormalize either state after truncation.
3. Record the trace retained for both states.
4. Compute
   - `D_N = 0.5 ||P rho_ent P - P rho_sep P||_1`;
   - `p_N = (1-D_N)/2`.
5. Compute the Markov/generating-function tail bounds and the gentle-measurement bound for every evaluated cutoff, but treat them as diagnostics at this stage.
6. Use the correct Fuchs–van de Graaf interval:
   `(1-sqrt(1-F))/2 <= p_H <= sqrt(F)/2`.
7. Check `p_N <= Q/2` with allowance for the reported truncation bound.

## Cutoff schedule

For all ten points compute at:

- `nmax=600`;
- `nmax=1000`.

For the four best shortlist points according to `p_1000`, also compute:

- `nmax=1400`.

If any of the following occurs at a point, label its ranking unresolved rather than silently accepting it:

- retained trace below `0.99999` at `nmax=1000`;
- `|p_1000-p_600| > 2e-4`;
- an inequality fails beyond the available tail allowance;
- numerical diagonalization is unstable.

Do not run `nmax>1400` in O2b1. Final large-cutoff certification belongs to O2b2.

## Ranking rules

1. Rank the eight shortlist candidates by `p_1000`.
2. Report the `nmax=600 -> 1000` drift.
3. For the top four, report the `1000 -> 1400` drift.
4. If two candidates differ by less than the larger of their observed cutoff drifts, classify them as a tie group.
5. Compare every candidate with the canonical source value recomputed in the same implementation.
6. A candidate may be described as `provisionally beating the source at moderate cutoff` only if the improvement exceeds:
   - its observed cutoff drift;
   - the source cutoff drift;
   - the covariance cross-check discrepancy.
7. Do not call the best ranked point an optimum. Use `best ranked O2b1 candidate`.

## Local sensitivity

For the two best ranked shortlist points only, evaluate a very small direct-D sensitivity cross at `nmax=600`:

- `aL +/- 0.0625`;
- magnitude `+/- 0.0125`;
- phase `+/- 0.025`, wrapped periodically;

varying one coordinate at a time. This is diagnostic only. Do not launch a 3D direct-D optimization.

## Required outputs

Create exactly six files:

1. `C_O2B1_RANK.py`
2. `C_O2B1_ALL_RESULTS.csv`
3. `C_O2B1_RANKING.csv`
4. `C_O2B1_REPORT.md`
5. `C_O2B1_PARAMS.json`
6. `C_O2B1_ENVIRONMENT.md`

The script must generate both CSV files directly. Include row-count assertions and a deterministic mapping from each shortlist row to its label.

## Report requirements

The report must clearly separate:

- covariance-level values;
- truncated-Fock direct-D estimates;
- observed cutoff convergence;
- Markov/gentle tail bounds;
- covariance cross-check discrepancies;
- ranking ties or unresolved points.

End with exactly one verdict:

- `FAMILY L PROVISIONALLY BEATS SOURCE`
- `NO SHORTLIST CANDIDATE RESOLVES BELOW SOURCE`
- `RANKING INCONCLUSIVE AT O2B1 CUTOFFS`

## Stop condition

After writing the six files, stop. Do not run `nmax>1400`, do not perform continuous direct-D optimization and do not start final certification or independent replication.
