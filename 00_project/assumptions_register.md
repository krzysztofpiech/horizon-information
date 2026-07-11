# Assumptions Register

Use one entry per material assumption. Every assumption must be classified as physical, mathematical, numerical or interpretive.

| ID | Assumption | Type | Status | Risk if false | Planned test |
|---|---|---|---|---|---|
| A-001 | The exterior restriction of the considered field states is well defined in the chosen operational setting. | Mathematical/physical | Unverified | Project foundation fails | QFT reviewer audit |
| A-002 | The detector mode can be chosen entirely within the exterior observable algebra. | Physical | Unverified | Apparent information access may be non-local | Algebra and support audit |
| A-003 | Positive-frequency localization tails are physically relevant rather than a coordinate or mode-selection artefact. | Physical | Unverified | Effect may lack operational meaning | Compare detector models and coordinates |
| A-004 | The source paper's covariance matrices and overlaps are numerically reproducible. | Numerical | Unverified | Extension rests on unstable results | Independent implementation |
| A-005 | Fidelity bounds leave scientifically meaningful room for improved discrimination analysis. | Methodological | Unverified | Exact calculation may add little | Literature audit and numerical comparison |
| A-006 | A physically constrained optimization class can be stated without hidden global access. | Physical/mathematical | Unverified | Optimization result may be unphysical | Reviewer validation before computation |
| A-007 | Finite Fock-space truncation can be controlled with explicit error bounds for the parameter region studied. | Numerical | Unverified | Trace-distance estimates may be unreliable | Tail-bound derivation and convergence tests |
| A-008 | Detecting correlations does not by itself imply signalling from behind the horizon. | Interpretive/physical | Established principle, application to be checked | Overclaiming and causal inconsistency | Explicit no-signalling analysis |
| A-009 | A result in the stationary Rindler approximation need not survive dynamical collapse. | Physical | Working caution | Premature relevance to black holes | Dynamic-model extension |
| A-010 | Information accessible from tails may scale too weakly to matter for black-hole unitarity. | Physical | Open hypothesis | Mechanism irrelevant to paradox | Capacity and scaling analysis |

## Status vocabulary

- **Established:** supported by standard theory and checked for the present use.
- **Verified:** independently derived or tested in this project.
- **Provisionally accepted:** adopted from a source pending audit.
- **Unverified:** not yet checked.
- **Rejected:** shown false or unsuitable.
