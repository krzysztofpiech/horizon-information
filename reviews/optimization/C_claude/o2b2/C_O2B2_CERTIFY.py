#!/usr/bin/env python3
"""O2b2 — certification of the O2b1 best-ranked candidate L1 (with L2 and
the canonical source control SRC).

Stages (each writes results/<stage>.json atomically; --resume skips finished
stages, so the run survives container loss if results/ is committed):

  inputs     reproduce O2b1 reference values; recompute every row of the
             Kimi O2b2a sensitivity CSV (objective and diagnostic columns)
  fock       Fock-truncation certification at nmax in {1400,2200,2600,3000}
             using EXACT projections P rho P (state built in an enlarged
             space nmax+margin, then projected); construction-margin check
  quadrature covariance-quadrature propagation: componentwise sigma
             differences for three refined grids, a rigorous trace-distance
             bound on the induced p shift (triangle + Fuchs-van de Graaf,
             fidelity in 50-digit arithmetic), and the observed p shift
  stencil    3x3x3 direct-D stencil around L1 and L2 at nmax=1000 with a
             quadratic model (gradient, Hessian, predicted local gap),
             verified by one direct evaluation at the model minimiser
  budget     componentwise error budget, CSV tables, verdict

Physics: the frozen accepted Stage 1A implementation, SHA-256 verified.
No formula, physical parameter or shortlist coordinate is changed.

Usage: python3 C_O2B2_CERTIFY.py [--stage S ...] [--resume]
"""

import argparse
import csv
import hashlib
import importlib.util
import itertools
import json
import os
import sys
import time
from pathlib import Path

import mpmath as mp
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
P = json.loads((HERE / "C_O2B2_PARAMS.json").read_text())
RES = HERE / "results"
RES.mkdir(exist_ok=True)
TWO_PI = 2.0 * np.pi
mp.mp.dps = P["fidelity_precision_digits"]


def wrap(phi):
    return ((phi + np.pi) % TWO_PI) - np.pi


# ------------------------------ frozen core --------------------------------
def load_core():
    path = REPO / P["frozen_core"]["path"]
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if got != P["frozen_core"]["sha256"]:
        sys.exit(f"frozen core hash mismatch: {got}")
    spec = importlib.util.spec_from_file_location("s1a_core", path)
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    core.NPAR = P["model"]["N"]
    core.LAM = P["model"]["Lambda"]
    return core


core = load_core()
_sec = {}


def sigma_pair(aL, mag, phase, q=None):
    q = q or P["quadrature_production"]
    key = (round(aL, 10), q["nl"], q["nk"], q["kmax_fac"], q["lspan"])
    if key not in _sec:
        _sec[key] = core.sector_integrals(aL, nl=q["nl"], nk=q["nk"],
                                          kmax_fac=q["kmax_fac"], lspan=q["lspan"])
    o = core.overlaps_from_sectors(_sec[key], cA=mag * np.exp(1j * phase), cB=1.0)
    sig, sig_s = core.covariance_pair(*o, P["model"]["s"])
    for m in (sig, sig_s):
        assert np.allclose(m, m.T, atol=1e-12) and np.all(np.isreal(m))
        assert np.linalg.eigvalsh(m)[0] > 0
        assert np.sqrt(np.linalg.det(m)) >= 1.0 - 1e-12
    return sig, sig_s


def rho_proj(sig, nmax, margin=None):
    """Exact projection P rho P: build in nmax+margin, keep the nmax block."""
    margin = P["fock"]["margin"] if margin is None else margin
    return core.gaussian_rho_fock(sig, nmax + margin)[:nmax + 1, :nmax + 1]


def trace_distance(r1, r2):
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(r1 - r2))))


def p_at(sig, sig_s, nmax, margin=None, direct=False):
    if direct:
        r1, r2 = core.gaussian_rho_fock(sig, nmax), core.gaussian_rho_fock(sig_s, nmax)
    else:
        r1, r2 = rho_proj(sig, nmax, margin), rho_proj(sig_s, nmax, margin)
    D = trace_distance(r1, r2)
    return 0.5 * (1.0 - D), D, float(np.real(np.trace(r1))), float(np.real(np.trace(r2)))


def mp_fidelity(s1, s2):
    """Squared-overlap Gaussian fidelity (paper Eq. 15) in high precision."""
    A = [[mp.mpf(float(x)) for x in row] for row in s1]
    B = [[mp.mpf(float(x)) for x in row] for row in s2]
    det = lambda M: M[0][0] * M[1][1] - M[0][1] * M[1][0]
    S = [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]
    Dl = det(S)
    dl = (det(A) - 1) * (det(B) - 1)
    return 2 / (mp.sqrt(Dl + dl) - mp.sqrt(dl))


def save(stage, obj):
    tmp = RES / f"{stage}.json.tmp"
    tmp.write_text(json.dumps(obj, indent=1))
    os.replace(tmp, RES / f"{stage}.json")
    print(f"[saved] results/{stage}.json")


def pt(name):
    d = P["points"][name]
    assert abs(wrap(d["phase"]) - d["phase"]) < 1e-12, "non-canonical phase"
    return d["aL"], d["mag"], d["phase"]


# --------------------------------- stages ----------------------------------
def stage_inputs():
    out = dict(o2b1_reproduction={}, o2b2a_recompute=[])
    ref = P["o2b1_reference_1400"]
    for name, nmax, rkey in (("L1", 1400, "L1"), ("L2", 1400, "L2"),
                             ("SRC", 1000, "SRC_1000")):
        sig, sig_s = sigma_pair(*pt(name))
        p, D, t1, t2 = p_at(sig, sig_s, nmax, direct=True)
        out["o2b1_reproduction"][name] = dict(nmax=nmax, p_direct=p,
                                              p_o2b1=ref[rkey], diff=p - ref[rkey])
        print(f"  O2b1 repro {name}@{nmax}: p={p:.12f} diff={p-ref[rkey]:.2e}")
    with open(REPO / P["o2b2a_reference_csv"]) as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        a, m, ph = float(r["aL"]), float(r["mag"]), float(r["phase"])
        sig, sig_s = sigma_pair(a, m, ph)
        F = float(core.fidelity(sig, sig_s))
        Q, _ = core.qcb(sig, sig_s)
        p, D, _, _ = p_at(sig, sig_s, 600, direct=True)
        rec = dict(seed=r["seed"], variation=r["variation"], aL=a, mag=m, phase=ph,
                   p600_recomputed=p, p600_reported=float(r["p_600"]),
                   F_recomputed=F, F_reported=float(r["F"]),
                   qcb_half_recomputed=Q / 2, qcb_half_reported=float(r["qcb_half"]),
                   nu_ent_recomputed=float(np.sqrt(np.linalg.det(sig))),
                   nu_ent_reported=float(r["nu_ent"]))
        out["o2b2a_recompute"].append(rec)
        print(f"  O2b2a {r['seed']}/{r['variation']}: dp={p-float(r['p_600']):.1e} "
              f"dF={F-float(r['F']):.2e}")
    save("inputs", out)


def stage_fock():
    out = {}
    for name in P["points"]:
        sig, sig_s = sigma_pair(*pt(name))
        F = float(core.fidelity(sig, sig_s))
        Q, _ = core.qcb(sig, sig_s)
        rows = []
        for nmax in P["fock"]["cutoffs_certify"]:
            t0 = time.time()
            p, D, t1, t2 = p_at(sig, sig_s, nmax)
            e1, e2 = core.tail_bound(sig, nmax), core.tail_bound(sig_s, nmax)
            gentle = float(np.sqrt(e1) + np.sqrt(e2))
            assert t1 <= 1 + 1e-12 and t2 <= 1 + 1e-12, "projected trace > 1"
            assert p <= Q / 2 + gentle / 2 + 1e-12, "QCB violated"
            assert 1 - np.sqrt(F) - gentle <= D <= np.sqrt(1 - F) + gentle, "FvG violated"
            rows.append(dict(point=name, nmax=nmax, p=p, D=D, trace_ent=t1,
                             trace_sep=t2, eps_ent=float(e1), eps_sep=float(e2),
                             gentle_D=gentle, cert_p_halfwidth=gentle / 2,
                             F=F, qcb_half=Q / 2, seconds=round(time.time() - t0, 1)))
            print(f"  {name} nmax={nmax}: p={p:.12f} cert+-{gentle/2:.2e} "
                  f"({rows[-1]['seconds']}s)")
        # construction checks: direct truncated build vs exact projection,
        # and projection margin 600 vs 1200 at the top cutoff
        p_dir, _, _, _ = p_at(sig, sig_s, 1400, direct=True)
        p_proj = next(r["p"] for r in rows if r["nmax"] == 1400)
        ntop = max(P["fock"]["cutoffs_certify"])
        p_m2, _, _, _ = p_at(sig, sig_s, ntop, margin=P["fock"]["margin_check"])
        p_top = next(r["p"] for r in rows if r["nmax"] == ntop)
        out[name] = dict(rows=rows,
                         direct_vs_projection_1400=p_dir - p_proj,
                         margin_check_top=dict(nmax=ntop, p_margin600=p_top,
                                               p_margin1200=p_m2,
                                               diff=p_m2 - p_top))
        print(f"  {name}: direct-vs-proj@1400 {p_dir-p_proj:.2e}; "
              f"margin 600 vs 1200 @{ntop}: {p_m2-p_top:.2e}")
    save("fock", out)


def stage_quadrature():
    out = {}
    nq = P["fock"]["cutoff_quadrature_shift"]
    for name in P["points"]:
        a, m, ph = pt(name)
        s0, s0s = sigma_pair(a, m, ph)
        p0, _, _, _ = p_at(s0, s0s, nq)
        rows = []
        for vname, q in P["quadrature_variants"].items():
            s1, s1s = sigma_pair(a, m, ph, q)
            Fe = mp_fidelity(s0, s1)
            Fs = mp_fidelity(s0s, s1s)
            bound = float((mp.sqrt(max(1 - Fe, 0)) + mp.sqrt(max(1 - Fs, 0))) / 2)
            p1, _, _, _ = p_at(s1, s1s, nq)
            rows.append(dict(point=name, variant=vname, **q,
                             dsig_ent_maxabs=float(np.max(np.abs(s1 - s0))),
                             dsig_sep_maxabs=float(np.max(np.abs(s1s - s0s))),
                             dsig_ent_maxrel=float(np.max(np.abs(s1 - s0)) / np.max(np.abs(s0))),
                             dsig_sep_maxrel=float(np.max(np.abs(s1s - s0s)) / np.max(np.abs(s0s))),
                             one_minus_F_ent=float(1 - Fe), one_minus_F_sep=float(1 - Fs),
                             p_shift_rigorous_bound=bound,
                             p_shift_observed=p1 - p0, nmax=nq))
            print(f"  {name}/{vname}: |dsig|max={rows[-1]['dsig_ent_maxabs']:.1e} "
                  f"bound={bound:.2e} observed={p1-p0:.2e}")
        out[name] = dict(p_production=p0, rows=rows)
    save("quadrature", out)


def stage_stencil():
    out = {}
    h = P["stencil"]["steps"]
    nst = P["fock"]["cutoff_stencil"]
    for name in P["stencil"]["points"]:
        a0, m0, p0 = pt(name)
        pts, vals = [], []
        for u in itertools.product((-1, 0, 1), repeat=3):
            a, m, ph = a0 + u[0] * h["aL"], m0 + u[1] * h["mag"], wrap(p0 + u[2] * h["phase"])
            sig, sig_s = sigma_pair(a, m, ph)
            p, _, _, _ = p_at(sig, sig_s, nst)
            pts.append(u)
            vals.append(p)
        U = np.array(pts, float)
        y = np.array(vals)
        X = np.column_stack([np.ones(len(U)), U[:, 0], U[:, 1], U[:, 2],
                             U[:, 0] ** 2, U[:, 1] ** 2, U[:, 2] ** 2,
                             U[:, 0] * U[:, 1], U[:, 0] * U[:, 2], U[:, 1] * U[:, 2]])
        c, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ c
        g = c[1:4]
        H = np.array([[2 * c[4], c[7], c[8]], [c[7], 2 * c[5], c[9]],
                      [c[8], c[9], 2 * c[6]]])
        hev = np.linalg.eigvalsh(H)
        ustar = -np.linalg.solve(H, g)
        gap_model = float(-0.5 * g @ np.linalg.solve(H, g))
        a_s = a0 + ustar[0] * h["aL"]
        m_s = m0 + ustar[1] * h["mag"]
        ph_s = wrap(p0 + ustar[2] * h["phase"])
        sig, sig_s = sigma_pair(a_s, m_s, ph_s)
        p_star, _, _, _ = p_at(sig, sig_s, nst)
        p_center = vals[13]
        out[name] = dict(
            nmax=nst, steps=h,
            grid=[dict(u=list(map(int, u)), p=v) for u, v in zip(pts, vals)],
            coeffs=c.tolist(), resid_rms=float(np.sqrt(np.mean(resid ** 2))),
            resid_max=float(np.max(np.abs(resid))),
            gradient_scaled=g.tolist(), hessian_scaled=H.tolist(),
            hessian_eigenvalues=hev.tolist(),
            positive_definite=bool(hev[0] > 0),
            u_star=ustar.tolist(), model_gap=gap_model,
            x_star=dict(aL=a_s, mag=m_s, phase=ph_s),
            p_center=p_center, p_at_x_star=p_star,
            verified_gap=p_star - p_center,
            best_grid_point=dict(u=list(map(int, pts[int(np.argmin(vals))])),
                                 p=float(np.min(vals))))
        print(f"  {name}: Hessian eig {hev}, u*={np.round(ustar,3)}, "
              f"model gap {gap_model:.2e}, verified gap {p_star-p_center:.2e}, "
              f"fit resid max {np.max(np.abs(resid)):.1e}")
    save("stencil", out)


def stage_budget():
    fock = json.loads((RES / "fock.json").read_text())
    quad = json.loads((RES / "quadrature.json").read_text())
    stn = json.loads((RES / "stencil.json").read_text())
    inp = json.loads((RES / "inputs.json").read_text())
    ntop = max(P["fock"]["cutoffs_certify"])
    budget = {}
    for name in P["points"]:
        top = next(r for r in fock[name]["rows"] if r["nmax"] == ntop)
        qb = max(r["p_shift_rigorous_bound"] for r in quad[name]["rows"])
        qo = max(abs(r["p_shift_observed"]) for r in quad[name]["rows"])
        cons = abs(fock[name]["margin_check_top"]["diff"])
        budget[name] = dict(
            p=top["p"], nmax=ntop,
            truncation_certified=top["cert_p_halfwidth"],
            construction_margin_check=cons,
            quadrature_rigorous_vs_refined=qb,
            quadrature_observed_max=qo,
            total_conservative=top["cert_p_halfwidth"] + cons + qb,
            location_gap_model=stn.get(name, {}).get("model_gap"),
            location_gap_verified=stn.get(name, {}).get("verified_gap"))
    L1, SRC = budget["L1"], budget["SRC"]
    gain = SRC["p"] - L1["p"]
    err = L1["total_conservative"] + SRC["total_conservative"]
    verdict = ("L1 CERTIFIED BELOW SOURCE" if gain > err
               else "CERTIFICATION INCOMPLETE")
    summary = dict(budget=budget, gain_abs=gain, gain_rel=gain / SRC["p"],
                   combined_conservative_error=err,
                   p_L1_minus_5_over_64=L1["p"] - 5 / 64,
                   verdict=verdict)
    save("budget", summary)

    def write_csv(fname, rows):
        cols = list(rows[0].keys())
        with open(HERE / fname, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            for r in rows:
                w.writerow(r)
        n = sum(1 for _ in open(HERE / fname)) - 1
        assert n == len(rows), (fname, n, len(rows))
        print(f"[saved] {fname} ({n} rows)")

    write_csv("C_O2B2_FOCK.csv", [r for k in fock for r in fock[k]["rows"]])
    write_csv("C_O2B2_QUADRATURE.csv", [r for k in quad for r in quad[k]["rows"]])
    write_csv("C_O2B2_STENCIL.csv",
              [dict(point=k, u_aL=g["u"][0], u_mag=g["u"][1], u_phase=g["u"][2],
                    p=g["p"]) for k in stn for g in stn[k]["grid"]])
    write_csv("C_O2B2_INPUT_CHECKS.csv", inp["o2b2a_recompute"])
    print(json.dumps(summary, indent=1))
    print(f"\nVERDICT: {verdict}")


STAGES = dict(inputs=stage_inputs, fock=stage_fock, quadrature=stage_quadrature,
              stencil=stage_stencil, budget=stage_budget)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", nargs="*", default=list(STAGES))
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    for s in args.stage:
        if args.resume and s != "budget" and (RES / f"{s}.json").exists():
            print(f"[resume] {s} done; skipping")
            continue
        print(f"=== {s} ===")
        STAGES[s]()
    print(f"total {time.time()-t0:.0f}s")
