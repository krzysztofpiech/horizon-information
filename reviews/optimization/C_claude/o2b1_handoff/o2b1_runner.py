#!/usr/bin/env python3
"""O2b1 single-task runner (portable, interruption-safe).

Executes ONE (point, nmax) task of the O2b1 moderate-cutoff direct-D ranking
(reviews/optimization/tasks/C_O2B1_DIRECT_D_RANKING.md) and writes one JSON
and one single-row CSV, atomically. Designed for GitHub Actions matrix jobs
or any sequential/parallel local execution; --resume skips completed tasks.

Physics: imports the FROZEN accepted Stage 1A implementation from
reviews/stage1a/C_claude/code/core.py (branch merge-base contains it) —
no formula, parameter or shortlist change is possible from this file.

Binding O2b1 rules enforced here (with hard assertions):
  * covariance recomputed from coordinates at production quadrature;
  * canonical phase representation checked against the intended coordinate;
  * Hermiticity, positive definiteness, det(sigma) >= 1 for both states;
  * projected UNNORMALIZED Fock matrices; retained traces recorded; NO
    renormalization anywhere;
  * D_N = 0.5 ||P rho_ent P - P rho_sep P||_1, p_N = (1 - D_N)/2;
  * Markov/generating-function tail bounds + gentle-measurement bound
    recorded as diagnostics;
  * Fuchs-van de Graaf interval (1-sqrt(1-F))/2 <= p <= sqrt(F)/2;
  * p_N <= Q/2 + tail allowance.

Usage:
  python3 o2b1_runner.py --point-id L1 --nmax 600 [--outdir results]
                         [--resume] [--smoke]
"""

import argparse
import hashlib
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
# frozen Stage 1A physics: prefer the in-repo package; fall back to the
# verbatim copy shipped with this handoff. Either way the SHA-256 must match
# the accepted Stage 1A file (branch ai/C-stage1a-claude-author-response-v01).
CORE_SHA256 = "31c926fccb800abfea0bc466315913aa3d65531226e17c18e995539598ce26ea"
_repo_core = REPO / "reviews/stage1a/C_claude/code/core.py"
CORE_PATH = _repo_core if _repo_core.exists() else HERE / "frozen_core_s1a.py"
POINTS = json.loads((HERE / "points.json").read_text())

TWO_PI = 2.0 * np.pi


def wrap(phi):
    return ((phi + np.pi) % TWO_PI) - np.pi


def load_core():
    if not CORE_PATH.exists():
        sys.exit(f"frozen Stage 1A core not found at {CORE_PATH}")
    got = hashlib.sha256(CORE_PATH.read_bytes()).hexdigest()
    if got != CORE_SHA256:
        sys.exit(f"frozen core SHA-256 mismatch at {CORE_PATH}: {got} != "
                 f"{CORE_SHA256} — refusing to run with modified physics")
    spec = importlib.util.spec_from_file_location("s1a_core", CORE_PATH)
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    core.NPAR = POINTS["model"]["N"]
    core.LAM = POINTS["model"]["Lambda"]
    return core


def atomic_write(path: Path, text: str):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


CSV_COLS = ["point_id", "nmax", "aL", "mag", "phase_canonical", "F", "p_lo_fvg",
            "p_hi_fvg", "qcb_half", "D_N", "p_N", "trace_ent", "trace_sep",
            "tail_bound_ent", "tail_bound_sep", "gentle_bound", "lam_min_ent",
            "lam_min_sep", "nu_ent", "nu_sep", "status", "runtime_s",
            "core_sha256", "numpy", "scipy"]


def run_task(point_id: str, nmax: int, outdir: Path, smoke: bool = False):
    t0 = time.time()
    core = load_core()
    import scipy
    pt = POINTS["points"][point_id]
    q = POINTS["quadrature_production"]
    s_sq = POINTS["model"]["s"]

    # canonical phase check (binding)
    ph = float(pt["phase"])
    assert abs(wrap(ph) - ph) < 1e-12, \
        f"intended phase {ph} is not canonical in [-pi, pi)"

    S = core.sector_integrals(pt["aL"], nl=q["nl"], nk=q["nk"],
                              kmax_fac=q["kmax_fac"], lspan=q["lspan"])
    o = core.overlaps_from_sectors(S, cA=pt["mag"] * np.exp(1j * ph), cB=1.0)
    sig, sig_s = core.covariance_pair(*o, s_sq)

    # covariance assertions (binding)
    for name, m in (("ent", sig), ("sep", sig_s)):
        assert np.allclose(m, m.T, atol=1e-12), f"sigma_{name} not symmetric"
        assert np.all(np.isreal(m)), f"sigma_{name} not real"
    lam_e = float(np.linalg.eigvalsh(sig)[0])
    lam_s = float(np.linalg.eigvalsh(sig_s)[0])
    assert lam_e > 0 and lam_s > 0, "covariance not positive definite"
    nu_e = float(np.sqrt(np.linalg.det(sig)))
    nu_s = float(np.sqrt(np.linalg.det(sig_s)))
    assert nu_e >= 1.0 - 1e-12 and nu_s >= 1.0 - 1e-12, "det(sigma) < 1"

    F = float(core.fidelity(sig, sig_s))
    p_lo = 0.5 * (1.0 - np.sqrt(1.0 - F))
    p_hi = 0.5 * np.sqrt(F)
    Q, _ = core.qcb(sig, sig_s)

    # Fock stage: projected, unnormalized; NO renormalization (binding)
    r1 = core.gaussian_rho_fock(sig, nmax)
    r2 = core.gaussian_rho_fock(sig_s, nmax)
    tr1 = float(np.real(np.trace(r1)))
    tr2 = float(np.real(np.trace(r2)))
    assert tr1 <= 1.0 + 1e-9 and tr2 <= 1.0 + 1e-9, "trace exceeds 1"
    ev = np.linalg.eigvalsh(r1 - r2)
    D_N = 0.5 * float(np.sum(np.abs(ev)))
    p_N = 0.5 * (1.0 - D_N)

    eps1 = float(core.tail_bound(sig, nmax))
    eps2 = float(core.tail_bound(sig_s, nmax))
    gentle = float(np.sqrt(eps1) + np.sqrt(eps2))

    # inequality diagnostics (binding): FvG on p_H; p_N vs Q/2 with allowance
    allow = gentle / 2.0 + 1e-12
    assert p_N <= Q / 2.0 + allow, \
        f"p_N={p_N} violates QCB/2={Q/2} beyond tail allowance {allow}"
    # D_N cannot exceed the FvG upper bound on D beyond the tail allowance
    assert D_N <= np.sqrt(1.0 - F) + gentle + 1e-12, "D_N violates FvG"

    core_sha = hashlib.sha256(CORE_PATH.read_bytes()).hexdigest()
    rec = dict(point_id=point_id, nmax=nmax, aL=pt["aL"], mag=pt["mag"],
               phase_canonical=ph, F=F, p_lo_fvg=float(p_lo),
               p_hi_fvg=float(p_hi), qcb_half=float(Q / 2), D_N=D_N, p_N=p_N,
               trace_ent=tr1, trace_sep=tr2, tail_bound_ent=eps1,
               tail_bound_sep=eps2, gentle_bound=gentle,
               lam_min_ent=lam_e, lam_min_sep=lam_s, nu_ent=nu_e, nu_sep=nu_s,
               status="ok", runtime_s=round(time.time() - t0, 1),
               core_sha256=core_sha, numpy=np.__version__,
               scipy=scipy.__version__)

    if smoke:
        exp = json.loads((HERE / "smoke_expected.json").read_text())
        checks = {
            "F": (F, exp["F"], 5e-6),
            "qcb_half": (Q / 2, exp["qcb_half"], 5e-6),
            "D_N": (D_N, exp["D_N"], 1e-6),
            "trace_ent": (tr1, exp["trace_ent"], 1e-6),
        }
        for k, (got, want, tol) in checks.items():
            assert abs(got - want) <= tol, \
                f"smoke check {k}: got {got}, expected {want} +- {tol}"
        rec["status"] = "smoke_ok"
        print("SMOKE TEST PASSED:",
              {k: f"{v[0]:.8f}" for k, v in checks.items()})

    outdir.mkdir(parents=True, exist_ok=True)
    stem = f"task_{point_id}_n{nmax}" + ("_smoke" if smoke else "")
    atomic_write(outdir / f"{stem}.json", json.dumps(rec, indent=1))
    import io, csv as _csv
    buf = io.StringIO()
    w = _csv.DictWriter(buf, fieldnames=CSV_COLS)
    w.writeheader()
    w.writerow(rec)
    atomic_write(outdir / f"{stem}.csv", buf.getvalue())
    print(f"[done] {stem}: p_N={p_N:.7f} D_N={D_N:.7f} F={F:.7f} "
          f"traces=({tr1:.10f},{tr2:.10f}) gentle={gentle:.2e} "
          f"({rec['runtime_s']}s)")
    return rec


def is_complete(outdir: Path, point_id: str, nmax: int) -> bool:
    f = outdir / f"task_{point_id}_n{nmax}.json"
    if not f.exists():
        return False
    try:
        rec = json.loads(f.read_text())
        return rec.get("status") == "ok" and all(k in rec for k in CSV_COLS)
    except Exception:
        return False


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--point-id", required=False,
                    choices=sorted(POINTS["points"]))
    ap.add_argument("--nmax", type=int, required=False)
    ap.add_argument("--outdir", default=str(HERE / "results"))
    ap.add_argument("--resume", action="store_true",
                    help="skip if a valid completed JSON already exists")
    ap.add_argument("--smoke", action="store_true",
                    help="run the pinned smoke test (SRC, nmax=100)")
    args = ap.parse_args()
    outdir = Path(args.outdir)

    if args.smoke:
        sm = POINTS["smoke"]
        run_task(sm["point"], sm["nmax"], outdir, smoke=True)
        sys.exit(0)

    if not args.point_id or not args.nmax:
        ap.error("--point-id and --nmax are required (or use --smoke)")
    if args.nmax > 1400:
        sys.exit("nmax > 1400 is out of O2b1 scope (O2b2 territory)")
    if args.resume and is_complete(outdir, args.point_id, args.nmax):
        print(f"[resume] task_{args.point_id}_n{args.nmax} already complete; "
              "skipping")
        sys.exit(0)
    run_task(args.point_id, args.nmax, outdir)
