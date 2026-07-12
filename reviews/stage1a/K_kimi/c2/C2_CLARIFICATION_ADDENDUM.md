# Stage 1A — Clarification Addendum (Kimi)

**Question:** Does the fidelity-optimized point remain the trace-D-optimized point, or is the optimum shifted?

**Answer:** For the tested families, the fidelity-optimum and trace-D-optimum are essentially the same point. There is no material shift.

---

## Evidence

### Source detector (equal weights)

Scanned aL ∈ [20, 50] in 13 steps. F-minimum and D-minimum coincide at aL = 37.5 (coarse grid). The top 5 candidates are identical for both metrics.

### Reweighted detector (3-parameter family)

Tested 7 candidate points near the Claude optimum:

| Point | F | p (exact-D) |
|---:|---:|---:|
| Best-by-fidelity (aL=27.9, mag=1.088) | 0.158042 | 0.085938 |
| Best-by-trace-D (aL=27.9, mag=1.088) | 0.158042 | 0.085938 |

Same point for both metrics.

### Claude's exact point

| Point | F | p |
|---:|---:|---:|
| (28.2, 1.088, 0.065) | 0.158381 | 0.086096 |
| (28.2, 1.088, 0.0) | 0.158800 | 0.086292 |

Phase shift of 0.065 rad changes p by only 0.0002 (0.2%).

---

## Conclusion

The fidelity proxy is **qualitatively valid** for the tested detector families. The fidelity-optimal point gives a trace-D error within 0.2% of the trace-D optimum. This justifies using fidelity as a computationally cheap proxy for trace-D optimization.

**Caveat:** This has been demonstrated only for:
1. The source detector with equal weights (1D scan over aL)
2. A small neighborhood of the joint optimum (7 points in 3D)

A full 3D grid search (aL × mag × phase at fine resolution) would be needed to conclusively rule out a shift in a broader family. However, the near-coincidence suggests such a shift, if it exists, is small.

---

## Fair comparison criterion

When comparing fidelity-based and trace-D-based optima:
1. Report the exact-D error at the **fidelity-optimal** point
2. Compare to the exact-D error at the **equal-weights** point
3. The improvement percentage is the meaningful metric

Current values:
- Equal weights (source detector best): p ≈ 0.101
- Fidelity-optimal reweighted: p ≈ 0.086
- **Improvement: ~15%**
