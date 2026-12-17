# O2b3 | X | 2026-12-17

macOS 27.2.1 arm64, CPython 3.12.16, NumPy 2.3.5, SciPy 1.18.1, standard-library decimal. SciPy loaded from its unpacked macOS arm64 wheel via PYTHONPATH. No GPU or network needed for the calculation.

Copy the Python files to a fresh directory with these packages available. The first command writes JSON and CSV in the current directory and will replace files of those names. Preserve the submitted originals. In an independent blind exercise withhold CHECK, JSON, CSV, report and project status until the new results are locked.

```sh
export VECLIB_MAXIMUM_THREADS=2
python3 X_O2B3_REPLICATE.py
python3 X_O2B3_CHECK.py
```

CHECK contains reference numbers and runs coarse projections after the blind run. TAIL is its decimal cross-check. The coordinator repeated REPLICATE in a separate directory and obtained byte-identical JSON and CSV on this machine. Other numerical libraries can change last digits.

SHA-256 of original blind JSON
```
513583b0f5838fd72d4a745fc2b19f2d1530643fd151e54390be5824a54ec449
```
