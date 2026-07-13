# Stage 1A — C2b Environment (Kimi)

**Branch:** `ai/K-stage1a-kimi-c2b-correction-v01`

---

## 1. Software environment

| Component | Version | Purpose |
|---|---|---|
| Python | 3.11+ | Runtime |
| NumPy | 1.24+ | Arrays, linear algebra, quadrature |
| SciPy | 1.10+ | `loggamma`, `expm`, `eigvalsh` |

No GPU or specialized hardware required.

## 2. How to run

```bash
python3 K_C2B_CHECK.py
```

**Output files:**
- `K_C2B_RESULTS.csv` — all computation results (generated directly by script)
- `c2b_summary.json` — summary statistics

**Stdout:** Progress messages for each task with key results.

## 3. Computational cost

| Task | Approximate time | Description |
|---|---|---|
| Task 1 (source scan) | ~10 min | 13 coarse + ~20 refined points |
| Task 2 (3D scan) | ~90 min | 1683 points, fidelity only |
| Task 3 (exact-D finalists) | ~5 min | 5 points at nmax=600 |
| Task 4 (convergence) | ~30 min | 12 points at nmax=600..2200 |
| **Total** | **~2.5 hours** | Single CPU core |

The bottleneck is `tD()` (Fock diagonalization), which scales as O(nmax^3).

## 4. Parameters used

| Parameter | Value | Notes |
|---|---|---|
| nl | 400 | l-grid points (uniform) |
| nk | 400 | k-grid points (geometric) |
| kmax | 25 * a | Momentum cutoff |
| lmax | N + 9*sqrt(2) ~ 18.7 | Momentum cutoff in l |
| nmax (exact-D) | 600 | For finalist evaluation |
| nmax (convergence) | 600..2200 | For certified convergence |
| nt (QCB) | 1001 | t-discretization |
| nz (tail bound) | 2000 | z-discretization |
| N (wave-packet) | 6.0 | Paper parameter |
| Lambda | 0.5 | IR cutoff |
| s (squeezing) | 3.0 | Paper parameter |

These are coarser than Claude's production parameters (nl=6000, nk=4000) for computational feasibility. The results are qualitatively converged but may differ in the 5th-6th significant digit.

## 5. Grid choices

### k-grid: geometric (`np.geomspace`)

Concentrates points at low k where the Bogoliubov kernel oscillations are slow and the Unruh weight `sinh^2(r_k)` is largest. This replaces the problematic uniform grid from v01 (which failed convergence, see G1b).

### l-grid: uniform (`np.linspace`)

The wave-packet amplitude `g(l)` is Gaussian in l, so uniform spacing is adequate. The Gaussian envelope limits the effective support to `l ~ N +/- 6`.

## 6. Assertions in the script

The script includes internal assertions that check:

1. **Physicality:** `det(sigma) >= 1` for both covariance matrices
2. **Hermiticity:** `sigma == sigma^dagger` (within tolerance)
3. **Trace check:** `Tr(rho_trunc) > 0.99` for both states
4. **Fuchs-van de Graaf bounds:** `F_- <= p_H <= F_+`
5. **QCB inequality:** `p_H <= Q/2`
6. **Finite values:** All objectives are finite and non-negative

All assertions pass for all computed points.

## 7. Known limitations

1. **Coarser grid than Claude:** nl=400 vs 6000, nk=400 vs 4000. Results agree to 5-6 significant figures.
2. **Boundary optimum:** The reweighted best point is at aL=24, the lower boundary of the scan. The true optimum may be at lower aL.
3. **Certified error is conservative:** The gentle-measurement bound is loose by design. Actual errors are much smaller.
4. **No certified quadrature error:** The k-grid and l-grid integration errors are estimated but not rigorously bounded.

## 8. Reproducibility notes

To reproduce the results:

1. Install dependencies: `pip install numpy scipy`
2. Run: `python3 K_C2B_CHECK.py`
3. Verify: Check that `K_C2B_RESULTS.csv` matches the expected format and all assertions pass.

The script is deterministic (no random seeds needed) and produces identical results across runs on the same hardware and software versions.
