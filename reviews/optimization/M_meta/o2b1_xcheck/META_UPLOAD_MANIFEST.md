# Meta AI upload manifest

Download and upload these five files to one Meta AI conversation:

1. `reviews/optimization/tasks/M_META_O2B1_COVARIANCE_XCHECK.md`
2. `reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py`
3. `reviews/optimization/C_claude/o2b1_handoff/points.json`
4. `reviews/optimization/C_claude/o2b1_handoff/smoke_expected.json`
5. `reviews/optimization/C_claude/o2b1_handoff/C_O2B1_RANKING.csv`

Then paste the contents of:

`reviews/optimization/M_meta/o2b1_xcheck/META_UPLOAD_PROMPT.md`

Expected returned files:

- `M_META_XCHECK.py`
- `M_META_XCHECK_RESULTS.csv`
- `M_META_XCHECK_MATRICES.json`
- `M_META_XCHECK_REPORT.md`
- `M_META_XCHECK_ENVIRONMENT.md`

Do not provide Meta AI with Claude's or Kimi's internal commentary. The supplied ranking CSV is enough for the final comparison and should not be used to tune the independent quadrature.