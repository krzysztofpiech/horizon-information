# C2 Audit Notes — Kimi

## Omission found in Claude's gentle_tail_bound

Claude's implementation computes:
```python
eps = min_z N_sigma(z) / z^(n_max+1)
```

But the gentle-measurement lemma requires:
```
Tr(rho * P_{>n}) <= sqrt(Tr(rho^2)) * min_z N_sigma(z) / z^(n+1)
```

For a zero-mean Gaussian state, Tr(rho^2) = 1/sqrt(det(2*sigma)) = 1/(2*nu).
So sqrt(Tr(rho^2)) = 1/sqrt(2*nu) ≈ 0.177 for nu≈16.

**Claude omits this factor.** His reported epsilon is ~5-10x larger than the tight bound.

**Impact:** Conservative. The certified error interval is wider than necessary but still valid. The true truncation error is much smaller than the bound suggests.

## Why the geometric grid works

The Bogoliubov kernel wIkUl[k,l,a] has two critical features:
1. **Gaussian envelope** in l: peaks near l=N=6, decays as exp(-(l-N)^2/4)
2. **Power-law oscillation** in k: (l/a)^{ik/a} oscillates rapidly at large k

The geometric grid concentrates points at low k where the oscillations are slow and the Unruh weight sinh^2(r_k) is largest. At high k, the spacing grows, matching the decreasing importance of the tail.

Comparison:
- Uniform nk=4000: spacing = (60*34.375-0.5)/4000 ≈ 0.5 per point
- Geometric nk=4000: spacing grows from ~0.002 to ~2.0
- Logarithmic nk=8000: similar concentration but more points overall

## nk convergence with geometric grid

| nk | F at a=38.7 | Change |
|---:|---:|---:|
| 500 (Kimi) | 0.191239 | — |
| 4000 (Claude) | 0.191240 | +1e-6 |

The geometric grid achieves convergence at much lower nk than the uniform grid.

## nmax convergence

| nmax | D | p | trace deficit |
|---:|---:|---:|---:|
| 600 | 0.79790 | 0.10105 | 7.4e-03 |
| 1400 | 0.79706 | 0.10147 | 9.7e-12 |
| 2200 (Claude) | 0.79798 | 0.10101 | ~4e-06 |

The convergence is non-monotonic due to the rotation phase in the Fock construction.

## Recommendation

For Stage 2 certified replication:
1. Use geometric k-grid with nk=4000 and kmax=25*a
2. Use nmax=2200 for certified trace distance
3. Include the Tr(rho^2) prefactor in the gentle tail bound for tighter certificates
4. Report both certified and convergence-estimated errors
