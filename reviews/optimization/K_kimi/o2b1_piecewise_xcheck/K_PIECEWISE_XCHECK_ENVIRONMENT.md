# K3 Environment

| Component | Version |
|---|---|
| Python | 3.11.12 |
| NumPy | 2.4.6 |
| SciPy | 1.17.1 |

**Frozen core:** /mnt/agents/output/horizon-o2b1/reviews/optimization/C_claude/o2b1_handoff/frozen_core_s1a.py
**SHA-256:** 31c926fccb800abfea0bc466315913aa3d65531226e17c18e995539598ce26ea

**Grid design:** Four-segment piecewise (see K_PIECEWISE_XCHECK_REPORT.md)
**L-grid:** linear, nl=6000, [Lambda, N+9*sqrt(2)]
**K-grid:** piecewise nonuniform, two resolutions (~4k and ~8k nodes)
**Model:** N=6.0, Lambda=0.5, s=3.0

**Computational cost:**
- Smoke: ~7s
- Per-point frozen: ~6.5s
- Per-point pw4k: ~6.5s
- Per-point pw8k: ~13s
- Total: ~120s for SRC+L1+L2 (all three methods + D_N)

**No GPU.** Single CPU core.
