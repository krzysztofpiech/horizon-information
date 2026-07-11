# Research Roadmap

## Stage 0 — Validate the question

**Intuition:** before computing anything, determine whether the proposed extension is genuinely new and physically meaningful.

Outputs:
- research question;
- terminology and assumptions registers;
- concise internal-review memorandum;
- novelty-search protocol.

Decision gate: proceed only if reviewers confirm a real open problem.

## Stage 1 — Audit the source paper

**Intuition:** separate general physics from consequences of a particular choice of modes, coordinates and detector.

Tasks:
- map definitions and equations;
- verify normalization and conventions;
- identify assumptions imported without proof;
- classify every key equation as verified, reproduced, accepted provisionally or unresolved.

## Stage 2 — Independent replication

**Intuition:** reproducing a plot with supplied code is not enough; the mechanism must be reconstructed independently.

Tasks:
- implement wave packets and Bogoliubov overlaps;
- reproduce covariance matrices, fidelity and error bounds;
- test numerical cutoffs and limiting cases;
- document deviations from the paper.

## Stage 3 — Robustness analysis

**Intuition:** establish whether the effect is generic or dependent on fine tuning.

Tasks:
- vary packet profiles, bandwidth, central frequency, acceleration and squeezing;
- test asymmetry and detector imperfections;
- map the stable parameter region.

## Stage 4 — Exact discrimination

**Intuition:** fidelity gives bounds, whereas the scientific question concerns the best achievable decision error.

Tasks:
- construct controlled Fock-space truncations;
- estimate trace distance and Helstrom error;
- bound truncation errors;
- compare Gaussian, homodyne and unrestricted measurements.

## Stage 5 — Detector optimization

**Intuition:** the source detector proves possibility, not optimality. The task resembles designing a matched filter in quantum noise.

Tasks:
- formulate a constrained variational problem;
- optimize detector mode, phase and spectral profile;
- compare mathematical and physically realizable optima;
- determine energy and bandwidth costs.

## Stage 6 — Local physical detector

**Intuition:** a global mode observable may not correspond to what a finite laboratory can measure.

Tasks:
- introduce a finite-time local detector model;
- optimize trajectory, switching and energy gap;
- test whether the signal remains operationally accessible;
- seek either a positive detectability result or a no-go bound.

## Stage 7 — Dynamic collapse

**Intuition:** a pre-existing stationary horizon is not the same as a horizon formed by collapse.

Tasks:
- propagate states through a moving-mirror or collapsing-shell model;
- quantify packet deformation and particle production;
- compare dynamic and stationary predictions.

## Stage 8 — Information capacity

**Intuition:** detecting one correlation does not imply recovery of a large message.

Tasks:
- calculate accessible information and Holevo bounds;
- investigate classical and quantum capacities;
- determine scaling with energy, horizon parameters and black-hole entropy.

## Stage 9 — Relation to the information paradox

**Intuition:** only at this stage may the project ask whether the mechanism is relevant to unitarity rather than merely to localization.

Tests:
- Page-curve compatibility;
- monogamy of entanglement;
- no-cloning;
- causal consistency;
- ability to encode and recover arbitrary states;
- scaling sufficient to account for black-hole entropy.

## Publication discipline

No stage is automatically a paper. A manuscript requires a distinct research question, a validated new result, complete reproducibility and internal review. Related minor results should remain in one paper rather than be fragmented.
