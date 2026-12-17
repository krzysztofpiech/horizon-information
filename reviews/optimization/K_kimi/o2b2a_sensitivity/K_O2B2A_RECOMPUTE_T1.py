#!/usr/bin/env python3
"""Reviewer K, task T1: recompute O2b2a diagnostic columns without overwriting v01.

Run from the repository root with Python 3.11+:
    python reviews/optimization/K_kimi/o2b2a_sensitivity/K_O2B2A_RECOMPUTE_T1.py

The frozen core is read only. The sole data output is K_O2B2A_RESULTS_v02.csv
in this script's own reviewer directory.
"""

from __future__ import annotations

import csv
import hashlib
import sys
import time
from pathlib import Path

import numpy as np

OUTDIR = Path(__file__).resolve().parent
OPTIMIZATION_DIR = OUTDIR.parent.parent
CORE_PATH = OPTIMIZATION_DIR / "C_claude" / "o2b1_handoff" / "frozen_core_s1a.py"
EXPECTED_CORE_SHA256 = "31c926fccb800abfea0bc466315913aa3d65531226e17c18e995539598ce26ea"
sys.path.insert(0, str(CORE_PATH.parent))
import frozen_core_s1a as core  # noqa: E402

NMAX = 600
S_SQ = 3.0
TOLERANCE = 1e-9
COLUMNS = [
    "seed", "variation", "aL", "mag", "phase", "F", "qcb_half",
    "D_600", "p_600", "trace_ent", "trace_sep", "tail_bound_ent",
    "tail_bound_sep", "gentle_bound", "lam_min_ent", "lam_min_sep",
    "nu_ent", "nu_sep", "runtime_s",
]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    actual_hash = hashlib.sha256(CORE_PATH.read_bytes()).hexdigest()
    assert actual_hash == EXPECTED_CORE_SHA256, "Frozen core checksum mismatch"

    original = read_csv(OUTDIR / "K_O2B2A_RESULTS.csv")
    reference = read_csv(
        OPTIMIZATION_DIR / "C_claude" / "o2b2" / "C_O2B2_INPUT_CHECKS.csv"
    )
    assert len(original) == len(reference) == 14

    # Sector integrals depend only on aL. Reusing the identical arrays for
    # mag/phase neighbours avoids repeated quadrature without changing results.
    sectors: dict[float, dict[str, complex]] = {}
    recomputed: list[dict[str, object]] = []
    max_errors = {"F": 0.0, "qcb_half": 0.0, "nu_ent": 0.0, "p_600": 0.0}

    for old, ref in zip(original, reference, strict=True):
        started = time.perf_counter()
        assert (old["seed"], old["variation"]) == (ref["seed"], ref["variation"])
        a_l = float(old["aL"])
        mag = float(old["mag"])
        phase = float(old["phase"])
        if a_l not in sectors:
            sectors[a_l] = core.sector_integrals(
                a_l, nl=6000, nk=4000, kmax_fac=25.0, lspan=9.0
            )
        c_a = mag * np.exp(1j * phase)
        overlaps = core.overlaps_from_sectors(sectors[a_l], cA=c_a, cB=1.0)
        sigma_e, sigma_s = core.covariance_pair(*overlaps, S_SQ)

        eigenvalues_e = np.linalg.eigvalsh(sigma_e)
        eigenvalues_s = np.linalg.eigvalsh(sigma_s)
        fidelity = float(core.fidelity(sigma_e, sigma_s))
        qcb, _ = core.qcb(sigma_e, sigma_s)
        qcb_half = float(qcb / 2.0)
        nu_e = float(np.sqrt(np.linalg.det(sigma_e)))
        nu_s = float(np.sqrt(np.linalg.det(sigma_s)))

        rho_e = core.gaussian_rho_fock(sigma_e, NMAX)
        rho_s = core.gaussian_rho_fock(sigma_s, NMAX)
        trace_e = float(np.real(np.trace(rho_e)))
        trace_s = float(np.real(np.trace(rho_s)))
        distance = 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(rho_e - rho_s))))
        p_600 = 0.5 * (1.0 - distance)
        tail_e = float(core.tail_bound(sigma_e, NMAX))
        tail_s = float(core.tail_bound(sigma_s, NMAX))
        gentle = float(np.sqrt(tail_e) + np.sqrt(tail_s))

        lower = 0.5 * (1.0 - np.sqrt(1.0 - fidelity))
        upper = 0.5 * np.sqrt(fidelity)
        assert eigenvalues_e[0] > 0.0 and eigenvalues_s[0] > 0.0
        assert nu_e >= 1.0 - 1e-12 and nu_s >= 1.0 - 1e-12
        assert lower <= p_600 + 1e-12 <= upper + 1e-12

        row: dict[str, object] = {
            "seed": old["seed"], "variation": old["variation"],
            "aL": old["aL"], "mag": old["mag"], "phase": old["phase"],
            "F": fidelity, "qcb_half": qcb_half, "D_600": distance,
            "p_600": p_600, "trace_ent": trace_e, "trace_sep": trace_s,
            "tail_bound_ent": tail_e, "tail_bound_sep": tail_s,
            "gentle_bound": gentle,
            "lam_min_ent": float(eigenvalues_e[0]),
            "lam_min_sep": float(eigenvalues_s[0]),
            "nu_ent": nu_e, "nu_sep": nu_s,
            "runtime_s": round(time.perf_counter() - started, 3),
        }
        recomputed.append(row)

        for key, ref_key in (
            ("F", "F_recomputed"),
            ("qcb_half", "qcb_half_recomputed"),
            ("nu_ent", "nu_ent_recomputed"),
            ("p_600", "p600_recomputed"),
        ):
            error = abs(float(row[key]) - float(ref[ref_key]))
            max_errors[key] = max(max_errors[key], error)
            assert error <= TOLERANCE, (
                f"{old['seed']}/{old['variation']} {key}: {error:.3e} > {TOLERANCE:.1e}"
            )
        print(f"{old['seed']}/{old['variation']}: PASS", flush=True)

    output = OUTDIR / "K_O2B2A_RESULTS_v02.csv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(recomputed)

    print("Maximum absolute differences against C_O2B2_INPUT_CHECKS.csv:")
    for key, value in max_errors.items():
        print(f"  {key}: {value:.17g}")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
