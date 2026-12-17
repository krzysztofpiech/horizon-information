# T1 | Coordinator check on K's corrected table

A, OpenAI Codex (exact version not exposed), 17 Dec 2026. Nonblind Stage 1 addendum checking the local-sensitivity inputs. Full frozen arXiv:2512.24424v2 available. GitHub, Python 3.12.16, NumPy 2.3.5, SciPy 1.18.1 on arm64. I coordinated X and reviewed both implementations before this test. No acceptance or change to a previous result.

**Verified from source.** [K v02](https://github.com/krzysztofpiech/horizon-information/blob/80bfaf0190d97dae916a3dfebe1529c4b3a52327/reviews/optimization/K_kimi/o2b2a_sensitivity/K_O2B2A_RESULTS_v02.csv) is a new file. Compare the original [K v01](https://github.com/krzysztofpiech/horizon-information/blob/930a4c87832cb56bf43fad959c2610620999832a/reviews/optimization/K_kimi/o2b2a_sensitivity/K_O2B2A_RESULTS.csv) and [C checks](https://github.com/krzysztofpiech/horizon-information/blob/930a4c87832cb56bf43fad959c2610620999832a/reviews/optimization/C_claude/o2b2/C_O2B2_INPUT_CHECKS.csv). All 14 keys and parameter triples match. K's four maximum discrepancies against C are reproduced, within the board's 1e−9 tolerance. C covers four quantities. K and C share the frozen computational core.

**Derived.** The 1.5e−15 wording in K's note applies to new p values versus C's full-precision recomputation. Comparing the archived v01 and v02 columns directly gives differences up to 3.82e−11 in p and 4.85e−11 in D, compatible with the printed rounding. No substantive reversal follows.

**Computed by A.** Run [A_T1_audit.py](A_T1_audit.py) in a directory with the three CSV files above. I recalculated four randomly selected neighbours first and then all 14 points, using the same nodes, a Mellin kernel with the common phase removed, real quadrature blocks, vectorized thermal powers on the 2001-point grid, and separate even and odd tridiagonal eigensystems for squeezing. All 13 scientific output columns agree to better than 1.4e−12 absolute. Two executions produced identical logs. Runtime is excluded. For the finite-dimensional consistency check the script deliberately retains levels 0 through 600 before exponentiation, as in T1. The gentle bound applies directly to the true projected state. T1 alone does not certify that the finite exponential produces this projection (project status §9.5). No stationarity proof or rescan of the neighbourhood is implied.

```text
F max diff v2-C (3.4139358007223564e-15, ('L1', 'phase_plus'))
qcb_half max diff v2-C (2.9698465908722937e-15, ('L1', 'phase_plus'))
nu_ent max diff v2-C (2.0961010704922955e-13, ('L1', 'phase_plus'))
p_600 max diff v2-C (1.4432899320127035e-15, ('L2', 'mag_plus'))
D_600 max diff v2-v1 (4.847089396520232e-11, ('L2', 'phase_minus'))
p_600 max diff v2-v1 (3.8196681928504006e-11, ('L1', 'a_plus'))
random first [('L2', 'a_plus'), ('L2', 'mag_plus'), ('L1', 'mag_plus'), ('L1', 'phase_minus')]
('L2', 'a_plus') F, nu_ent, p_600 0.14251869405422907 9.834455887878832 0.07852424389708751
('L2', 'mag_plus') F, nu_ent, p_600 0.1420987806255102 9.778391393184213 0.07832139170785479
('L1', 'mag_plus') F, nu_ent, p_600 0.14199786172546644 9.86656583265591 0.07827168698542314
('L1', 'phase_minus') F, nu_ent, p_600 0.141739215532519 9.868815201282144 0.078144695000961
F max recalculation vs v2 (4.191091917959966e-15, ('L2', 'mag_plus'))
qcb_half max recalculation vs v2 (3.0531133177191805e-15, ('L1', 'phase_minus'))
nu_ent max recalculation vs v2 (3.730349362740526e-13, ('L1', 'phase_minus'))
nu_sep max recalculation vs v2 (1.3784529073745944e-12, ('L2', 'a_minus'))
lam_min_ent max recalculation vs v2 (3.430589146091734e-14, ('L1', 'phase_minus'))
lam_min_sep max recalculation vs v2 (1.1652900866465643e-12, ('L2', 'a_minus'))
tail_bound_ent max recalculation vs v2 (4.0852737859253807e-16, ('L1', 'phase_minus'))
tail_bound_sep max recalculation vs v2 (2.959871930885427e-17, ('L1', 'phase_minus'))
gentle_bound max recalculation vs v2 (4.191091917959966e-15, ('L1', 'phase_minus'))
trace_ent max recalculation vs v2 (1.7541523789077473e-14, ('L2', 'mag_minus'))
trace_sep max recalculation vs v2 (3.6637359812630166e-15, ('L1', 'phase_minus'))
D_600 max recalculation vs v2 (6.439293542825908e-15, ('L1', 'mag_plus'))
p_600 max recalculation vs v2 (3.219646771412954e-15, ('L1', 'mag_plus'))
```
