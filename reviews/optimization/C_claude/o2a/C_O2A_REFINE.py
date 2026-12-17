"""Task C_O2A — targeted local covariance refinement (no Fock, no trace
distance, no optimum claims). Produces the eight-point diversified shortlist
for O2b direct-Fock ranking.

Physics functions copied verbatim from the accepted Stage 1A corrected
pipeline (reviews/stage1a/C_claude/code/core.py, geometric k-grid); QCB
normalization as validated in Stage 1A / Kimi G1d. Self-contained by design;
frozen packages untouched.

Outputs (this directory): C_O2A_ALL_RESULTS.csv, C_O2A_SHORTLIST.csv.
Run: python3 C_O2A_REFINE.py   (deterministic, no seeds)
"""

import csv
import json
import time
from pathlib import Path

import numpy as np
from scipy.special import loggamma

HERE = Path(__file__).resolve().parent
P = json.loads((HERE / "C_O2A_PARAMS.json").read_text())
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
    k = np.geomspace(LAM, kmax_fac * max(a, 1.0), nk)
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
    pars = []
    for sig in (sig1, sig2):
        nu = np.sqrt(np.linalg.det(sig))
        ev, V = np.linalg.eigh(sig / nu)
        if np.linalg.det(V) < 0:
            V[:, 0] = -V[:, 0]
        pars.append((nu, ev, V))
    (nu1, ev1, V1), (nu2, ev2, V2) = pars
    best = np.inf
    for t in np.linspace(1e-4, 1.0 - 1e-4, ngrid):
        Vt1 = V1 @ np.diag(_Lams(nu1, t) * ev1) @ V1.T
        Vt2 = V2 @ np.diag(_Lams(nu2, 1.0 - t) * ev2) @ V2.T
        best = min(best, 2.0 * _Gs(nu1, t) * _Gs(nu2, 1.0 - t)
                   / np.sqrt(np.linalg.det(Vt1 + Vt2)))
    return best


# ------------------------------ evaluation ---------------------------------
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
    lam_e = float(np.linalg.eigvalsh(sig)[0])
    lam_s = float(np.linalg.eigvalsh(sig_s)[0])
    nu_e = float(np.sqrt(np.linalg.det(sig)))
    nu_s = float(np.sqrt(np.linalg.det(sig_s)))
    return F, (nu_e, nu_s, lam_e, lam_s), (sig, sig_s)


ROWS = []


def record(kind, a, mag, phase, F, phys, quad, Q=None):
    nu_e, nu_s, lam_e, lam_s = phys
    ROWS.append(dict(kind=kind, aL=round(a, 6), mag=round(mag, 6),
                     phase=round(phase, 8), F=F,
                     p_lo=0.5 * (1 - np.sqrt(1 - F)), p_hi=0.5 * np.sqrt(F),
                     nu_ent=nu_e, nu_sep=nu_s,
                     lam_min_ent=lam_e, lam_min_sep=lam_s,
                     quad=quad, qcb_half=(Q / 2 if Q is not None else "")))


def grid_axis(spec):
    lo, hi, step = spec
    return np.round(np.arange(lo, hi + 1e-9, step), 6)


def refine(seed, box, steps0, rounds, shrink, label):
    """Deterministic 3x3x3 shrinking-grid joint descent clipped to box."""
    cur = None
    steps = dict(steps0)
    a0, m0, p0 = seed
    F0, phys, _ = evaluate(a0, m0, p0)
    record(f"refine_{label}", a0, m0, p0, F0, phys, "screen")
    cur = (F0, a0, m0, p0)
    for _ in range(rounds):
        for k2 in steps:
            steps[k2] *= shrink
        cand = [cur]
        for da in (-steps["a"], 0, steps["a"]):
            for dm in (-steps["m"], 0, steps["m"]):
                for dp in (-steps["p"], 0, steps["p"]):
                    if da == dm == dp == 0:
                        continue
                    a2 = min(max(cur[1] + da, box["a"][0]), box["a"][1])
                    m2 = min(max(cur[2] + dm, box["m"][0]), box["m"][1])
                    p2 = min(max(cur[3] + dp, box["p"][0]), box["p"][1])
                    F, phys, _ = evaluate(a2, m2, p2)
                    record(f"refine_{label}", a2, m2, p2, F, phys, "screen")
                    cand.append((F, a2, m2, p2))
        cur = min(cand)
    return cur, steps


def main():
    t0 = time.time()
    counts = {}

    windows = {}
    for wname, w in P["windows"].items():
        aLs = grid_axis(w["aL"])
        mags = grid_axis(w["mag"])
        phs = np.round(np.linspace(w["phase"][0], w["phase"][1],
                                   int(w["phase"][2])), 8)
        windows[wname] = (aLs, mags, phs)
        print(f"window {wname}: {len(aLs)} x {len(mags)} x {len(phs)} = "
              f"{len(aLs)*len(mags)*len(phs)}")

    # ---- O2a.1: window grids
    Fg = {}
    for wname, (aLs, mags, phs) in windows.items():
        F3 = np.empty((len(aLs), len(mags), len(phs)))
        for i, a in enumerate(aLs):
            sectors(a)
            for j, m in enumerate(mags):
                for kk, ph in enumerate(phs):
                    F, phys, _ = evaluate(a, m, ph)
                    F3[i, j, kk] = F
                    record(f"grid_{wname}", a, m, ph, F, phys, "screen")
        Fg[wname] = F3
        print(f"  {wname}: min grid F = {F3.min():.6f}")

    # ---- basin detection + dedupe per window
    dr = P["dedupe_radius"]
    basins = {}
    for wname, (aLs, mags, phs) in windows.items():
        F3 = Fg[wname]
        mins = []
        for i in range(len(aLs)):
            for j in range(len(mags)):
                for kk in range(len(phs)):
                    v = F3[i, j, kk]
                    nb = F3[max(i-1, 0):i+2, max(j-1, 0):j+2, max(kk-1, 0):kk+2]
                    if v <= nb.min() + 1e-15:
                        mins.append((v, aLs[i], mags[j], phs[kk]))
        mins.sort()
        dist = []
        for m in mins:
            if not any(abs(m[1]-d[1]) <= dr["aL"] and abs(m[2]-d[2]) <= dr["mag"]
                       and abs(m[3]-d[3]) <= dr["phase"] for d in dist):
                dist.append(m)
        if len(dist) < P["basins_per_window"]:
            flat = sorted((F3[i, j, kk], aLs[i], mags[j], phs[kk])
                          for i in range(len(aLs)) for j in range(len(mags))
                          for kk in range(len(phs)))
            for m in flat:
                if len(dist) >= P["basins_per_window"]:
                    break
                if not any(abs(m[1]-d[1]) <= dr["aL"] and abs(m[2]-d[2]) <= dr["mag"]
                           and abs(m[3]-d[3]) <= dr["phase"] for d in dist):
                    dist.append(m)
        basins[wname] = dist[:max(P["basins_per_window"], len(dist))][:8]
        print(f"{wname}: lattice minima {len(mins)}, distinct kept {len(basins[wname])}")

    # ---- O2a.2: joint refinement (window basins + mandatory seeds)
    seeds = []
    for wname, bl in basins.items():
        for (Fb, a, m, ph) in bl:
            seeds.append((wname, f"{wname}_grid", (a, m, ph)))
    for sname, (a, m, ph, wname) in P["mandatory_seeds"].items():
        seeds.append((wname, f"seed_{sname}", (a, m, ph)))

    cands = []
    for wname, label, seed in seeds:
        w = P["windows"][wname]
        box = dict(a=(w["aL"][0], w["aL"][1]), m=(w["mag"][0], w["mag"][1]),
                   p=(min(w["phase"][0], w["phase"][1]),
                      max(w["phase"][0], w["phase"][1])))
        steps0 = dict(a=w["aL"][2], m=w["mag"][2],
                      p=(w["phase"][1] - w["phase"][0]) / (int(w["phase"][2]) - 1))
        (F, a, m, ph), steps = refine(seed, box, steps0,
                                      P["refine"]["rounds"],
                                      P["refine"]["shrink"], label)
        cands.append(dict(window=wname, label=label, aL=a, mag=m, phase=ph,
                          F_screen=F, final_steps=steps))
        print(f"refined {label}: ({a:.4f}, {m:.4f}, {ph:.4f}) F={F:.6f}")

    # continuity point: own small box
    cp = P["continuity_point"]
    a, m, ph = cp["seed"]
    box = dict(a=(a - cp["box"]["aL"], a + cp["box"]["aL"]),
               m=(m - cp["box"]["mag"], m + cp["box"]["mag"]),
               p=(ph - cp["box"]["phase"], ph + cp["box"]["phase"]))
    steps0 = dict(a=0.5, m=0.025, p=0.05)
    (F, a2, m2, p2), steps = refine((a, m, ph), box, steps0,
                                    P["refine"]["rounds"],
                                    P["refine"]["shrink"], "continuity_24")
    cands.append(dict(window="continuity", label="continuity_24", aL=a2,
                      mag=m2, phase=p2, F_screen=F, final_steps=steps))
    print(f"refined continuity_24: ({a2:.4f}, {m2:.4f}, {p2:.4f}) F={F:.6f}")

    # dedupe refined candidates (same radii), keep best per cluster
    cands.sort(key=lambda c: c["F_screen"])
    kept = []
    for c in cands:
        if not any(c["window"] == d["window"]
                   and abs(c["aL"]-d["aL"]) <= dr["aL"]
                   and abs(c["mag"]-d["mag"]) <= dr["mag"]
                   and abs(c["phase"]-d["phase"]) <= dr["phase"] for d in kept):
            kept.append(c)
    print(f"refined candidates: {len(cands)} -> {len(kept)} after dedupe")

    # ---- O2a.3 diagnostics on every kept candidate
    for c in kept:
        F, phys, (sig, sig_s) = evaluate(c["aL"], c["mag"], c["phase"])
        Q = qcb(sig, sig_s)
        record("candidate", c["aL"], c["mag"], c["phase"], F, phys, "screen", Q)
        c.update(qcb_half_screen=Q / 2,
                 p_lo=0.5 * (1 - np.sqrt(1 - F)), p_hi=0.5 * np.sqrt(F),
                 nu_ent=phys[0], nu_sep=phys[1],
                 lam_min_ent=phys[2], lam_min_sep=phys[3])
        Fp, physp, (sg, sgs) = evaluate(c["aL"], c["mag"], c["phase"], "prod")
        Qp = qcb(sg, sgs)
        record("candidate_prod", c["aL"], c["mag"], c["phase"], Fp, physp,
               "prod", Qp)
        c.update(F_prod=Fp, qcb_half_prod=Qp / 2, dF_quad=Fp - c["F_screen"])
        F0, phys0, (sg, sgs) = evaluate(c["aL"], c["mag"], 0.0)
        record("candidate_phase0", c["aL"], c["mag"], 0.0, F0, phys0, "screen",
               qcb(sg, sgs))
        c["F_phase0"] = F0
        Fm, physm, (sg, sgs) = evaluate(c["aL"], c["mag"], -c["phase"])
        record("candidate_mirror", c["aL"], c["mag"], -c["phase"], Fm, physm,
               "screen", qcb(sg, sgs))
        c["F_mirror"] = Fm
        # 1D local profiles
        pf = P["profiles"]
        for ax, key, step in (("aL", "aL", pf["steps"]["aL"]),
                              ("mag", "mag", pf["steps"]["mag"]),
                              ("phase", "phase", pf["steps"]["phase"])):
            best = (np.inf, None)
            w = P["windows"].get(c["window"])
            for dd in range(-pf["halfwidth_steps"], pf["halfwidth_steps"] + 1):
                v = dict(aL=c["aL"], mag=c["mag"], phase=c["phase"])
                v[key] = v[key] + dd * step
                F1, phys1, _ = evaluate(v["aL"], v["mag"], v["phase"])
                record(f"profile_{ax}_{c['label']}", v["aL"], v["mag"],
                       v["phase"], F1, phys1, "screen")
                if F1 < best[0]:
                    best = (F1, v[key], dd)
            c[f"profile_min_{ax}"] = best[1]
            c[f"profile_min_F_{ax}"] = best[0]
            c[f"profile_interior_{ax}"] = bool(abs(best[2]) < pf["halfwidth_steps"])
        # boundary flags: exact and near (within one final refinement step)
        if c["window"] in P["windows"]:
            w = P["windows"][c["window"]]
            fs = c["final_steps"]
            near = {}
            for key, (lo, hi), st in (("aL", (w["aL"][0], w["aL"][1]), fs["a"]),
                                      ("mag", (w["mag"][0], w["mag"][1]), fs["m"]),
                                      ("phase", (min(w["phase"][0], w["phase"][1]),
                                                 max(w["phase"][0], w["phase"][1])), fs["p"])):
                d = min(abs(c[key] - lo), abs(c[key] - hi))
                near[key] = ("exact" if d < 1e-9 else
                             "near" if d <= st + 1e-12 else "interior")
            c["boundary_aL"], c["boundary_mag"], c["boundary_phase"] = \
                near["aL"], near["mag"], near["phase"]
        else:
            c["boundary_aL"] = c["boundary_mag"] = c["boundary_phase"] = "n/a"
        c.pop("final_steps")

    # comparison checkpoints (no refinement)
    for name, (a, m, ph) in P["comparison_checkpoints"].items():
        for quad in ("screen", "prod"):
            F, phys, (sg, sgs) = evaluate(a, m, ph, quad)
            record(f"checkpoint_{name}", a, m, ph, F, phys, quad, qcb(sg, sgs))

    # ---- O2a.4: shortlist of exactly 8
    sl_rules = P["shortlist"]
    by_window = {}
    for c in kept:
        by_window.setdefault(c["window"], []).append(c)
    for v in by_window.values():
        v.sort(key=lambda c: c["F_screen"])

    shortlist = []

    def dist_to_sl(c):
        if not shortlist:
            return np.inf
        return min(max(abs(c["aL"]-s["aL"]) / 1.0, abs(c["mag"]-s["mag"]) / 0.05,
                       abs(c["phase"]-s["phase"]) / 0.15) for s in shortlist)

    def take(c, why):
        c2 = dict(c)
        c2["selection_rule"] = why
        shortlist.append(c2)

    # 3 diverse L+ (best, then best with normalized distance > 1 to selected)
    lp = by_window.get("Lplus", [])
    take(lp[0], "Lplus best F")
    for c in lp[1:]:
        if sum(1 for s in shortlist if s["window"] == "Lplus") >= 3:
            break
        if dist_to_sl(c) > 1.0:
            take(c, "Lplus valley diversity (normalized distance > 1)")
    # 1 L- if competitive
    lm = by_window.get("Lminus", [])
    if lm and lm[0]["F_screen"] <= lp[0]["F_screen"] + sl_rules["lminus_competitiveness_dF"]:
        take(lm[0], "Lminus best (competitive within dF <= 0.005)")
    else:
        why = (f"Lminus best F = {lm[0]['F_screen']:.6f} not competitive "
               if lm else "no Lminus candidate ") + "- slot released to next-best overall"
        print("Lminus:", why)
    # 2 M
    for c in by_window.get("M", [])[:2]:
        take(c, "M family floor")
    # continuity point
    for c in by_window.get("continuity", []):
        take(c, "aL=24 continuity anchor")
        break
    # diversity point + fill to exactly 8 by next-best distinct
    pool = sorted((c for c in kept if not any(
        c["label"] == s["label"] for s in shortlist)),
        key=lambda c: c["F_screen"])
    divers = [c for c in pool
              if c["F_screen"] <= by_window[c["window"]][0]["F_screen"] + 0.003]
    if divers and len(shortlist) < sl_rules["size"]:
        best_div = max(divers, key=dist_to_sl)
        take(best_div, "diversity rule (max min normalized distance among near-floor)")
    for c in pool:
        if len(shortlist) >= sl_rules["size"]:
            break
        if not any(c["label"] == s["label"] for s in shortlist):
            take(c, "fill to 8 by next-best F, distinct label")
    shortlist = shortlist[:sl_rules["size"]]
    assert len(shortlist) == 8, "shortlist must have exactly 8 entries"

    # ---- write CSVs with row-count assertions
    cols = ["kind", "aL", "mag", "phase", "F", "p_lo", "p_hi", "nu_ent",
            "nu_sep", "lam_min_ent", "lam_min_sep", "quad", "qcb_half"]
    with open(HERE / "C_O2A_ALL_RESULTS.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in ROWS:
            w.writerow(r)
    n_written = sum(1 for _ in open(HERE / "C_O2A_ALL_RESULTS.csv")) - 1
    assert n_written == len(ROWS), (n_written, len(ROWS))

    slcols = list(shortlist[0].keys())
    with open(HERE / "C_O2A_SHORTLIST.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=slcols)
        w.writeheader()
        for c in shortlist:
            w.writerow(c)
    n_sl = sum(1 for _ in open(HERE / "C_O2A_SHORTLIST.csv")) - 1
    assert n_sl == 8, n_sl

    for r in ROWS:
        counts[r["kind"].split("_")[0]] = counts.get(r["kind"].split("_")[0], 0) + 1
    lam_min = min(min(r["lam_min_ent"], r["lam_min_sep"]) for r in ROWS)
    nu_min = min(min(r["nu_ent"], r["nu_sep"]) for r in ROWS)
    print("\nrow counts by kind-group:", json.dumps(counts, indent=1))
    print(f"total ALL_RESULTS rows: {len(ROWS)} (assert passed)")
    print(f"SHORTLIST rows: {n_sl} (assert passed)")
    print(f"global min ordinary eigenvalue: {lam_min:.9f} (must be > 0)")
    print(f"global min symplectic eigenvalue: {nu_min:.9f} (must be >= 1)")
    print("\nSHORTLIST:")
    for i, c in enumerate(shortlist, 1):
        print(f" {i}. [{c['window']}] ({c['aL']:.4f}, {c['mag']:.4f}, "
              f"{c['phase']:.4f}) F={c['F_screen']:.6f} "
              f"QCB/2={c['qcb_half_screen']:.6f} <- {c['selection_rule']}")
    print(f"\nwall time {time.time()-t0:.0f}s")
    print("O2A COMPLETE - STOPPING. No Fock or trace-distance computation "
          "was performed; O2b is a separate task.")


if __name__ == "__main__":
    main()
