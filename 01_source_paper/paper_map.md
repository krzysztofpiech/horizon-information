# Source Paper Map

**Paper:** Patryk Michalski and Andrzej Dragan, “Detection of quantum entanglement across the event horizon,” *Physical Review A* 114, 012420 (2026), arXiv:2512.24424v2.

## Intuitive map

The calculation has five layers:

1. prepare two different global states with identical local thermal marginals;
2. place one packet mainly on each side of a Rindler/event horizon;
3. choose one detector mode available in region I;
4. compute the one-mode Gaussian covariance matrix seen by the detector;
5. use fidelity to bound the best binary discrimination error.

The paper’s novelty depends on the exterior tail of the packet associated with Alice. If its two overlaps with Rob’s mode vanish, the output covariance matrices become identical.

## Model assumptions

| Item | Paper choice | Audit status |
|---|---|---|
| Field | real massless scalar | provisionally accepted |
| Dimension | 1+1 effective radial model | provisionally accepted |
| Background | Schwarzschild near horizon approximated by Rindler | provisionally accepted |
| Backreaction | absent | explicit limitation |
| Collapse dynamics | packet evolution neglected | explicit limitation |
| Initial modes | orthogonal positive-frequency Minkowski packets | requires normalization audit |
| Detector | one positive-frequency region-I Rindler packet | requires operational audit |
| Initial entangled state | two-mode squeezed vacuum | standard, verify conventions |
| Comparator | product of matching thermal marginals | standard, verify covariance derivation |
| Decision task | equal-prior minimum-error discrimination | standard |
| Metric used numerically | Gaussian fidelity | verified as stated, formula audit pending |

## Equation dependency map

### Geometry and modes

- Eq. (1): Klein–Gordon inner product.
- Eq. (2): Minkowski positive-frequency plane waves.
- Eqs. (3)–(4): region-I Rindler coordinates and modes.

### State preparation

- Eqs. (5)–(6): two-mode squeezed vacuum.
- Eq. (7): thermal marginal.
- Eq. (8): separable product comparator.

### Detector output

- Eq. (9): covariance convention.
- Eqs. (10)–(11): detector overlaps \(\alpha,\alpha',\beta,\beta'\).
- Eq. (12): Unruh occupation contribution.
- Eqs. (13)–(14): entangled and separable covariance matrices.

### Discrimination

- Eq. (15): fidelity for zero-mean one-mode Gaussian states.
- Eqs. (16)–(17): Fuchs–van de Graaf-based bounds on the minimum error.

### Concrete packet construction

- Eqs. (18)–(21): Gaussian Minkowski packets, directional restriction and infrared cutoff.
- Eqs. (22)–(23): candidate detector modes; Eq. (23) is stated to be not necessarily optimal.
- Eqs. (24)–(28): overlap and noise integrals.
- Eqs. (29)–(35): transformation coefficients and numerical integral inputs.

## Central logical implication

For the selected state family:

\[
\alpha=\alpha'=0
\quad\Rightarrow\quad
\sigma=\sigma_s
\quad\Rightarrow\quad
p_{\mathrm{err}}^{\min}=1/2.
\]

Conversely, nonzero \(\alpha\) or \(\alpha'\) introduces covariance cross terms. The paper interprets this as enabling, in principle, discrimination between the selected entangled and separable preparations.

The converse must be stated carefully: nonzero covariance difference implies nonidentical Gaussian states, but practical detectability depends on copies, measurement class, resources and numerical size.

## Results to reproduce

1. Normalization constants for all packets.
2. Overlaps \(\alpha,\alpha',\beta,\beta'\).
3. Unruh occupation \(\langle\hat n\rangle_U\).
4. Physicality of each covariance matrix.
5. Fidelity curves versus \(aL/c^2\) for \(s=1,2,3\).
6. Unruh-particle curve.
7. Upper and lower error bounds for \(s=3\).
8. Location and value of the minimum fidelity/error-bound region.

## Statements requiring restraint

- “Across the horizon” describes correlations of globally prepared modes; it must not be paraphrased as a signal crossing outward.
- “Entanglement witness” applies to the particular state family and comparator, not necessarily to arbitrary unknown field states.
- “Optimal configuration” in the plotted parameter scan does not mean globally optimal detector mode.
- The reported \(p_{e,\min}\lesssim0.22\) is an upper bound derived from fidelity, not an exact Helstrom error.
- The paper suggests a perspective on aspects of the information problem; it does not establish information recovery or unitarity.

## Audit priorities

1. Derive Eqs. (13)–(14) independently, including all complex conjugations and factors of two.
2. Verify that Eq. (23) has unit Klein–Gordon norm and uses only admissible region-I positive-frequency modes.
3. Test infrared-cutoff sensitivity.
4. Check numerical data and integration conventions against the open Zenodo dataset.
5. Determine whether output states have a special common Gaussian normal form simplifying trace distance.
