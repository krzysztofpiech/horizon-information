#!/usr/bin/env python3
"""Merge O2b1 task outputs into C_O2B1_ALL_RESULTS.csv and C_O2B1_RANKING.csv.

Usage: python3 merge_results.py [--indir results] [--outdir .]
`--indir` may contain the flat task_*.json files or unpacked GitHub Actions
artifact directories (searched recursively).

Ranking rules implemented exactly as in C_O2B1_DIRECT_D_RANKING.md:
  * rank the eight shortlist candidates by p_1000;
  * report the 600 -> 1000 drift (and 1000 -> 1400 where present);
  * tie group: candidates closer than the larger of their observed drifts;
  * comparison against SRC recomputed in the same implementation;
  * `provisionally beats source` only if the improvement exceeds the
    candidate drift, the source drift and the covariance cross-check
    discrepancy (the latter supplied via --xcheck-tol, default 0 = not yet
    available, which forces the conservative label `pending cross-check`);
  * unresolved labels for retained trace < 0.99999 at nmax=1000 or
    |p_1000 - p_600| > 2e-4.
No formulas, parameters or rules are modified here.
"""

import argparse
import csv
import json
from pathlib import Path

SHORTLIST = ["L1", "L2", "L3", "L4", "L5", "M1", "M2", "C24"]
CONTROLS = ["SRC", "S1A"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--indir", default="results")
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--xcheck-tol", type=float, default=0.0,
                    help="covariance cross-check discrepancy in p units "
                         "(from the independent-quadrature comparison)")
    args = ap.parse_args()

    recs = {}
    for f in sorted(Path(args.indir).rglob("task_*.json")):
        if f.name.endswith("_smoke.json"):
            continue
        r = json.loads(f.read_text())
        if r.get("status") == "ok":
            recs[(r["point_id"], r["nmax"])] = r

    all_rows = sorted(recs.values(), key=lambda r: (r["point_id"], r["nmax"]))
    if not all_rows:
        raise SystemExit("no completed task JSONs found")
    cols = list(all_rows[0].keys())
    with open(Path(args.outdir) / "C_O2B1_ALL_RESULTS.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in all_rows:
            w.writerow(r)
    n = sum(1 for _ in open(Path(args.outdir) / "C_O2B1_ALL_RESULTS.csv")) - 1
    assert n == len(all_rows), (n, len(all_rows))

    # ranking table
    def get(pid, nm):
        return recs.get((pid, nm))

    src = get("SRC", 1000)
    src_drift = (abs(src["p_N"] - get("SRC", 600)["p_N"])
                 if src and get("SRC", 600) else None)

    rows = []
    for pid in SHORTLIST + CONTROLS:
        r6, r10 = get(pid, 600), get(pid, 1000)
        r14 = get(pid, 1400)
        if not r10:
            rows.append(dict(point_id=pid, status="missing nmax=1000"))
            continue
        drift = abs(r10["p_N"] - r6["p_N"]) if r6 else None
        drift14 = abs(r14["p_N"] - r10["p_N"]) if r14 else ""
        unresolved = []
        if min(r10["trace_ent"], r10["trace_sep"]) < 0.99999:
            unresolved.append("retained trace < 0.99999 at nmax=1000")
        if drift is not None and drift > 2e-4:
            unresolved.append("|p_1000 - p_600| > 2e-4")
        row = dict(point_id=pid, p_600=(r6 or {}).get("p_N", ""),
                   p_1000=r10["p_N"], drift_600_1000=drift,
                   p_1400=(r14 or {}).get("p_N", ""),
                   drift_1000_1400=drift14,
                   trace_min_1000=min(r10["trace_ent"], r10["trace_sep"]),
                   gentle_1000=r10["gentle_bound"],
                   F=r10["F"], qcb_half=r10["qcb_half"],
                   status="unresolved: " + "; ".join(unresolved) if unresolved
                   else "resolved")
        if src and pid in SHORTLIST and not unresolved and src_drift is not None:
            gain = src["p_N"] - r10["p_N"]
            need = max(drift or 0.0, src_drift, args.xcheck_tol)
            if gain > need and args.xcheck_tol > 0:
                row["vs_source"] = f"provisionally beats source (gain {gain:.6f} > {need:.6f})"
            elif gain > need:
                row["vs_source"] = (f"gain {gain:.6f} exceeds both drifts; "
                                    "pending covariance cross-check")
            else:
                row["vs_source"] = f"does not resolve below source (gain {gain:.6f} <= {need:.6f})"
        else:
            row["vs_source"] = "" if pid in CONTROLS else "n/a"
        rows.append(row)

    # order shortlist rows by p_1000, controls last; tie groups
    sl = sorted([r for r in rows if r["point_id"] in SHORTLIST
                 and "p_1000" in r], key=lambda r: r["p_1000"])
    tie = 1
    for i, r in enumerate(sl):
        if i > 0:
            prev = sl[i - 1]
            gap = r["p_1000"] - prev["p_1000"]
            thr = max(r.get("drift_600_1000") or 0.0,
                      prev.get("drift_600_1000") or 0.0)
            if gap >= thr:
                tie += 1
        r["rank"] = i + 1
        r["tie_group"] = tie
    out = sl + [r for r in rows if r["point_id"] in CONTROLS]
    cols = ["rank", "tie_group", "point_id", "p_600", "p_1000",
            "drift_600_1000", "p_1400", "drift_1000_1400", "trace_min_1000",
            "gentle_1000", "F", "qcb_half", "vs_source", "status"]
    with open(Path(args.outdir) / "C_O2B1_RANKING.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in out:
            w.writerow(r)
    print(f"merged {len(all_rows)} task rows; ranking rows: {len(out)}")
    for r in sl:
        print(f"  #{r['rank']} (tie {r['tie_group']}) {r['point_id']}: "
              f"p_1000={r['p_1000']:.7f} [{r['status']}] {r['vs_source']}")


if __name__ == "__main__":
    main()
