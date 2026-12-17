# Intuition before formalism

Every major project document should begin with a nontechnical explanation of the physical question before introducing equations.

The intuition is not a substitute for proof. Its role is to:

1. identify what is physically being compared;
2. reveal hidden assumptions;
3. distinguish correlation from transmission;
4. make the mathematical objective interpretable;
5. provide a check against technically correct but physically meaningless calculations.

## Working analogy — two radio sources and a weak leak

Imagine two radio sources:

- source A is almost entirely hidden behind a barrier;
- source B remains fully accessible outside the barrier.

In one preparation, A and B are synchronized in a special way. In another preparation, each source separately has the same observable statistics, but the synchronization is absent.

The signal associated with A is not perfectly confined behind the barrier: a very weak exterior tail remains. A receiver that listens only to B cannot distinguish the preparations. A receiver that combines the strong exterior B component with the weak A tail may detect the difference in their correlations.

The source paper constructs one such receiver. The present project asks:

- how should the receiver weight the two components;
- how should its frequency response be shaped in the presence of Unruh noise;
- what is the true minimum decision error;
- how much of the ideal performance survives for a finite local detector?

The analogy must not be extended too far. Nothing is sent outward from behind the horizon. The exterior trace is part of the initially prepared field configuration.

## Standard explanatory structure

Each stage report should use the following order:

1. **Intuition / thought experiment**
2. **Precise scientific question**
3. **Formal definitions**
4. **Derivation or computation**
5. **Physical interpretation**
6. **Failure modes and counterexamples**
7. **What the result does not show**

## Mandatory clarity checks

Before accepting a result, answer in ordinary language:

- What would an observer actually do?
- What resource is being assumed?
- Is the result about a global mathematical mode or a local detector?
- Is information being detected, inferred, transmitted or recovered?
- Which part of the conclusion depends on the horizon?
- What would make the effect disappear?
