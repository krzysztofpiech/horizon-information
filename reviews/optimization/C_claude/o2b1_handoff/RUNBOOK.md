# O2b1 handoff runbook

- Author: reviewer C (Claude, Anthropic; session model `claude-fable-5`)
- Date: 2026-07-13
- Branch: `ai/C-two-sector-o2b1-direct-d-ranking-v01`
- Purpose: portable, interruption-safe execution package for the O2b1
  moderate-cutoff direct-D ranking
  (`reviews/optimization/tasks/C_O2B1_DIRECT_D_RANKING.md`), runnable by
  other models, humans, or GitHub Actions. **This package does not change
  any formula, physical parameter, shortlist coordinate or ranking rule.**

## Package contents

| file | role |
|---|---|
| `o2b1_runner.py` | single-task CLI runner (one point × one cutoff per call) |
| `points.json` | deterministic point table: L1–L5, M1, M2, C24 (O2a2 shortlist rows 1–8) + controls SRC, S1A; production quadrature; cutoff schedule |
| `frozen_core_s1a.py` | verbatim copy of the accepted Stage 1A physics (`reviews/stage1a/C_claude/code/core.py`); the runner uses the in-repo file when present, else this copy, and **verifies SHA-256 `31c926fc…ce26ea` either way** — it refuses to run with modified physics |
| `smoke_expected.json` | pinned smoke-test reference values (SRC, nmax=100) |
| `merge_results.py` | merges task outputs into `C_O2B1_ALL_RESULTS.csv` + `C_O2B1_RANKING.csv` with the task's ranking rules |
| `workflow/o2b1_matrix.yml` | canonical copy of the GitHub Actions workflow (active copy: `.github/workflows/o2b1_matrix.yml`) |
| `requirements.txt` | pinned numpy/scipy (Python 3.11) |
| `SHA256SUMS.txt` | hashes of every file in this package |

## Binding assertions built into every task

No renormalization of truncated states (projected, unnormalized `P rho P`;
traces recorded); Hermiticity, positive definiteness, `det(sigma) >= 1`;
canonical phase equals the intended shortlist coordinate; Fuchs–van de Graaf
interval `(1−√(1−F))/2 ≤ p_H ≤ √F/2`; `p_N ≤ Q/2` within the tail allowance;
Markov/generating-function tail bounds and the gentle-measurement bound
recorded as diagnostics at every cutoff. A task that violates any assertion
fails loudly instead of writing a result.

## Local execution

```bash
pip install -r requirements.txt          # numpy==2.4.6 scipy==1.17.1
python3 o2b1_runner.py --smoke           # must print SMOKE TEST PASSED
# stage 1 (all ten points, two cutoffs), safely re-runnable:
for p in L1 L2 L3 L4 L5 M1 M2 C24 SRC S1A; do
  for n in 600 1000; do
    python3 o2b1_runner.py --point-id "$p" --nmax "$n" --resume
  done
done
python3 merge_results.py --indir results --outdir .
```

Each call writes `results/task_<point>_n<nmax>.json` and a single-row CSV,
atomically (`.tmp` + rename); `--resume` skips tasks whose JSON is complete
and valid, so an interrupted loop can simply be restarted. Order does not
matter; tasks are fully independent.

**Stage 2 (after ranking):** run `--nmax 1400` for the four best shortlist
points by `p_1000` only, then re-run `merge_results.py`. The runner rejects
`nmax > 1400` (O2b2 scope). The final report and verdict remain a
task-C deliverable built on the merged CSVs; `merge_results.py --xcheck-tol`
takes the covariance cross-check discrepancy once the independent-quadrature
comparison (task requirement) is available — without it, candidates that
beat the source beyond both drifts are labelled `pending covariance
cross-check`, never `provisionally beats source`.

## GitHub Actions execution

The workflow `o2b1-direct-d-matrix` (manual `workflow_dispatch`) runs the
matrix {L1…L5, M1, M2, C24, SRC, S1A} × `nmax_list` (default `600,1000` —
stage 1; **do not** include 1400 in the first dispatch). Every job runs the
smoke test first, then its single task, and uploads a separate artifact
`o2b1-<point>-n<nmax>`. Collect and merge locally:

```bash
gh run download <run-id> --dir artifacts
python3 merge_results.py --indir artifacts --outdir .
```

Note: the active workflow file must exist on the branch being dispatched
(and on the default branch for UI visibility); dispatch via
`gh workflow run o2b1-direct-d-matrix --ref <branch> -f nmax_list=600,1000`.

## Resources (measured on the authoring container, 4 vCPU)

| task | wall time | peak memory |
|---|---|---|
| smoke (SRC, nmax=100, incl. production sectors) | ~8 s | < 1 GB |
| single task, nmax=600 | ~8 s | < 1 GB |
| single task, nmax=1000 | ~25–40 s (est.) | ~1.5 GB |
| single task, nmax=1400 (stage 2) | ~1–3 min (est.) | ~2.5 GB |

On 2-vCPU GitHub runners expect roughly 2–4× these times; the dominant costs
are the production sector integrals (~7 s here) and the complex
diagonalization (~O(nmax³)). All 20 stage-1 tasks fit comfortably within
default runner limits.

## Scope guards

- No `nmax > 1400` (enforced by the runner).
- No continuous/3D direct-D optimization and no final certification in this
  package (the small sensitivity crosses of O2b1 §Local sensitivity are to
  be run only after the stage-1 ranking, as separate single-point runner
  calls at the six cross coordinates of the two best candidates — the
  coordinates follow from the ranking, so they are not pre-baked here).
- The independent-quadrature covariance cross-check (Gemini G1b-style
  piecewise grid) is a separate deliverable assigned by the project lead; it
  feeds `--xcheck-tol` at merge time.
