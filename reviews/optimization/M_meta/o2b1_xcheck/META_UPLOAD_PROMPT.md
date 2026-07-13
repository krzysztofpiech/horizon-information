# Prompt to paste into Meta AI

You are acting as an independent numerical reviewer for a quantum-information calculation.

I am uploading five files:

1. `M_META_O2B1_COVARIANCE_XCHECK.md` — binding task instructions;
2. `frozen_core_s1a.py` — frozen accepted reference implementation;
3. `points.json` — exact coordinates and parameters;
4. `smoke_expected.json` — pinned smoke-test values;
5. `C_O2B1_RANKING.csv` — existing results to compare only after the independent work is finished.

Follow the task file exactly.

Important restrictions:

- Do not modify the uploaded reference files.
- Do not replace the requested independent piecewise k-quadrature with the same single geometric grid used in the reference implementation.
- Do not tune the new grid after looking at the reference results.
- Do not renormalize truncated Fock matrices.
- Do not manually invent or reconstruct output numbers if your environment cannot execute the code.
- If you cannot run Python or retain generated files, say `META COULD NOT EXECUTE` and stop.
- Save and return all five required output files, not only a prose summary.
- Do not begin nmax=1400, optimization, or any calculation outside SRC, L1 and L2.

Begin by listing the uploaded filenames and confirming that all five are readable. Then run the smoke test before writing the independent implementation.