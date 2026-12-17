"""Task C_O1 — broad covariance-level screening of the two-sector detector
family below/around the Stage 1A candidates (aL in [4, 30]).

SCOPE (binding, per reviews/optimization/tasks/C_O1_BROAD_SCREENING.md):
covariance-level objectives only (fidelity for the full grid, corrected
Gaussian QCB for finalists). NO Fock-space trace-distance evaluations are
performed and no optimum is claimed; outputs are candidate basins for the
project lead to select O2 finalists from.

Physics functions are copied verbatim (with the geometric k-grid) from the
accepted Stage 1A corrected package
`reviews/stage1a/C_claude/code/core.py` (branch
ai/C-stage1a-claude-author-response-v01, Stage 1A decision: PASS WITH
CORRECTIONS); copying rather than importing keeps this script self-contained
and leaves the frozen package untouched.

Outputs (all in this directory):
  C_O1_ALL_RESULTS.csv  - every covariance-level evaluation (kind-tagged)
  C_O1_FINALISTS.csv    - top-20 distinct refined basins + checkpoints
  (row counts are printed and must match the report)

Deterministic; no stochastic components. Run:  python3 C_O1_SCREEN.py
"""

import csv
import json
import time
from pathlib import Path

import numpy as np
from scipy.special import loggamma

HERE = Path(__file__).resolve().parent
P = json.loads((HERE / "C_O1_PARAMS.json").read_text())

NPAR = P["model"]["N"]
LAM = P["model"]["Lambda"]
S_SQ = P["model"]["s"]


# ---------------- physics (Stage 1A corrected pipeline, verbatim) ----------
def g_packet(l, x0, sign):
    al = np.abs(l)
    amp = (NPAR + al) / (2.0 * np.sqrt(al * NPAR * np.sqrt(2.0 * np.pi)))
    return amp * np.exp(-((l - sign * NPAR) ** 2) / 4.0) * np.exp(-1j * l * x0)


def w_u(k, l, a):
    K = (k / a)[:, None]
    logl = np.log(np.asarray(l, dtype=complex) / a)[None, :]
    expo = np.pi * K / 2.0 + 1j * K * logl + loggamma(1.0 - 1j * K)
    sgn = (np.sign(k)[:, None] + np.sign(l)[None, :])
    return (1j / (4.0 * np.pi)) * sgn * np.exp(expo) \
        / np.sqrt(np.abs(k)[:, None] * np.abs(l)[None, :])


def sector_integrals(a, nl, nk, kmax_fac, lspan, k_chunk=400):
    lmax = NPAR + lspan * np.sqrt(2.0)
    l = np.linspace(LAM, lmax, nl)
    kmax = kmax_fac * max(a, 1.0)
    k = np.geomspace(LAM, kmax, nk)

    gB = g_packet(l, 1.0 / a, +1)
    gA = g_packet(-l, -1.0 / a, -1)
    NB = 1.0 / np.sqrt(np.trapezoid(np.abs(gB) ** 2, l))
    NA = 1.0 / np.sqrt(np.trapezoid(np.abs(gA) ** 2, l))

    exf = np.exp(-np.pi * np.abs(k) / a)
    A_k = np.empty(nk, dtype=complex); As_k = np.empty(nk, dtype=complex)
    B_k = np.empty(nk, dtype=complex); Bs_k = np.empty(nk, dtype=complex)
    for i0 in range(0, nk, k_chunk):
        sl = slice(i0, min(i0 + k_chunk, nk))
        WU_R = w_u(k[sl], l, a)
        WU_L = w_u(-k[sl], -l, a)
        A_k[sl] = NB * np.trapezoid(gB[None, :] * WU_R, l, axis=1)
        As_k[sl] = NB * np.trapezoid(np.conj(gB)[None, :] * WU_R, l, axis=1) * exf[sl]
        B_k[sl] = NA * np.trapezoid(gA[None, :] * WU_L, l, axis=1)
        Bs_k[sl] = NA * np.trapezoid(np.conj(gA)[None, :] * WU_L, l, axis=1) * exf[sl]

    sh2 = 1.0 / np.expm1(np.minimum(2.0 * np.pi * np.abs(k) / a, 700.0))
    return dict(
        I_B=np.trapezoid(np.abs(A_k) ** 2, k),
        J_B=np.trapezoid(np.conj(A_k) * As_k, k),
        U_B=np.trapezoid(sh2 * np.abs(A_k) ** 2, k),
        I_A=np.trapezoid(np.abs(B_k) ** 2, k),
        J_A=np.trapezoid(np.conj(B_k) * Bs_k, k),
        U_A=np.trapezoid(sh2 * np.abs(B_k) ** 2, k),
    )


def overlaps(S, cA):
    norm2 = np.abs(cA) ** 2 * S["I_A"] + S["I_B"]
    n = np.sqrt(norm2)
    return (np.conj(cA) * S["I_A"] / n, np.conj(cA) * S["J_A"] / n,
            S["I_B"] / n, S["J_B"] / n,
            (np.abs(cA) ** 2 * S["U_A"] + S["U_B"]) / norm2)


def covariance_pair(al, alp, be, bep, nU, s):
    base = (1.0 + 2.0 * nU) * np.eye(2)
    loc11 = np.abs(be + np.conj(bep)) ** 2 + np.abs(al + np.conj(alp)) ** 2
    loc22 = np.abs(be - np.conj(bep)) ** 2 + np.abs(al - np.conj(alp)) ** 2
    loc12 = 2.0 * np.imag(be * bep + al * alp)
    loc = np.array([[loc11, loc12], [loc12, loc22]])
    x11 = -np.real((be + np.conj(bep)) * (al + np.conj(alp)))
    x22 = np.real((be - np.conj(bep)) * (al - np.conj(alp)))
    x12 = -np.imag(be * al + bep * alp)
    cross = np.array([[x11, x12], [x12, x22]])
    sig = base + 2.0 * np.sinh(s) ** 2 * loc + 2.0 * np.sinh(2.0 * s) * cross
    sig_s = base + 2.0 * np.sinh(s) ** 2 * loc
    return sig, sig_s


def fidelity(sig, sig_s):
    Delta = np.linalg.det(sig + sig_s)
    delta = (np.linalg.det(sig) - 1.0) * (np.linalg.det(sig_s) - 1.0)
    return 2.0 / (np.sqrt(Delta + delta) - np.sqrt(delta))


def _Gs(nu, t):
    return 2.0 ** t / ((nu + 1.0) ** t - (nu - 1.0) ** t)


def _Lams(nu, t):
    return ((nu + 1.0) ** t + (nu - 1.0) ** t) / ((nu + 1.0) ** t - (nu - 1.0) ** t)


def qcb(sig1, sig2, ngrid=801):
    """Gaussian quantum Chernoff quantity Q = min_t Tr[rho1^t rho2^{1-t}]
    (benchmark-validated against the analytic thermal case in Stage 1A;
    normalization as corrected in Kimi G1d)."""
    out = []
    for sig, name in ((sig1, 1), (sig2, 2)):
        nu = np.sqrt(np.linalg.det(sig))
        ev, V = np.linalg.eigh(sig / nu)
        if np.linalg.det(V) < 0:
            V[:, 0] = -V[:, 0]
        out.append((nu, ev, V))
    (nu1, ev1, V1), (nu2, ev2, V2) = out
    ts = np.linspace(1e-4, 1.0 - 1e-4, ngrid)
    best = np.inf
    for t in ts:
        Vt1 = V1 @ np.diag(_Lams(nu1, t) * ev1) @ V1.T
        Vt2 = V2 @ np.diag(_Lams(nu2, 1.0 - t) * ev2) @ V2.T
        q = 2.0 * _Gs(nu1, t) * _Gs(nu2, 1.0 - t) / np.sqrt(np.linalg.det(Vt1 + Vt2))
        best = min(best, q)
    return best


# ---------------------------- screening machinery --------------------------
QS = P["quadrature_screen"]
QP = P["quadrature_production"]
_cache = {}


def sectors(a, quad="screen"):
    q = QS if quad == "screen" else QP
    key = (round(a, 6), quad)
    if key not in _cache:
        _cache[key] = sector_integrals(a, q["nl"], q["nk"], q["kmax_fac"], q["lspan"])
    return _cache[key]


def evaluate(a, mag, phase, quad="screen"):
    o = overlaps(sectors(a, quad), mag * np.exp(1j * phase))
    sig, sig_s = covariance_pair(*o, S_SQ)
    F = float(fidelity(sig, sig_s))
    nu_e = float(np.sqrt(np.linalg.det(sig)))
    nu_s = float(np.sqrt(np.linalg.det(sig_s)))
    return F, nu_e, nu_s, (sig, sig_s)


ROWS = []


def record(kind, a, mag, phase, F, nu_e, nu_s, quad, Q=None):
    p_lo = 0.5 * (1.0 - np.sqrt(1.0 - F))
    p_hi = 0.5 * np.sqrt(F)
    ROWS.append(dict(kind=kind, aL=round(a, 6), mag=round(mag, 6),
                     phase=round(phase, 8), F=F, p_lo=p_lo, p_hi=p_hi,
                     nu_ent=nu_e, nu_sep=nu_s, quad=quad,
                     qcb_half=(Q / 2 if Q is not None else "")))


def main():
    t0 = time.time()
    g = P["grid"]
    aLs = np.round(np.arange(g["aL"]["lo"], g["aL"]["hi"] + 1e-9, g["aL"]["step"]), 6)
    mags = np.round(np.arange(g["mag"]["lo"], g["mag"]["hi"] + 1e-9, g["mag"]["step"]), 6)
    phs = np.round(np.linspace(0.0, np.pi, g["phase"]["n"]), 8)

    # ---- 1. full coarse grid, fidelity objective
    print(f"coarse grid: {len(aLs)} x {len(mags)} x {len(phs)} = "
          f"{len(aLs)*len(mags)*len(phs)}")
    Fgrid = np.empty((len(aLs), len(mags), len(phs)))
    for i, a in enumerate(aLs):
        S = sectors(a)
        for j, m in enumerate(mags):
            for kk, ph in enumerate(phs):
                F, nu_e, nu_s, _ = evaluate(a, m, ph)
                Fgrid[i, j, kk] = F
                record("coarse", a, m, ph, F, nu_e, nu_s, "screen")
        print(f"  aL={a}: minF={Fgrid[i].min():.6f}")

    # ---- 2. local minima of F on the lattice (26-neighbourhood)
    minima = []
    for i in range(len(aLs)):
        for j in range(len(mags)):
            for kk in range(len(phs)):
                v = Fgrid[i, j, kk]
                nb = Fgrid[max(i-1, 0):i+2, max(j-1, 0):j+2, max(kk-1, 0):kk+2]
                if v <= nb.min() + 1e-15:
                    minima.append((v, aLs[i], mags[j], phs[kk],
                                   i in (0, len(aLs)-1), j in (0, len(mags)-1),
                                   kk in (0, len(phs)-1)))
    minima.sort()
    # dedupe near-duplicates (same basin)
    distinct = []
    for m in minima:
        dup = any(abs(m[1]-d[1]) <= 2.0 and abs(m[2]-d[2]) <= 0.1
                  and abs(m[3]-d[3]) <= 0.3 for d in distinct)
        if not dup:
            distinct.append(m)
    n_target = P["finalists"]["count"]
    # if fewer strict minima than needed, top up with best non-duplicate points
    if len(distinct) < n_target:
        flat = [(Fgrid[i, j, kk], aLs[i], mags[j], phs[kk],
                 i in (0, len(aLs)-1), j in (0, len(mags)-1), kk in (0, len(phs)-1))
                for i in range(len(aLs)) for j in range(len(mags))
                for kk in range(len(phs))]
        flat.sort()
        for m in flat:
            if len(distinct) >= n_target:
                break
            dup = any(abs(m[1]-d[1]) <= 2.0 and abs(m[2]-d[2]) <= 0.1
                      and abs(m[3]-d[3]) <= 0.3 for d in distinct)
            if not dup:
                distinct.append(m)
    basins = distinct[:n_target]
    print(f"lattice local minima: {len(minima)}; distinct basins kept: {len(basins)}")

    # ---- 3. covariance-level local refinement per basin (shrinking grid)
    finalists = []
    for bi, (Fb, a_b, m_b, p_b, eA, eM, eP) in enumerate(basins):
        steps = dict(a=g["aL"]["step"], m=g["mag"]["step"],
                     p=np.pi / (g["phase"]["n"] - 1))
        cur = (Fb, a_b, m_b, p_b)
        for rnd in range(P["refine"]["rounds"]):
            for k2 in steps:
                steps[k2] *= P["refine"]["shrink"]
            cand = []
            for da in (-steps["a"], 0, steps["a"]):
                for dm in (-steps["m"], 0, steps["m"]):
                    for dp in (-steps["p"], 0, steps["p"]):
                        a2 = min(max(cur[1] + da, g["aL"]["lo"]), g["aL"]["hi"])
                        m2 = min(max(cur[2] + dm, g["mag"]["lo"]), g["mag"]["hi"])
                        p2 = min(max(cur[3] + dp, 0.0), np.pi)
                        F, nu_e, nu_s, _ = evaluate(a2, m2, p2)
                        record("refine", a2, m2, p2, F, nu_e, nu_s, "screen")
                        cand.append((F, a2, m2, p2))
            cur = min(cand)
        F, nu_e, nu_s, (sig, sig_s) = evaluate(cur[1], cur[2], cur[3])
        Q = qcb(sig, sig_s)
        record("finalist", cur[1], cur[2], cur[3], F, nu_e, nu_s, "screen", Q)
        finalists.append(dict(
            basin=bi + 1, aL=cur[1], mag=cur[2], phase=cur[3], F_screen=F,
            qcb_half_screen=Q / 2,
            p_lo=0.5 * (1 - np.sqrt(1 - F)), p_hi=0.5 * np.sqrt(F),
            nu_ent=nu_e, nu_sep=nu_s,
            on_aL_boundary=(abs(cur[1] - g["aL"]["lo"]) < 1e-9
                            or abs(cur[1] - g["aL"]["hi"]) < 1e-9),
            on_mag_boundary=(abs(cur[2] - g["mag"]["lo"]) < 1e-9
                             or abs(cur[2] - g["mag"]["hi"]) < 1e-9),
            on_phase_boundary=(abs(cur[3]) < 1e-9 or abs(cur[3] - np.pi) < 1e-9),
            seed_aL=a_b, seed_mag=m_b, seed_phase=p_b, F_seed=Fb))
        print(f"basin {bi+1}: refined ({cur[1]:.3f}, {cur[2]:.4f}, {cur[3]:.4f}) "
              f"F={F:.6f} QCB/2={Q/2:.6f}")

    # ---- 4. checkpoints (both quadratures)
    for name, (a, m, ph) in P["checkpoints"].items():
        for quad in ("screen", "prod"):
            F, nu_e, nu_s, (sig, sig_s) = evaluate(a, m, ph, quad)
            Q = qcb(sig, sig_s)
            record(f"checkpoint_{name}", a, m, ph, F, nu_e, nu_s, quad, Q)
            print(f"checkpoint {name} [{quad}]: F={F:.8f} QCB/2={Q/2:.8f}")

    # ---- 5. screening-vs-production quadrature at source + top finalists
    nq = P["finalists"]["production_check_count"]
    for f in finalists[:nq]:
        F, nu_e, nu_s, (sig, sig_s) = evaluate(f["aL"], f["mag"], f["phase"], "prod")
        Q = qcb(sig, sig_s)
        record("finalist_prod", f["aL"], f["mag"], f["phase"], F, nu_e, nu_s,
               "prod", Q)
        f["F_prod"] = F
        f["qcb_half_prod"] = Q / 2
        f["dF_quad"] = F - f["F_screen"]

    # ---- 6. phase-zero comparison at every finalist basin
    for f in finalists:
        F0, nu_e, nu_s, (sig, sig_s) = evaluate(f["aL"], f["mag"], 0.0)
        Q0 = qcb(sig, sig_s)
        record("phase0", f["aL"], f["mag"], 0.0, F0, nu_e, nu_s, "screen", Q0)
        f["F_phase0"] = F0
        f["qcb_half_phase0"] = Q0 / 2

    # ---- 6b. mirror (negative-phase) scan of every finalist: phase
    #          reflection is NOT an exact symmetry, so the [0, pi] domain
    #          covers only half of the cA plane; quantify what the mirror
    #          half would give at the located basins
    for f in finalists:
        Fm, nu_e, nu_s, (sig, sig_s) = evaluate(f["aL"], f["mag"], -f["phase"])
        Qm = qcb(sig, sig_s)
        record("mirror_negphase", f["aL"], f["mag"], -f["phase"], Fm,
               nu_e, nu_s, "screen", Qm)
        f["F_mirror"] = Fm
        f["mirror_better"] = bool(Fm < f["F_screen"])

    # ---- 7. negative-phase symmetry diagnostic (justification of the
    #         phase in [0, pi] domain; reflection is NOT an exact symmetry
    #         because J_A, J_B are complex)
    for a in P["neg_phase_diag"]["aL"]:
        for m in P["neg_phase_diag"]["mag"]:
            for ph in np.linspace(np.pi / 24, np.pi, 24):
                F_m, nu_e, nu_s, _ = evaluate(a, m, -ph)
                record("diag_negphase", a, m, -ph, F_m, nu_e, nu_s, "screen")

    # ---- 8. 1D profiles through the leading basins
    for f in finalists[:P["profiles"]["n_basins"]]:
        for da in np.arange(-3.0, 3.0 + 1e-9, 0.5):
            a2 = min(max(f["aL"] + da, g["aL"]["lo"]), g["aL"]["hi"])
            F, nu_e, nu_s, _ = evaluate(a2, f["mag"], f["phase"])
            record(f"profile_aL_b{f['basin']}", a2, f["mag"], f["phase"],
                   F, nu_e, nu_s, "screen")
        for dm in np.arange(-0.15, 0.15 + 1e-9, 0.025):
            m2 = min(max(f["mag"] + dm, g["mag"]["lo"]), g["mag"]["hi"])
            F, nu_e, nu_s, _ = evaluate(f["aL"], m2, f["phase"])
            record(f"profile_mag_b{f['basin']}", f["aL"], m2, f["phase"],
                   F, nu_e, nu_s, "screen")
        for dp in np.arange(-0.3, 0.3 + 1e-9, 0.05):
            p2 = min(max(f["phase"] + dp, 0.0), np.pi)
            F, nu_e, nu_s, _ = evaluate(f["aL"], f["mag"], p2)
            record(f"profile_phase_b{f['basin']}", f["aL"], f["mag"], p2,
                   F, nu_e, nu_s, "screen")

    # ---- write CSVs
    cols = ["kind", "aL", "mag", "phase", "F", "p_lo", "p_hi",
            "nu_ent", "nu_sep", "quad", "qcb_half"]
    with open(HERE / "C_O1_ALL_RESULTS.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in ROWS:
            w.writerow(r)
    fcols = list(finalists[0].keys())
    for f in finalists:
        for c in ("F_prod", "qcb_half_prod", "dF_quad"):
            f.setdefault(c, "")
    with open(HERE / "C_O1_FINALISTS.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(finalists[0].keys()))
        w.writeheader()
        for f in finalists:
            w.writerow(f)

    kinds = {}
    for r in ROWS:
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
    nu_min = min(min(r["nu_ent"], r["nu_sep"]) for r in ROWS)
    print("\nrow counts by kind:", json.dumps(kinds, indent=1))
    print(f"total ALL_RESULTS rows: {len(ROWS)}")
    print(f"FINALISTS rows: {len(finalists)}")
    print(f"global min symplectic eigenvalue: {nu_min:.9f} (must be >= 1)")
    print(f"wall time: {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
