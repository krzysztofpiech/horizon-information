# K / T2 computational environment

## Software

| component | version |
|---|---|
| Python | 3.12.16 |
| NumPy | 2.4.4 |
| SciPy | 1.18.1 |
| mpmath | 1.3.0 |

The producer run used a local macOS managed Python environment. No GPU, network database or external measurement code was used.

## Input

- File: `reviews/optimization/X_codex/o2b3/X_O2B3_BLIND.json`
- Base commit: `930a4c87832cb56bf43fad959c2610620999832a`
- Git blob: `1fde9a0f27c3549014f5f7c00339327ab7e8e40b`
- File SHA-256: `513583b0f5838fd72d4a745fc2b19f2d1530643fd151e54390be5824a54ec449`
- Arrays consumed: `SRC.E`, `SRC.S`, `L1.E`, `L1.S`; fidelity and QCB fields are used as consistency/comparison values.
- Helstrom references and detector coordinates: `reviews/TASK_BOARD.md`, T2 specification.

## Reproduction

From a repository checkout with the four required files in this directory:

```bash
python -m pip install numpy==2.4.4 scipy==1.18.1 mpmath==1.3.0
python reviews/measurement/K_kimi/t2/K_T2_MEASURE.py
```

The script verifies the input checksum and positive-definiteness, writes only `K_T2_RESULTS.csv` in its own directory, and checks:

- fidelity against the input JSON to 1×10⁻¹²;
- homodyne analytic error against direct density quadrature to 2×10⁻¹¹;
- heterodyne results at 50 and 70 decimal digits to 1×10⁻¹²;
- polar Gaussian normalization to 1×10⁻³⁵;
- p_H ≤ p_hom* and p_H ≤ p_het.

Homodyne uses a 4096-point periodic scan and bounded refinement of every coarse local minimum. Heterodyne uses exact radial integration and mpmath angular quadrature split at conic roots. The stated checks are numerical convergence checks, not interval arithmetic.
