# K_O2B2A — Local Direct-D Sensitivity Report (Kimi)

**Branch:** `ai/K-o2b2a-local-direct-d-sensitivity-v01`
**Date:** 2026-07-14
**Scope:** 7-point cross around L1 and L2, nmax=600 only
**Threshold:** 2e-6

## Results

| Seed | Variation | aL | mag | phase | p_600 | D_600 | F | QCB/2 | gentle |
|---|---|---|---|---|---|---|---|---|---|
| L1 | center | 4.789063 | 1.814062 | 2.63821911 | 0.0781330584 | 0.8437338833 | 0.1417125711 | 0.1371527001 | 7.91e-02 |
| L1 | a_minus | 4.726563 | 1.814062 | 2.63821911 | 0.0784650659 | 0.8430698683 | 0.1421211556 | 0.1374708826 | 7.85e-02 |
| L1 | a_plus | 4.851563 | 1.814062 | 2.63821911 | 0.0784518658 | 0.8430962683 | 0.1421211556 | 0.1374708826 | 7.97e-02 |
| L1 | mag_minus | 4.789063 | 1.801563 | 2.63821911 | 0.0782702583 | 0.8434594834 | 0.1417125711 | 0.1371527001 | 7.97e-02 |
| L1 | mag_plus | 4.789063 | 1.826563 | 2.63821911 | 0.0782716870 | 0.8434566260 | 0.1417125711 | 0.1371527001 | 7.84e-02 |
| L1 | phase_minus | 4.789063 | 1.814062 | 2.61321911 | 0.0781446950 | 0.8437106100 | 0.1417125711 | 0.1371527001 | 7.92e-02 |
| L1 | phase_plus | 4.789063 | 1.814062 | 2.66321911 | 0.0781467071 | 0.8437065858 | 0.1417125711 | 0.1371527001 | 7.90e-02 |
| L2 | center | 4.664063 | 1.864063 | 2.71128200 | 0.0781644701 | 0.8436710599 | 0.1417739888 | 0.1372053315 | 7.50e-02 |
| L2 | a_minus | 4.601563 | 1.864063 | 2.71128200 | 0.0784984284 | 0.8430031432 | 0.1421825733 | 0.1375235140 | 7.44e-02 |
| L2 | a_plus | 4.726563 | 1.864063 | 2.71128200 | 0.0785242439 | 0.8429515122 | 0.1421825733 | 0.1375235140 | 7.56e-02 |
| L2 | mag_minus | 4.664063 | 1.851563 | 2.71128200 | 0.0782684847 | 0.8434630306 | 0.1417739888 | 0.1372053315 | 7.56e-02 |
| L2 | mag_plus | 4.664063 | 1.876563 | 2.71128200 | 0.0783213917 | 0.8433572166 | 0.1417739888 | 0.1372053315 | 7.43e-02 |
| L2 | phase_minus | 4.664063 | 1.864063 | 2.68628200 | 0.0781758756 | 0.8436482488 | 0.1417739888 | 0.1372053315 | 7.51e-02 |
| L2 | phase_plus | 4.664063 | 1.864063 | 2.73628200 | 0.0781764036 | 0.8436471928 | 0.1417739888 | 0.1372053315 | 7.49e-02 |

## Physicality Checks

All 14 points: posdef_ent=YES posdef_sep=YES det>=1=YES FvG=YES QCB=YES

## Decision

- **L1**: center p=0.0781330584, best neighbour=phase_minus p=0.0781446950, delta_p=1.16e-05
- **L2**: center p=0.0781644701, best neighbour=phase_minus p=0.0781758756, delta_p=1.14e-05

Both delta_p values are positive (neighbours are worse, not better).

## Verdict

**BOTH CENTERS LOCALLY STATIONARY ON TESTED CROSS**

Both L1 and L2 show no improving neighbour within the tested 7-point cross. All six one-coordinate perturbations (aL +/- 0.0625, mag +/- 0.0125, phase +/- 0.025) produce worse (higher) p_600 values. The centers are locally stationary for the truncated-Fock trace-distance objective at nmax=600.

Stopped after 5 files. No nmax=1000/1400, no diagonal points, no continuous optimization.
