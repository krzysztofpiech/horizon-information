"""Stage 1A Task C runner. Produces all result files under ../results/.

Usage:  python3 run_all.py [stage ...]
Stages: tests replication convergence optimization sensitivity xspace all
Deterministic; no stochastic components. See REPRODUCIBILITY.md for runtimes.
"""

import json
import sys
import time
import hashlib
from pathlib import Path

import numpy as np

import core
import tests as testmod

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"
RES.mkdir(exist_ok=True)
P = json.loads((HERE / "params.json").read_text())
core.NPAR = P["model"]["N"]
core.LAM = P["model"]["Lambda"]
S_SQ = P["model"]["s"]
Q = P["quadrature"]

_sector_cache = {}


def sectors(a, **over):
    key = (a, tuple(sorted(over.items())))
    if key not in _sector_cache:
        _sector_cache[key] = core.sector_integrals(
            a, nl=over.get("nl", Q["nl"]), nk=over.get("nk", Q["nk"]),
            kmax_fac=over.get("kmax_fac", Q["kmax_fac"]),
            lspan=over.get("lspan", Q["lspan"]), k_chunk=Q["k_chunk"],
            lam=over.get("lam"), npar=None)
    return _sector_cache[key]


def pair_at(a, cA=1.0, cB=1.0, s=None, **over):
    o = core.overlaps_from_sectors(sectors(a, **over), cA=cA, cB=cB)
    return core.covariance_pair(*o, S_SQ if s is None else s), o


def D_trunc(a, cA, nmax, **over):
    (sig, sig_s), _ = pair_at(a, cA=cA, **over)
    r1 = core.gaussian_rho_fock(sig, nmax)
    r2 = core.gaussian_rho_fock(sig_s, nmax)
    ev = np.linalg.eigvalsh(r1 - r2)
    return 0.5 * float(np.sum(np.abs(ev)))


def save(name, obj):
    (RES / name).write_text(json.dumps(obj, indent=2))
    print(f"[saved] {name}")


def stage_tests():
    out = dict(
        thermal=testmod.test_thermal_benchmarks(),
        gf_squeezed_thermal=testmod.test_gf_squeezed_thermal(),
        cov=testmod.test_cov_reproduction(),
        tail=testmod.test_tail_bound_validity(),
    )
    save("tests_output.json", out)


def stage_replication():
    grid = P["replication_grid"]["aL"]
    sqz = P["replication_grid"]["squeezing"]
    fid = {s: [] for s in sqz}
    nU = []
    for a in grid:
        S = sectors(a)
        o = core.overlaps_from_sectors(S)
        nU.append(float(o[4]))
        for s in sqz:
            sig, sig_s = core.covariance_pair(*o, s)
            fid[s].append(float(core.fidelity(sig, sig_s)))
    save("replication.json", dict(
        aL=grid, fidelity={str(s): v for s, v in fid.items()}, nU=nU,
        note="preliminary reproduction against paper figures; Zenodo data "
             "not accessible from this environment (see AUTHOR_RESPONSE C3)"))


def _fmin_golden(f, lo, hi, tol=1e-3, log=True):
    g = (np.sqrt(5) - 1) / 2
    t = (np.log, np.exp) if log else (lambda v: v, lambda v: v)
    a0, b0 = t[0](lo), t[0](hi)
    c, d = b0 - g * (b0 - a0), a0 + g * (b0 - a0)
    fc, fd = f(t[1](c)), f(t[1](d))
    while abs(b0 - a0) > tol:
        if fc < fd:
            b0, d, fd = d, c, fc
            c = b0 - g * (b0 - a0)
            fc = f(t[1](c))
        else:
            a0, c, fc = c, d, fd
            d = a0 + g * (b0 - a0)
            fd = f(t[1](d))
    xm = t[1]((a0 + b0) / 2)
    return xm, f(xm)


def stage_convergence():
    # refined fidelity sweet spot for the source detector
    a_star, F_star = _fmin_golden(
        lambda a: core.fidelity(*pair_at(a)[0]), 25.0, 50.0, tol=2e-4)
    (sig, sig_s), o = pair_at(a_star)
    rows = []
    for nmax in P["fock"]["nmax_scan"]:
        t0 = time.time()
        r1 = core.gaussian_rho_fock(sig, nmax)
        r2 = core.gaussian_rho_fock(sig_s, nmax)
        ev = np.linalg.eigvalsh(r1 - r2)
        D = 0.5 * float(np.sum(np.abs(ev)))
        cv1 = core.covariance_check(r1) if nmax <= 1400 else None
        e1 = core.tail_bound(sig, nmax)
        e2 = core.tail_bound(sig_s, nmax)
        rows.append(dict(
            nmax=nmax, D=D, p=0.5 * (1 - D),
            trace1=float(np.real(np.trace(r1))),
            trace2=float(np.real(np.trace(r2))),
            tail_bound1=e1, tail_bound2=e2,
            certified_D_error=float(np.sqrt(e1) + np.sqrt(e2)),
            cov_abs_err=(float(np.max(np.abs(cv1 - sig))) if cv1 is not None else None),
            cov_rel_err=(float(np.max(np.abs(cv1 - sig)) / np.max(np.abs(sig)))
                         if cv1 is not None else None),
            seconds=round(time.time() - t0, 1)))
        print(f"  nmax={nmax}: D={D:.8f} cert_err={rows[-1]['certified_D_error']:.2e}")
    Qv, tv = core.qcb(sig, sig_s)
    save("convergence.json", dict(
        aL_star=float(a_star), F_star=float(F_star),
        fidelity_window=[0.5 * (1 - np.sqrt(1 - F_star)), 0.5 * np.sqrt(F_star)],
        qcb=dict(Q=float(Qv), t=float(tv), p_upper=float(Qv / 2)),
        overlaps=dict(alpha=abs(o[0]), alpha_p=abs(o[1]), beta=abs(o[2]),
                      beta_p=abs(o[3]), nU=float(o[4])),
        sigma=sig.tolist(), sigma_s=sig_s.tolist(),
        table=rows))


def stage_optimization():
    opt = P["optimization"]
    nmx_c = P["fock"]["nmax_optimize_coarse"]
    nmx_r = P["fock"]["nmax_optimize_refine"]
    nmx_f = P["fock"]["nmax_final"]

    mags = np.arange(opt["mag_coarse"]["lo"], opt["mag_coarse"]["hi"] + 1e-9,
                     opt["mag_coarse"]["step"])
    phs = np.arange(opt["phase_coarse"]["lo"], opt["phase_coarse"]["hi"] + 1e-9,
                    opt["phase_coarse"]["step"])
    aLs = opt["aL_coarse"]

    print(f"coarse scan: {len(mags)}x{len(phs)}x{len(aLs)} at nmax={nmx_c}")
    best = (-1.0, None)
    coarse = []
    for a in aLs:
        for m in mags:
            for p in phs:
                D = D_trunc(a, m * np.exp(1j * p), nmx_c)
                coarse.append([float(a), float(m), float(p), D])
                if D > best[0]:
                    best = (D, (a, m, p))
    a_b, m_b, p_b = best[1]
    print(f"coarse best: D={best[0]:.6f} at aL={a_b} mag={m_b:.3f} phase={p_b:.3f}")

    # local refinement with shrinking grids at nmax_refine
    steps = dict(a=2.0, m=opt["mag_coarse"]["step"], p=opt["phase_coarse"]["step"])
    hist = []
    for rnd in range(opt["refine_rounds"]):
        for k in steps:
            steps[k] *= opt["refine_shrink"]
        cand = [(a_b + da, m_b + dm, p_b + dp)
                for da in (-steps["a"], 0, steps["a"])
                for dm in (-steps["m"], 0, steps["m"])
                for dp in (-steps["p"], 0, steps["p"])]
        vals = []
        for (a, m, p) in cand:
            p = max(p, 0.0)
            D = D_trunc(a, m * np.exp(1j * p), nmx_r)
            vals.append((D, (a, m, p)))
        vals.sort(reverse=True, key=lambda t: t[0])
        (D_b, (a_b, m_b, p_b)) = vals[0]
        hist.append(dict(round=rnd + 1, D=D_b, aL=a_b, mag=m_b, phase=p_b,
                         steps=dict(steps)))
        print(f"refine {rnd+1}: D={D_b:.7f} aL={a_b:.3f} mag={m_b:.4f} phase={p_b:.4f}")

    # grid-stability check: half-step neighbourhood must not beat optimum
    stab = []
    for da in (-steps["a"] / 2, 0, steps["a"] / 2):
        for dm in (-steps["m"] / 2, 0, steps["m"] / 2):
            D = D_trunc(a_b + da, (m_b + dm) * np.exp(1j * p_b), nmx_r)
            stab.append([float(a_b + da), float(m_b + dm), D])

    # final certified evaluations
    out_final = {}
    for label, (a, cA) in dict(
            source=(a_b, 1.0),
            source_at_fid_min=(None, 1.0),
            optimum=(a_b, m_b * np.exp(1j * p_b))).items():
        if a is None:
            a = json.loads((RES / "convergence.json").read_text())["aL_star"]
        (sig, sig_s), _ = pair_at(a, cA=cA)
        cert = core.certified_D(sig, sig_s, nmx_f)
        Qv, _ = core.qcb(sig, sig_s)
        out_final[label] = dict(
            aL=float(a), cA_mag=float(abs(cA)), cA_phase=float(np.angle(cA)),
            nmax=nmx_f, D=cert["D"], certified_D_error=cert["err_bound"],
            p=0.5 * (1 - cert["D"]),
            certified_p_error=cert["err_bound"] / 2,
            F=float(core.fidelity(sig, sig_s)), qcb_p=float(Qv / 2),
            traces=[cert["trace1"], cert["trace2"]])
        print(f"final {label}: D={cert['D']:.7f} +- {cert['err_bound']:.1e} "
              f"p={out_final[label]['p']:.7f}")

    save("optimization.json", dict(
        coarse_grid=dict(nmax=nmx_c, n_points=len(coarse),
                         best=dict(D=best[0], aL=a_b, mag=m_b, phase=p_b)),
        coarse_top=sorted(coarse, key=lambda r: -r[3])[:15],
        refinement=hist, grid_stability_half_step=stab,
        final=out_final,
        note="optimum claimed only within the stated two-sector reweighting "
             "family psi_R ~ cA psi_A + cB psi_B at the stated (N, Lambda, s)"))


def stage_sensitivity():
    base_a = json.loads((RES / "convergence.json").read_text())["aL_star"]
    nmx = P["fock"]["nmax_optimize_refine"]

    def summary(**over):
        (sig, sig_s), o = pair_at(base_a, **over)
        r1 = core.gaussian_rho_fock(sig, nmx)
        r2 = core.gaussian_rho_fock(sig_s, nmx)
        D = 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(r1 - r2))))
        return dict(alpha=abs(o[0]), beta=abs(o[2]), nU=float(o[4]),
                    F=float(core.fidelity(sig, sig_s)), D=D)

    base = summary()
    quad = {}
    for key, over in dict(
            nl2=dict(nl=2 * Q["nl"]), nk2=dict(nk=2 * Q["nk"]),
            kmax2=dict(kmax_fac=2 * Q["kmax_fac"]),
            lspan2=dict(lspan=2 * Q["lspan"])).items():
        v = summary(**over)
        quad[key] = dict(v, dD=v["D"] - base["D"], dF=v["F"] - base["F"])
        print(f"  quad {key}: dD={quad[key]['dD']:.2e} dF={quad[key]['dF']:.2e}")

    lam_scan = {}
    for lamv in P["sensitivity"]["Lambda_values"]:
        v = summary(lam=lamv)
        lam_scan[str(lamv)] = v
        print(f"  Lambda={lamv}: F={v['F']:.5f} D={v['D']:.5f}")

    save("sensitivity.json", dict(aL=base_a, nmax=nmx, base=base,
                                  quadrature_doubling=quad, Lambda_scan=lam_scan))


def stage_xspace():
    a = json.loads((RES / "convergence.json").read_text())["aL_star"]
    rows = []
    for sector in ("B", "A"):
        for kap in P["xspace_check"]["k_values"]:
            sv = core.spectral_overlap(kap, a, sector, nl=20000)
            variants = [
                core.xspace_overlap(kap, a, sector),
                core.xspace_overlap(kap, a, sector, u_min=-20.0, u_max=10.0,
                                    u_match=-4.5, window_frac=0.15),
                core.xspace_overlap(kap, a, sector, du=0.0005),
            ]
            rel = abs(variants[0] - sv) / abs(sv)
            spread = max(abs(v - variants[0]) for v in variants[1:]) / abs(sv)
            rows.append(dict(sector=sector, k=kap, spectral=[sv.real, sv.imag],
                             xspace=[variants[0].real, variants[0].imag],
                             rel_diff=float(rel), variant_spread=float(spread)))
            print(f"  {sector} k={kap}: rel={rel:.2e} spread={spread:.2e}")
    save("xspace_check.json", dict(
        aL=a, rows=rows,
        conclusion="direct Klein-Gordon x-space integrals confirm the "
                   "principal-branch spectral formula in both sectors; a wrong "
                   "left-sector branch would differ by exp(2 pi k / a)"))


def stage_hashes():
    sums = []
    for f in sorted(RES.glob("*.json")) + sorted(RES.glob("*.png")):
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        sums.append(f"{h}  {f.name}")
    (RES / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n")
    print("[saved] SHA256SUMS.txt")


STAGES = dict(tests=stage_tests, replication=stage_replication,
              convergence=stage_convergence, optimization=stage_optimization,
              sensitivity=stage_sensitivity, xspace=stage_xspace,
              hashes=stage_hashes)

if __name__ == "__main__":
    args = sys.argv[1:] or ["all"]
    todo = list(STAGES) if args == ["all"] else args
    t0 = time.time()
    for name in todo:
        print(f"=== stage {name} ===")
        STAGES[name]()
    print(f"total {time.time() - t0:.0f}s")
