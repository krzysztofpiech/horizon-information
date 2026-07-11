# Preliminary Literature Matrix

This is a screening document, not a completed systematic review. Only primary or authoritative technical sources should be promoted into the final novelty assessment.

| ID | Work | Main contribution | Relevance to proposed extension | Preliminary implication |
|---|---|---|---|---|
| L-001 | Michalski & Dragan, *Phys. Rev. A* 114, 012420 (2026), arXiv:2512.24424 | Distinguishes entangled and separable two-packet preparations using one exterior Gaussian mode; fidelity bounds; detector explicitly not claimed optimal. | Direct source paper. | Leaves detector optimization and exact/controlled trace distance open. |
| L-002 | Dragan, Doukas & Martín-Martínez, *Phys. Rev. A* 87, 052326 (2013), arXiv:1207.4275 | Localized projective detection of entanglement through a horizon; mode mismatch and horizon leakage. | Closest predecessor on localized modes. | May constrain what detector optimization can claim as new. Must audit equations and optimization choices. |
| L-003 | Dragan et al., *Class. Quantum Grav.* 30, 235006 (2013) | Localized projective measurement in non-inertial frames. | Formal detector and mode-localization framework. | Possible source of admissibility constraints for detector modes. |
| L-004 | Doukas et al., *Phys. Rev. A* 87, 012306 (2013) | Accelerated observations of local and global modes, including noncompact support. | Addresses localized versus global mode issues. | Important for avoiding hidden global-observable assumptions. |
| L-005 | Lee & Fuentes, *Phys. Rev. D* 89, 085041 (2014), arXiv:1211.5261 | Spatially extended Unruh–DeWitt detectors with tailored spectral response. | Candidate route from ideal mode detector to a physical detector. | Supports a separate finite-detector work package. |
| L-006 | Falcone & Conti, *Phys. Rev. A* 107, L030203 (2023) | Observability of a particle whose wave function extends beyond a Rindler horizon. | Closely related operational interpretation of tails across a horizon. | Must determine whether their measurement optimization overlaps with ours. |
| L-007 | Nha & Carmichael, *Phys. Rev. A* 71, 032336 (2005) | Homodyne discrimination of single-mode Gaussian states. | Benchmark for a physically plausible restricted measurement. | Useful comparison against unrestricted Helstrom performance. |
| L-008 | Weedbrook et al., *Rev. Mod. Phys.* 84, 621 (2012) | Standard review of Gaussian quantum information. | Definitions, covariance conventions, Gaussian measurements. | Baseline reference, not novelty evidence. |
| L-009 | Mele et al., arXiv:2405.01431 | Trace-distance estimates for Gaussian states in learning problems. | Modern rigorous trace-norm bounds from covariance data. | May supply certified bounds or tail control instead of brute-force exact calculation. |
| L-010 | Holevo, arXiv:2408.11400 | Alternative trace-norm estimates for quantum Gaussian states. | Directly relevant to bounding the source state pair. | Test whether these bounds improve fidelity-based bounds before attempting full diagonalization. |
| L-011 | Bae & Kwek, *J. Phys. A* 48, 083001 (2015), arXiv:1707.02571 versioned review | General quantum-state discrimination. | Helstrom framework and measurement constraints. | Background and terminology. |
| L-012 | Hu, Lin & Louko, arXiv:1205.1328 | Review of detector–field interactions and operational relativistic quantum information. | Physical detector modelling and switching effects. | Helps define finite-time local detector constraints. |

## Search questions still open

1. Is there a closed trace-distance expression for zero-mean one-mode Gaussian states whose covariance matrices differ only by cross-term-induced orientation and squeezing?
2. Has optimal mode selection for Gaussian-state discrimination been solved as a generalized eigenvalue problem?
3. Has anyone optimized a Rindler wave packet directly for binary hypothesis testing rather than entanglement extraction?
4. Are there no-go theorems linking strict localization, positive frequency and finite-energy detector implementation that invalidate the broad detector class?
5. Can the two output states be simultaneously transformed into a form for which photon-number statistics yield the Helstrom measurement?

## Novelty status codes

- **N0:** not reviewed.
- **N1:** likely relevant but no direct overlap found.
- **N2:** partial overlap; scope must be narrowed.
- **N3:** direct prior solution; proposed claim invalid.

Current overall status: **N0/N1 — insufficient for a novelty claim.**
