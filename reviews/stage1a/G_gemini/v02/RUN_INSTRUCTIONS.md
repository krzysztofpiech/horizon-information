# RUN_INSTRUCTIONS — Stage 1A Phase A v02

This document details the command and steps required to execute the physically faithful replication pipeline (`Phase A v02`).

---

## Prerequisite Libraries

The replication script runs on any standard Python 3.10+ environment. The required external libraries are:
- `numpy` (for grid representation and array vectorization)
- `scipy` (specifically `scipy.special.loggamma` for robust evaluation of the mode prefactors)

All libraries are pre-installed in the development environment.

---

## How to Execute the Replication Pipeline

To run the replication and check the numerical outputs:

```bash
python3 G_gemini_stage1a_phaseA/code/reproduce_source_v02.py
```

### Outputs Generated

Running the script produces:
1. **Stdout Table**: Displays real-time outputs of the calculated parameters:
   - Proper acceleration ($a$)
   - Unruh occupation number ($n_U$ with the exact Bose-Einstein thermal factor)
   - Gaussian state fidelity ($F$) for squeezing parameters $s = 1.0, 2.0, 3.0$
   - Separate values of mode parameters `betaPrime` and `alphaPrime` on their respective domains, along with their absolute differences.
   - Analytical Helstrom limits for $s = 3.0$.
2. **Pristine CSV Dataset**: Saved directly to `G_gemini_stage1a_phaseA/results/source_check_v02.csv` with 8 decimal place precision for all metrics.
