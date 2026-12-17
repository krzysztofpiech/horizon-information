# Task T3 — Execution Environment & Reproducibility Manifest

- **Reviewer ID**: G (Producer)
- **Model / Provider**: Google Gemini
- **Date**: 2026-12-17
- **Target Directory**: `reviews/robustness/G_gemini/t3/`

## Runtime Environment

- **OS / Kernel**: `Linux-4.19.0-gvisor-x86_64-with-glibc2.36`
- **Architecture**: `x86_64`
- **CPU Cores**: `2`
- **Python**: `3.11.2`
- **NumPy**: `1.24.2`
- **SciPy**: `1.10.1`
- **mpmath**: `1.2.1`
- **Total Production Wall Time**: `987.1 s` (all 7 configurations, Step 0 baseline controls, periodic two-sector screening, exact-projection Bargmann Fock convergence up to `nmax=10000` at `s=4`, and 2x quadrature checks with 50-digit `mpmath` FvG bounds)

## Exact Reproduction Command

Run from the repository root:

```bash
python3 -u reviews/robustness/G_gemini/t3/G_T3_ROBUSTNESS.py
```

This reads `reviews/robustness/G_gemini/t3/G_T3_PARAMS.json` and regenerates:
- `G_T3_RESULTS.csv`
- `G_T3_SCREEN_SUMMARY.csv`
- `G_T3_FOCK_CONVERGENCE.csv`
- `G_T3_QUADRATURE_CHECK.csv`
- `G_T3_SUMMARY.json`

## Deliverable SHA-256 Checksums

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `reviews/robustness/G_gemini/t3/G_T3_FOCK_CONVERGENCE.csv` | 16902 | `d2db24e32a5f128ea7c3934ea1ee4015e75cb235ab10a0f799f10e3714c5edd6` |
| `reviews/robustness/G_gemini/t3/G_T3_PARAMS.json` | 2178 | `f6e45f8b386fd82fb02930aab2d6fa9825f3c174f2f9bed2f2b87961f673e982` |
| `reviews/robustness/G_gemini/t3/G_T3_QUADRATURE_CHECK.csv` | 2558 | `309906a8f2f8442a4d26602e49f3f63ae957c968670b1e7f6ea228a3da302466` |
| `reviews/robustness/G_gemini/t3/G_T3_REPORT.md` | 28552 | `65242362a64b2d5dcd68ab91e2acfa84b5eecb0eb59982c1b80d41ef1a496179` |
| `reviews/robustness/G_gemini/t3/G_T3_RESULTS.csv` | 6699 | `b254b6ada2c147188a64d1c3d675add6ee7829d56791449431c549f76eb5bbb3` |
| `reviews/robustness/G_gemini/t3/G_T3_ROBUSTNESS.py` | 56500 | `9491ccf352b996164be7cf63f2e15820a60fe14b7da123fa1c78b6d7c03517a6` |
| `reviews/robustness/G_gemini/t3/G_T3_SCREEN_SUMMARY.csv` | 2624 | `cade130899cd4ca5b9847fffa606f2e8397b4824d8705dc13ea97d1c490dd63e` |
| `reviews/robustness/G_gemini/t3/G_T3_SUMMARY.json` | 15029 | `6a475dd96399e7a5e64eae5c419226338f89e0f1fedc40b636b670f54379cfa9` |
