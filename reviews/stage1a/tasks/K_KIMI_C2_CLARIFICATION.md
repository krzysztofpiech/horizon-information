# Kimi C2 clarification — fair comparison of fidelity and trace-distance optima

In addition to the main C2 task, audit Claude's statement that fidelity as a proxy mislocates the operating point by approximately `Delta aL ≈ 10`.

A valid comparison must optimize both objectives over the **same parameter domain and detector family**.

Distinguish at least:

1. source detector, equal weights:
   - acceleration minimizing fidelity;
   - acceleration minimizing direct Helstrom error;
2. full tested two-sector family `(aL, magnitude, phase)`:
   - point minimizing fidelity over the family;
   - point minimizing direct Helstrom error over the same family.

Do not infer proxy failure merely by comparing the source-detector fidelity minimum near `aL≈38.7` with the jointly optimized trace-distance point near `aL≈28.2`, because detector weights and phase also change.

Report the objective and parameter domain behind each quoted optimum. State whether the `Delta aL≈10` claim survives the like-for-like comparison.

Also decompose the improvement at Claude's candidate into:

- acceleration change only;
- magnitude reweighting only;
- phase change only;
- combined change.

This is necessary to determine whether the small nonzero phase `0.065` is physically/numerically resolved or merely incidental.
