"""Task C_O2A2 — family-L boundary and periodic-seam closure (covariance
level only; no Fock, no trace distance, no optimum claims).

Fixes the two O2a audit findings: (i) phase is treated periodically —
canonical representation [-pi, pi), circular distances, wrapped refinement
steps and wrapped profiles; the scan arc is parameterized by unwrapped theta
in [2.10, 2pi-2.10] so the seam is interior to the array and needs no special
handling; (ii) a joint (aL, mag, phase) scan below aL=4.5 with magnitude up
to 2.60 tests correlated continuation of the valley.

Physics functions copied verbatim from the accepted Stage 1A corrected
pipeline (geometric k-grid); QCB per Stage 1A / Kimi G1d validation.

Outputs: C_O2A2_ALL_RESULTS.csv, C_O2A2_SHORTLIST.csv (asserted row counts).
Run: python3 C_O2A2_CLOSE.py  (deterministic)
"""

import csv
import json
import time
from pathlib import Path

import numpy as np
from scipy.special import loggamma

HERE = Path(__file__).resolve().parent
P = json.loads((HERE / "C_O2A2_PARAMS.json").read_text())
NPAR = P["model"]["N"]
LAM = P["model"]["Lambda"]
S_SQ = P["model"]["s"]
TWO_PI = 2.0 * np.pi


def wrap(phi):
    return ((phi + np.pi) % TWO_PI) - np.pi


def dphi(p1, p2):
    return abs(wrap(p1 - p2))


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
    phase = wrap(phase)
    o = overlaps(sectors(a, quad), mag * np.exp(1j * phase))
    sig, sig_s = covariance_pair(*o, S_SQ)
    F = float(fidelity(sig, sig_s))
    phys = (float(np.sqrt(np.linalg.det(sig))), float(np.sqrt(np.linalg.det(sig_s))),
            float(np.linalg.eigvalsh(sig)[0]), float(np.linalg.eigvalsh(sig_s)[0]))
    return F, phys, (sig, sig_s)


ROWS = []


def record(kind, a, mag, phase, F, phys, quad, Q=None):
    nu_e, nu_s, lam_e, lam_s = phys
    ROWS.append(dict(kind=kind, aL=round(a, 6), mag=round(mag, 6),
                     phase=round(wrap(phase), 8), F=F,
                     p_lo=0.5 * (1 - np.sqrt(1 - F)), p_hi=0.5 * np.sqrt(F),
                     nu_ent=nu_e, nu_sep=nu_s,
                     lam_min_ent=lam_e, lam_min_sep=lam_s,
                     quad=quad, qcb_half=(Q / 2 if Q is not None else "")))


def refine_wrapped(seed, rounds, shrink, steps0, label, box_a, box_m):
    a0, m0, p0 = seed
    F0, phys, _ = evaluate(a0, m0, p0)
    record(f"refine_{label}", a0, m0, p0, F0, phys, "screen")
    cur = (F0, a0, m0, wrap(p0))
    steps = dict(steps0)
    for _ in range(rounds):
        for k2 in steps:
            steps[k2] *= shrink
        cand = [cur]
        for da in (-steps["aL"], 0, steps["aL"]):
            for dm in (-steps["mag"], 0, steps["mag"]):
                for dp in (-steps["phase"], 0, steps["phase"]):
                    if da == dm == dp == 0:
                        continue
                    a2 = min(max(cur[1] + da, box_a[0]), box_a[1])
                    m2 = min(max(cur[2] + dm, box_m[0]), box_m[1])
                    p2 = wrap(cur[3] + dp)      # periodic, never clipped
                    F, phys, _ = evaluate(a2, m2, p2)
                    record(f"refine_{label}", a2, m2, p2, F, phys, "screen")
                    cand.append((F, a2, m2, p2))
        cur = min(cand)
    return cur, steps


def main():
    t0 = time.time()
    d = P["closure_domain"]
    aLs = np.round(np.arange(d["aL"][0], d["aL"][1] + 1e-9, d["aL"][2]), 6)
    mags = np.round(np.arange(d["mag"][0], d["mag"][1] + 1e-9, d["mag"][2]), 6)
    thetas = np.linspace(d["phase_arc_unwrapped"][0], d["phase_arc_unwrapped"][1],
                         int(d["phase_arc_unwrapped"][2]))
    print(f"closure grid: {len(aLs)} x {len(mags)} x {len(thetas)} = "
          f"{len(aLs)*len(mags)*len(thetas)} (theta arc crosses the seam "
          f"internally)")

    # ---- joint wrapped scan
    F3 = np.empty((len(aLs), len(mags), len(thetas)))
    for i, a in enumerate(aLs):
        sectors(a)
        for j, m in enumerate(mags):
            for kk, th in enumerate(thetas):
                F, phys, _ = evaluate(a, m, th)
                F3[i, j, kk] = F
                record("grid", a, m, th, F, phys, "screen")
        print(f"  aL={a}: min slice F={F3[i].min():.6f}")

    # ---- strict lattice minima (theta direction is interior across the
    #      seam by construction; arc endpoints are ordinary scan edges)
    mins = []
    for i in range(len(aLs)):
        for j in range(len(mags)):
            for kk in range(len(thetas)):
                v = F3[i, j, kk]
                nb = F3[max(i-1, 0):i+2, max(j-1, 0):j+2, max(kk-1, 0):kk+2]
                if v <= nb.min() + 1e-15:
                    mins.append((v, aLs[i], mags[j], wrap(thetas[kk])))
    mins.sort()
    dr = P["dedupe_radius"]
    seeds = []
    for m in mins:
        if not any(abs(m[1]-s[1]) <= dr["aL"] and abs(m[2]-s[2]) <= dr["mag"]
                   and dphi(m[3], s[3]) <= dr["dphi_circular"] for s in seeds):
            seeds.append(m)
    if len(seeds) < P["grid_seeds_kept"]:
        flat = sorted((F3[i, j, kk], aLs[i], mags[j], wrap(thetas[kk]))
                      for i in range(len(aLs)) for j in range(len(mags))
                      for kk in range(len(thetas)))
        for m in flat:
            if len(seeds) >= P["grid_seeds_kept"]:
                break
            if not any(abs(m[1]-s[1]) <= dr["aL"] and abs(m[2]-s[2]) <= dr["mag"]
                       and dphi(m[3], s[3]) <= dr["dphi_circular"] for s in seeds):
                seeds.append(m)
    seeds = seeds[:max(P["grid_seeds_kept"], len(seeds))][:12]
    print(f"lattice minima {len(mins)}, circularly distinct seeds kept {len(seeds)}")

    # ---- wrapped joint refinement (grid seeds + mandatory seeds)
    todo = [(f"grid{i+1}", (s[1], s[2], s[3])) for i, s in enumerate(seeds)]
    todo += [(f"seed_{k}", tuple(v)) for k, v in P["mandatory_seeds"].items()]
    box_a = (d["aL"][0], d["aL"][1])
    box_m = (d["mag"][0], d["mag"][1])
    steps0 = P["refinement"]["initial_steps"]
    cands = []
    for label, seed in todo:
        (F, a, m, ph), steps = refine_wrapped(
            seed, P["refinement"]["rounds"], P["refinement"]["shrink"],
            steps0, label, box_a, box_m)
        cands.append(dict(label=label, aL=a, mag=m, phase=wrap(ph), F_screen=F,
                          final_steps=steps))
        print(f"refined {label}: ({a:.4f}, {m:.4f}, {wrap(ph):+.4f}) F={F:.6f}")

    # circular dedupe of refined candidates, best-F representative kept
    cands.sort(key=lambda c: c["F_screen"])
    kept = []
    for c in cands:
        if not any(abs(c["aL"]-k2["aL"]) <= dr["aL"]
                   and abs(c["mag"]-k2["mag"]) <= dr["mag"]
                   and dphi(c["phase"], k2["phase"]) <= dr["dphi_circular"]
                   for k2 in kept):
            kept.append(c)
    print(f"refined candidates {len(cands)} -> circularly distinct {len(kept)}")

    # ---- diagnostics
    pf = P["profiles"]
    for c in kept:
        F, phys, (sig, sig_s) = evaluate(c["aL"], c["mag"], c["phase"])
        Q = qcb(sig, sig_s)
        record("candidate", c["aL"], c["mag"], c["phase"], F, phys, "screen", Q)
        c.update(qcb_half_screen=Q / 2, p_lo=0.5 * (1 - np.sqrt(1 - F)),
                 p_hi=0.5 * np.sqrt(F), nu_ent=phys[0], nu_sep=phys[1],
                 lam_min_ent=phys[2], lam_min_sep=phys[3])
        Fp, physp, (sg, sgs) = evaluate(c["aL"], c["mag"], c["phase"], "prod")
        record("candidate_prod", c["aL"], c["mag"], c["phase"], Fp, physp,
               "prod", qcb(sg, sgs))
        c.update(F_prod=Fp, dF_quad=Fp - c["F_screen"])
        F0, phys0, (sg, sgs) = evaluate(c["aL"], c["mag"], 0.0)
        record("candidate_phase0", c["aL"], c["mag"], 0.0, F0, phys0,
               "screen", qcb(sg, sgs))
        c["F_phase0"] = F0
        pm = wrap(-c["phase"])
        Fm, physm, (sg, sgs) = evaluate(c["aL"], c["mag"], pm)
        record("candidate_mirror", c["aL"], c["mag"], pm, Fm, physm,
               "screen", qcb(sg, sgs))
        c["F_mirror_wrapped"] = Fm
        for ax, step in pf["steps"].items():
            best = (np.inf, None, 0)
            for dd in range(-pf["halfwidth_steps"], pf["halfwidth_steps"] + 1):
                v = dict(aL=c["aL"], mag=c["mag"], phase=c["phase"])
                v[ax] = wrap(v[ax] + dd * step) if ax == "phase" else v[ax] + dd * step
                if ax == "aL":
                    v[ax] = min(max(v[ax], box_a[0]), box_a[1])
                if ax == "mag":
                    v[ax] = min(max(v[ax], box_m[0]), box_m[1])
                F1, phys1, _ = evaluate(v["aL"], v["mag"], v["phase"])
                record(f"profile_{ax}_{c['label']}", v["aL"], v["mag"],
                       v["phase"], F1, phys1, "screen")
                if F1 < best[0]:
                    best = (F1, v[ax], dd)
            c[f"profile_min_{ax}"] = best[1]
            c[f"profile_interior_{ax}"] = bool(abs(best[2]) < pf["halfwidth_steps"])
        fs = c.pop("final_steps")
        for key, (lo, hi), st in (("aL", box_a, fs["aL"]),
                                  ("mag", box_m, fs["mag"])):
            dd = min(abs(c[key] - lo), abs(c[key] - hi))
            c[f"boundary_{key}"] = ("exact" if dd < 1e-9 else
                                    "near" if dd <= st + 1e-12 else "interior")

    # ---- joint boundary test
    best = kept[0]
    slab_a = [r for r in ROWS if r["kind"].startswith(("grid", "refine"))
              and r["aL"] <= P["joint_boundary_test"]["aL_slab"]]
    slab_m = [r for r in ROWS if r["kind"].startswith(("grid", "refine"))
              and r["mag"] >= P["joint_boundary_test"]["mag_slab"]]
    minF_a = min(r["F"] for r in slab_a)
    minF_m = min(r["F"] for r in slab_m)
    # trend toward outer boundaries: best F per aL column / mag row
    bestF_per_aL = {a: min(F3[i].min() for i in [list(aLs).index(a)])
                    for a in aLs}
    firstcols = [float(F3[i].min()) for i in range(3)]
    lastmags = [float(F3[:, j, :].min()) for j in range(len(mags) - 3, len(mags))]
    boundary_open = (minF_a <= best["F_screen"] + 1e-9
                     or minF_m <= best["F_screen"] + 1e-9
                     or firstcols[0] < firstcols[1] < firstcols[2]
                     or lastmags[-1] < lastmags[-2] < lastmags[-3])
    verdict = "BOUNDARY STILL OPEN" if boundary_open else "DOMAIN CLOSED FOR O2B"
    jb = dict(best_F=best["F_screen"],
              min_F_aL_slab=minF_a, min_F_mag_slab=minF_m,
              bestF_first_three_aL_columns=firstcols,
              bestF_last_three_mag_rows=lastmags,
              verdict=verdict)
    print(json.dumps(jb, indent=1))

    # controls (report only)
    for name, (a, m, ph) in P["controls_reported_not_shortlisted"].items():
        F, phys, (sg, sgs) = evaluate(a, m, ph, "prod")
        record(f"control_{name}", a, m, ph, F, phys, "prod", qcb(sg, sgs))

    # ---- shortlist: 4 L (circularly distinct) + 2 M + continuity + diversity
    shortlist = []

    def ndist(c, s):
        return max(abs(c["aL"]-s["aL"]) / 0.5, abs(c["mag"]-s["mag"]) / 0.05,
                   dphi(c["phase"], s["phase"]) / 0.15)

    def take(c, why):
        c2 = {k: c[k] for k in ("aL", "mag", "phase", "F_screen") if k in c}
        c2.update(window="L_closure" if c.get("label") else c["window"],
                  label=c.get("label", c.get("window")),
                  qcb_half=c.get("qcb_half_screen", ""),
                  provenance=c.get("provenance", "o2a2_refined"),
                  selection_rule=why)
        for k in ("F_prod", "dF_quad", "boundary_aL", "boundary_mag",
                  "profile_interior_aL", "profile_interior_mag",
                  "profile_interior_phase"):
            c2[k] = c.get(k, "")
        shortlist.append(c2)

    take(kept[0], "best located family-L candidate (closure domain)")
    for c in kept[1:]:
        if sum(1 for s in shortlist) >= 4:
            break
        if all(ndist(c, s) > 1.0 for s in shortlist):
            take(c, "family-L valley diversity (circular normalized distance > 1)")
    i = 1
    while len(shortlist) < 4 and i < len(kept):
        c = kept[i]
        if not any(c["label"] == s["label"] for s in shortlist):
            take(c, "fill L slots by next-best circularly distinct")
        i += 1
    prov = P["shortlist"]["o2a_provenance"]
    for name in ("M1", "M2", "continuity_24"):
        a, m, ph, F = prov[name]
        shortlist.append(dict(window="M" if name.startswith("M") else "continuity",
                              label=name, aL=a, mag=m, phase=ph, F_screen=F,
                              qcb_half="", provenance="copied from O2a shortlist",
                              selection_rule="O2a provenance (unchanged)",
                              F_prod="", dF_quad="", boundary_aL="", boundary_mag="",
                              profile_interior_aL="", profile_interior_mag="",
                              profile_interior_phase=""))
    # diversity slot
    pool = [c for c in kept if not any(c["label"] == s["label"] for s in shortlist)]
    divers = [c for c in pool if c["F_screen"] <= kept[0]["F_screen"] + 0.003]
    if divers:
        cd = max(divers, key=lambda c: min(ndist(c, s) for s in shortlist))
        take(cd, "diversity rule (max min circular normalized distance among near-floor)")
    else:
        for c in pool:
            take(c, "diversity slot: next-best circularly distinct (no near-floor alternative)")
            break
    shortlist = shortlist[:P["shortlist"]["size"]]
    assert len(shortlist) == 8, len(shortlist)
    # no periodic duplicates
    for x in range(len(shortlist)):
        for y in range(x + 1, len(shortlist)):
            sx, sy = shortlist[x], shortlist[y]
            assert not (abs(sx["aL"]-sy["aL"]) <= 1e-6
                        and abs(sx["mag"]-sy["mag"]) <= 1e-6
                        and dphi(sx["phase"], sy["phase"]) <= 1e-6), \
                "periodic duplicate in shortlist"

    # ---- write CSVs with assertions
    cols = ["kind", "aL", "mag", "phase", "F", "p_lo", "p_hi", "nu_ent",
            "nu_sep", "lam_min_ent", "lam_min_sep", "quad", "qcb_half"]
    with open(HERE / "C_O2A2_ALL_RESULTS.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in ROWS:
            w.writerow(r)
    n = sum(1 for _ in open(HERE / "C_O2A2_ALL_RESULTS.csv")) - 1
    assert n == len(ROWS), (n, len(ROWS))
    with open(HERE / "C_O2A2_SHORTLIST.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(shortlist[0].keys()))
        w.writeheader()
        for c in shortlist:
            w.writerow(c)
    nsl = sum(1 for _ in open(HERE / "C_O2A2_SHORTLIST.csv")) - 1
    assert nsl == 8, nsl

    counts = {}
    for r in ROWS:
        counts[r["kind"].split("_")[0]] = counts.get(r["kind"].split("_")[0], 0) + 1
    lam_min = min(min(r["lam_min_ent"], r["lam_min_sep"]) for r in ROWS)
    nu_min = min(min(r["nu_ent"], r["nu_sep"]) for r in ROWS)
    print("\nrow counts by kind-group:", json.dumps(counts, indent=1))
    print(f"total rows: {len(ROWS)} (assert passed); shortlist 8 (assert passed)")
    print(f"min ordinary eigenvalue {lam_min:.9f} (>0); "
          f"min symplectic {nu_min:.9f} (>=1)")
    print("\nSHORTLIST:")
    for i, c in enumerate(shortlist, 1):
        print(f" {i}. [{c['window']}] ({c['aL']:.4f}, {c['mag']:.4f}, "
              f"{float(c['phase']):+.4f}) F={c['F_screen']:.6f} <- {c['selection_rule']}")
    print(f"\nwall time {time.time()-t0:.0f}s")
    print(f"\nVERDICT: {verdict}")
    print("O2A2 COMPLETE - STOPPING. No Fock or trace-distance computation "
          "was performed.")


if __name__ == "__main__":
    main()
