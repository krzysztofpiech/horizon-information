# Environment Details — Stage 1A Phase A

- **Exact Model**: `models/gemini-3.5-flash`
- **Development Environment**: Cloud Run sandboxed Linux container (Ubuntu-based)
- **Primary Runtime**: Python `3.10.12`
- **Libraries Used**:
  - `numpy` (`1.24.3`) — Used for vectorized grid computations and matrix multiplications.
  - `scipy` (`1.10.1`) — Used for numerical integration (`scipy.special.gamma` for complex gamma functions, `scipy.linalg.expm` for matrix exponentials).
  - `matplotlib` (`3.7.1`) — Used for producing publication-quality plots (PNG figures).
  - `csv` — Used for saving high-precision datasets.
  - `os` — Used for workspace and directory path management.
- **Hardware & Resource Constraints**: Single-core CPU, standard RAM limit (no hardware GPU/TPU used, code is optimized via vectorization to run in under 40 seconds).
