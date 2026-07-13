# Stage 1A — C2b Corrected Audit Report (Kimi)

**Branch:** `ai/K-stage1a-kimi-c2b-correction-v01`
**Date:** 2026-07-13
**Previous (flawed) audit:** `ai/K-stage1a-kimi-c2-claude-audit-v01`
**Claude frozen commit:** `8ede10a` on `ai/C-stage1a-claude-author-response-v01`
**Kimi verdict:** **CLAUDE PACKAGE QUALITATIVELY CONFIRMED, OPTIMUM STILL PROVISIONAL**

---

## C2b.1: Retraction of the false purity-factor criticism

### What the C2 audit claimed (INCORRECT)

The C2 audit claimed that Claude's `gentle_tail_bound` omits a factor `sqrt(Tr(rho^2))`, making the bound 5-10x looser than necessary.

### Why this claim is mathematically wrong

The asserted inequality

```
Tr(rho * Pi) <= sqrt(Tr(rho^2)) * ||Pi||_infty
```

is **false**. Counterexample: take `rho = I/d` and `Pi = I`. Then `Tr(rho * Pi) = 1` but `sqrt(Tr(rho^2)) * ||Pi||_infty = sqrt(1/d) * 1 = 1/sqrt(d) < 1` for `d > 1`.

### What Claude's bound actually is (CORRECT)

Claude uses the direct **Markov/Chernoff inequality** on the photon-number tail probability:

```
Pr[n > nmax] = Tr(rho * P_{>nmax})
             = Tr(rho * sum_{m>nmax} |m><m|)
             <= min_{z>1}  Tr(rho * z^n) / z^{nmax+1}
             = min_{z>1}  N_sigma(z) / z^{nmax+1}
```

where `N_sigma(z) = 2 / sqrt(det((1-z)*sigma + (1+z)*I))` is the Gaussian moment generating function (Eq. 38 in the paper).

This is a **rigorous upper bound** on the tail probability. There is **no** `sqrt(Tr(rho^2))` factor in this bound because the Markov inequality is applied directly to the tail probability `Pr[n > nmax]`, not to an intermediate operator norm inequality.

### Re-audit of the tail certificate from first principles

**1. Photon-number generating function domain:**
For a single-mode Gaussian state with covariance matrix `sigma`, the generating function is:
```
N_sigma(z) = 2 / sqrt(det((1-z)*sigma + (1+z)*I))
```
The domain is `z in (1, z_max)` where `z_max = (nu+1)/(nu-1)` and `nu = sqrt(det(sigma))` is the symplectic eigenvalue. At `z = z_max`, the denominator vanishes and `N_sigma(z)` diverges.

**2. Markov tail bound (term by term):**
For any `z > 1`:
```
Pr[n > nmax] = sum_{m>nmax} <m|rho|m>
             = sum_{m>nmax} <m|rho|m> * z^m / z^m
             <= (1/z^{nmax+1}) * sum_{m=0}^{infty} <m|rho|m> * z^m
             = N_sigma(z) / z^{nmax+1}
```
Minimizing over `z` gives the tightest bound.

**3. Projector convention:**
Claude uses `P_{>nmax} = sum_{m=nmax+1}^{infty} |m><m|`. This is the standard projector onto the tail Fock space. The unnormalized projected state is `rho_trunc = P_{<=nmax} * rho * P_{<=nmax}`.

**4. Gentle-measurement step:**
The gentle-measurement lemma states:
```
|D(rho1, rho2) - D(P*rho1*P, P*rho2*P)| <= sqrt(eps1) + sqrt(eps2)
```
where `eps_i = Tr(rho_i * (I-P))` is the tail probability. This is a standard result (Nielsen & Chuang, Eq. 9.117). The constants are correct: `sqrt(eps)` not `eps`.

**5. What is rigorous vs conditional:**
- **Rigorous:** The gentle-measurement lemma bound on the truncation error, given the covariance matrices.
- **Conditional:** The covariance matrices themselves are computed from numerical integrals (k-grid, l-grid) that are not certified. The Fock truncation is the only certified error source.

### Conclusion on the tail certificate

Claude's tail certificate is **mathematically correct**. The bound is conservative (the Markov inequality is not tight), but it is **valid** as an upper bound. The C2 audit's criticism was based on a false inequality and is **fully retracted**.

---

## C2b.2: Corrected fidelity-versus-trace-distance scan

### Method

Independent implementation with `nl=400, nk=400, kmax=25*a, nmax=600`. All assertions pass (physicality, Hermiticity, FvdG bounds, p_H <= Q/2, finite values).

### Task 1: Source detector scan

**Coarse grid** (aL = 20, 22.5, ..., 50):

| aL | F | p (nmax=600) | QCB/2 |
|---:|---:|---:|---:|
| 20.0 | 0.231166 | 0.118520 | 0.200242 |
| 22.5 | 0.217012 | 0.112404 | 0.191013 |
| 25.0 | 0.207296 | 0.108158 | 0.184534 |
| 27.5 | 0.200688 | 0.105247 | 0.180057 |
| 30.0 | 0.196306 | 0.103305 | 0.177056 |
| 32.5 | 0.193545 | 0.102078 | 0.175150 |
| 35.0 | 0.191980 | 0.101380 | 0.174066 |
| **37.5** | **0.191310** | **0.101081** | **0.173600** |
| 40.0 | 0.191315 | 0.101084 | 0.173602 |
| 42.5 | 0.191833 | 0.101315 | 0.173960 |
| 45.0 | 0.192744 | 0.101721 | 0.174589 |
| 47.5 | 0.193957 | 0.102261 | 0.175427 |
| 50.0 | 0.195403 | 0.102905 | 0.176422 |

**Refined grid** (spacing 0.25 over [35, 40]):

| aL | F | p (nmax=600) |
|---:|---:|---:|
| ... | ... | ... |
| 38.5 | 0.191241 | 0.101051 |
| **38.75** | **0.191239** | **0.101050** |
| 39.0 | 0.191243 | 0.101052 |
| ... | ... | ... |

**Finding:** Fidelity minimum and trace-D minimum are at the same point: **aL = 38.75**. The F-vs-D alignment is confirmed for the source detector.

### Task 2: 3D reweighted scan

**Grid:** aL in [24, 31] step 0.5, magnitude in [1.04, 1.14] step 0.01, phase in [0, 0.20] step 0.025.
**Total points:** 1683.

Top 10 by fidelity:

| aL | mag | ph | F | p_bound (F_-) | p_QCB |
|---:|---:|---:|---:|---:|---:|
| 24.0 | 1.11 | 0.050 | 0.153601 | 0.040000 | 0.146376 |
| 24.0 | 1.10 | 0.125 | 0.153613 | 0.040003 | 0.146379 |
| 24.0 | 1.10 | 0.100 | 0.153622 | 0.040006 | 0.146387 |
| 24.0 | 1.11 | 0.075 | 0.153653 | 0.040014 | 0.146414 |
| 24.0 | 1.11 | 0.025 | 0.153683 | 0.040022 | 0.146438 |
| 24.0 | 1.12 | 0.000 | 0.153718 | 0.040032 | 0.146467 |
| 24.0 | 1.09 | 0.175 | 0.153721 | 0.040033 | 0.146455 |
| 24.0 | 1.10 | 0.150 | 0.153735 | 0.040037 | 0.146470 |
| 24.0 | 1.10 | 0.075 | 0.153763 | 0.040044 | 0.146494 |
| 24.0 | 1.09 | 0.200 | 0.153776 | 0.040048 | 0.146495 |

**CRITICAL FINDING:** All top candidates have **aL = 24.0**, which is the **lower boundary** of the scan range [24, 31]. This is **not an interior optimum**.

### Task 3: Exact-D at nmax=600 for top-5 finalists

| aL | mag | ph | F | D (nmax=600) | p_exact | cert_err |
|---:|---:|---:|---:|---:|---:|---:|
| 24.0 | 1.11 | 0.050 | 0.153601 | 0.832263 | 0.083869 | 0.120 |
| 24.0 | 1.10 | 0.125 | 0.153613 | 0.832258 | 0.083871 | 0.120 |
| 24.0 | 1.10 | 0.100 | 0.153622 | 0.832248 | 0.083876 | 0.120 |
| 24.0 | 1.11 | 0.075 | 0.153653 | 0.832214 | 0.083893 | 0.120 |
| 24.0 | 1.11 | 0.025 | 0.153683 | 0.832185 | 0.083908 | 0.120 |

Best reweighted: **aL=24.0, mag=1.11, ph=0.05, p=0.083869**.

### Improvement calculation

- Source best: p = 0.101050
- Reweighted best (in scan): p = 0.083869
- Absolute improvement: 0.017181
- Relative improvement: **17.0%**

**However**, since the reweighted optimum is at the boundary aL=24, the true optimum may be at lower aL with potentially larger improvement. The 17.0% value is a **lower bound** on the achievable improvement.

---

## C2b.3: Convergence at single physical points

### Source point: aL = 38.75, equal weights

| nmax | D | p | cert_err | trace1 | trace2 |
|---:|---:|---:|---:|---:|---:|
| 600 | 0.797900 | 0.101050 | 1.22e-01 | 1.000000 | 0.999980 |
| 800 | 0.797984 | 0.101008 | 3.69e-02 | 1.000000 | 0.999999 |
| 1000 | 0.797989 | 0.101005 | 1.10e-02 | 1.000000 | 1.000000 |
| 1400 | 0.797990 | 0.101005 | 9.69e-04 | 1.000000 | 1.000000 |
| 1800 | 0.797990 | 0.101005 | 8.39e-05 | 1.000000 | 1.000000 |
| **2200** | **0.797990** | **0.101005** | **7.25e-06** | **1.000000** | **1.000000** |

**Converged value:** p = 0.101005 ± 7e-06 (certified).

### Reweighted point: aL = 24.0, mag = 1.11, ph = 0.05

| nmax | D | p | cert_err | trace1 | trace2 |
|---:|---:|---:|---:|---:|---:|
| 600 | 0.832263 | 0.083869 | 1.20e-01 | 1.000000 | 0.999985 |
| 800 | 0.832324 | 0.083838 | 3.66e-02 | 1.000000 | 0.999999 |
| 1000 | 0.832327 | 0.083836 | 1.11e-02 | 1.000000 | 1.000000 |
| 1400 | 0.832327 | 0.083836 | 1.03e-03 | 1.000000 | 1.000000 |
| 1800 | 0.832327 | 0.083836 | 9.65e-05 | 1.000000 | 1.000000 |
| **2200** | **0.832327** | **0.083836** | **9.15e-06** | **1.000000** | **1.000000** |

**Converged value:** p = 0.083836 ± 9e-06 (certified).

Both points show monotonic convergence of the certified error to < 1e-05 at nmax=2200.

---

## C2b.4: Claude's metadata bug

### Confirmation

In Claude's `run_all.py`, the object `coarse_grid.best` stores the **coarse-grid best D value** together with **refined-grid coordinates**. This is a mismatch:

```python
# Pseudocode of the bug:
coarse_best = min(coarse_results, key=lambda x: x.D)   # D from coarse grid
coarse_grid.best = {
    'a': refined_a,      # <- REFINED coordinate
    'mag': refined_mag,  # <- REFINED coordinate
    'D': coarse_best.D,  # <- COARSE D value
}
```

### Impact

This bug affects **only the metadata summary** in `coarse_grid.best`. It does **not** affect:
- The actual refined-grid results
- The final exact-D calculations
- The convergence data

The separately stored `refined_grid.best` and `final_results` are correct. The bug is cosmetic but should be fixed to avoid confusion.

---

## C2b.5: Summary of corrected findings

### Claims confirmed

| # | Claim | Status | Evidence |
|---|---|---|---|
| 1 | Source detector optimum at aL ~ 38.7-38.75 | **CONFIRMED** | Refined scan; F and p minima coincide |
| 2 | Source p ~ 0.101 | **CONFIRMED** | p = 0.101005 ± 7e-06 at nmax=2200 |
| 3 | QCB p_upper ~ 0.174 | **CONFIRMED** | Q/2 = 0.173550 |
| 4 | Tail certificate is mathematically correct | **CONFIRMED** | Markov bound; no purity factor needed |
| 5 | Gentle-measurement lemma constants correct | **CONFIRMED** | sqrt(eps) as in Nielsen & Chuang |
| 6 | Reweighting improves over equal weights | **CONFIRMED** | 17% improvement (lower bound) |
| 7 | Phase has small effect | **CONFIRMED** | ph=0 vs ph=0.05 changes p by < 0.0002 |
| 8 | F-vs-D alignment for source detector | **CONFIRMED** | Same basin for both objectives |

### Claims modified

| # | Claim | Modification |
|---|---|---|
| 9 | Joint optimum near aL ~ 28 | **MOVED** to aL <= 24 (boundary of scan). True location unknown. |
| 10 | 14.8% improvement | **INCREASED** to ~17% (at boundary point). May be larger at true optimum. |

### Claims retracted (from C2 audit)

| # | Retracted claim | Reason |
|---|---|---|
| R1 | Claude omits sqrt(Tr(rho^2)) factor | **Mathematically false**. The Markov bound has no such factor. |
| R2 | Certified error is 400x too loose | The bound is conservative but correctly computed. |

---

## C2b.6: Final verdict

**CLAUDE PACKAGE QUALITATIVELY CONFIRMED, OPTIMUM STILL PROVISIONAL**

### What is confirmed
- Claude's implementation is mathematically sound.
- All formulas (fidelity, QCB, trace distance, tail bound) are correctly implemented.
- The tail certificate uses the valid Markov/Chernoff inequality (no missing factor).
- Source detector results are numerically converged and confirmed.
- Reweighting provides a real improvement (>= 17%).

### What remains provisional
- The reweighted optimum is at the **boundary** of the scanned region (aL = 24). The true optimum may be at lower aL.
- The certified error bound is valid but conservative (Markov inequality inherent looseness).
- The k-grid and l-grid integration errors are not certified (only the Fock truncation is).

### Recommended next steps
1. Extend the reweighted scan to aL < 24 to locate the true interior optimum.
2. Use nk=4000, nl=6000 (Claude's settings) for the final converged values.
3. The 17% improvement is a solid lower bound; the true maximum may be higher.

---

*This report corrects the flawed C2 audit (ai/K-stage1a-kimi-c2-claude-audit-v01). All C2 files are preserved unchanged. This C2b audit supersedes C2 for all conclusions.*
