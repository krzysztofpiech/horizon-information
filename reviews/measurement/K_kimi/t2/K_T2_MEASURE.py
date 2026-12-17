#!/usr/bin/env python3
"""Reviewer K, producer task T2: homodyne and heterodyne discrimination.

Inputs are the independently replicated E/S covariance matrices in
reviews/optimization/X_codex/o2b3/X_O2B3_BLIND.json. No producer or verifier
measurement code is used. The script writes K_T2_RESULTS.csv only in its own
reviewer directory.

Usage from a repository checkout:
    python reviews/measurement/K_kimi/t2/K_T2_MEASURE.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
from pathlib import Path

import mpmath as mp
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import erf, erfc

OUTDIR = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
INPUT = ROOT / "reviews" / "optimization" / "X_codex" / "o2b3" / "X_O2B3_BLIND.json"
EXPECTED_INPUT_SHA256 = "513583b0f5838fd72d4a745fc2b19f2d1530643fd151e54390be5824a54ec449"
P_H = {"SRC": 0.1010054646, "L1": 0.0781250049}
COORDINATES = {
    "SRC": (38.7005, 1.0, 0.0),
    "L1": (4.7890625, 1.8140625, 2.638219114160645),
}


def homodyne_error(theta: float, sigma_e: np.ndarray, sigma_s: np.ndarray) -> float:
    """Exact equal-prior Bayes error for the two outcome Gaussians."""
    c, s = math.cos(theta), math.sin(theta)
    n = np.array([c, s])
    v_e = float(n @ sigma_e @ n / 2.0)
    v_s = float(n @ sigma_s @ n / 2.0)
    if abs(v_e - v_s) <= 2e-15 * max(v_e, v_s):
        return 0.5
    v_lo, v_hi = sorted((v_e, v_s))
    # Symmetric likelihood-ratio threshold t, with t**2 = threshold_squared.
    threshold_squared = v_lo * v_hi * math.log(v_hi / v_lo) / (v_hi - v_lo)
    z_lo = math.sqrt(threshold_squared / (2.0 * v_lo))
    z_hi = math.sqrt(threshold_squared / (2.0 * v_hi))
    return float(0.5 * (erfc(z_lo) + erf(z_hi)))


def optimal_homodyne(sigma_e: np.ndarray, sigma_s: np.ndarray) -> dict[str, float]:
    """Periodic dense scan plus refinement of every coarse local minimum."""
    grid_size = 4096
    grid = np.arange(grid_size, dtype=float) * (math.pi / grid_size)
    values = np.array([homodyne_error(float(t), sigma_e, sigma_s) for t in grid])
    candidates: list[tuple[float, float]] = []
    for i in range(grid_size):
        if values[i] <= values[i - 1] and values[i] <= values[(i + 1) % grid_size]:
            left = float(grid[(i - 1) % grid_size])
            right = float(grid[(i + 1) % grid_size])
            centre = float(grid[i])
            if i == 0:
                left, right = -math.pi / grid_size, math.pi / grid_size
            # A bounded local search is valid because the coarse cell brackets
            # one local minimum; modulo pi makes the i=0 cell equivalent.
            result = minimize_scalar(
                lambda t: homodyne_error(float(t), sigma_e, sigma_s),
                bounds=(left, right), method="bounded",
                options={"xatol": 1e-14, "maxiter": 500},
            )
            theta = float(result.x % math.pi)
            candidates.append((homodyne_error(theta, sigma_e, sigma_s), theta))
            candidates.append((float(values[i]), centre))
    if not candidates:  # Constant/flat limiting case.
        candidates = [(0.5, 0.0)]
    p_star, theta_star = min(candidates)

    c, s = math.cos(theta_star), math.sin(theta_star)
    n = np.array([c, s])
    v_e = float(n @ sigma_e @ n / 2.0)
    v_s = float(n @ sigma_s @ n / 2.0)
    v_lo, v_hi = sorted((v_e, v_s))
    if abs(v_e - v_s) <= 2e-15 * max(v_e, v_s):
        threshold = math.nan
    else:
        threshold = math.sqrt(v_lo * v_hi * math.log(v_hi / v_lo) / (v_hi - v_lo))

    # Independent quadrature check of the total-variation expression at theta*.
    if math.isfinite(threshold):
        sqrt_2pi = math.sqrt(2.0 * math.pi)
        def density(x: float, variance: float) -> float:
            return math.exp(-x * x / (2.0 * variance)) / math.sqrt(variance) / sqrt_2pi
        def integrand(x: float) -> float:
            return abs(density(x, v_e) - density(x, v_s))
        points = [-threshold, 0.0, threshold]
        half_l1 = 0.0
        for left, right in zip(points[:-1], points[1:], strict=True):
            half_l1 += quad(integrand, left, right, epsabs=2e-13, epsrel=2e-13)[0]
        tail = quad(integrand, -np.inf, -threshold, epsabs=2e-13, epsrel=2e-13)[0]
        tail += quad(integrand, threshold, np.inf, epsabs=2e-13, epsrel=2e-13)[0]
        # quad returns the L1 distance; TV is one half of L1.
        p_quadrature = 0.5 - 0.25 * (half_l1 + tail)
    else:
        p_quadrature = 0.5
    assert abs(p_quadrature - p_star) < 2e-11
    return {
        "theta": theta_star, "p": p_star, "v_e": v_e, "v_s": v_s,
        "threshold": threshold, "quadrature_delta": abs(p_quadrature - p_star),
    }


def _mp_matrix(matrix: np.ndarray) -> mp.matrix:
    return mp.matrix([[mp.mpf(repr(float(x))) for x in row] for row in matrix])


def heterodyne_angular(sigma_e: np.ndarray, sigma_s: np.ndarray, dps: int) -> dict[str, object]:
    """High-precision angular TV integral with exact radial integration.

    A=(sigma_e+I)/2 and B=(sigma_s+I)/2. In polar coordinates, for unit u,
    q_A=u^T A^-1 u and q_B=u^T B^-1 u. On each ray the Gaussian radial
    integrals are elementary. Conic roots split every quadrature interval.
    """
    old_dps = mp.mp.dps
    mp.mp.dps = dps
    try:
        a = (_mp_matrix(sigma_e) + mp.eye(2)) / 2
        b = (_mp_matrix(sigma_s) + mp.eye(2)) / 2
        inv_a, inv_b = mp.inverse(a), mp.inverse(b)
        det_a, det_b = mp.det(a), mp.det(b)
        ell = mp.log(det_a / det_b)
        norm_a = 1 / (2 * mp.pi * mp.sqrt(det_a))
        norm_b = 1 / (2 * mp.pi * mp.sqrt(det_b))

        def q_values(theta: mp.mpf) -> tuple[mp.mpf, mp.mpf]:
            co, si = mp.cos(theta), mp.sin(theta)
            qa = inv_a[0, 0] * co**2 + 2 * inv_a[0, 1] * co * si + inv_a[1, 1] * si**2
            qb = inv_b[0, 0] * co**2 + 2 * inv_b[0, 1] * co * si + inv_b[1, 1] * si**2
            return qa, qb

        def m_double(theta: float) -> float:
            co, si = math.cos(theta), math.sin(theta)
            ia = np.linalg.inv((sigma_e + np.eye(2)) / 2.0)
            ib = np.linalg.inv((sigma_s + np.eye(2)) / 2.0)
            qa = ia[0, 0] * co**2 + 2 * ia[0, 1] * co * si + ia[1, 1] * si**2
            qb = ib[0, 0] * co**2 + 2 * ib[0, 1] * co * si + ib[1, 1] * si**2
            return qb - qa

        scan_size = 1024
        scan = np.arange(scan_size + 1) * (math.pi / scan_size)
        scan_values = [m_double(float(t)) for t in scan]
        roots: list[mp.mpf] = []
        for i in range(scan_size):
            y0, y1 = scan_values[i], scan_values[i + 1]
            if y0 == 0.0 or y0 * y1 < 0.0:
                guess = mp.mpf(repr(float((scan[i] + scan[i + 1]) / 2)))
                root = mp.findroot(lambda t: q_values(t)[1] - q_values(t)[0], guess)
                root = root % mp.pi
                if mp.mpf("1e-12") < root < mp.pi - mp.mpf("1e-12"):
                    if all(abs(root - old) > mp.mpf("1e-10") for old in roots):
                        roots.append(root)
        roots.sort()
        intervals = [mp.mpf(0), *roots, mp.pi]

        def ray_contribution(theta: mp.mpf) -> mp.mpf:
            qa, qb = q_values(theta)
            m = qb - qa
            ca, cb = norm_a / qa, norm_b / qb
            if m > 0:
                if ell < 0:
                    return ca - cb
                r2 = ell / m
                return ca * mp.exp(-qa * r2 / 2) - cb * mp.exp(-qb * r2 / 2)
            if m < 0 and ell < 0:
                r2 = ell / m
                return ca * (1 - mp.exp(-qa * r2 / 2)) - cb * (1 - mp.exp(-qb * r2 / 2))
            if m == 0 and ell < 0:
                return ca - cb
            return mp.mpf(0)

        # p_A and p_B are pi-periodic, hence the factor two on [0, pi].
        tv = 2 * mp.quad(ray_contribution, intervals, maxdegree=14)
        p_error = (1 - tv) / 2
        # Normalization of each full polar Gaussian is a sensitive identity check.
        norm_check_a = 2 * mp.quad(lambda t: norm_a / q_values(t)[0], intervals, maxdegree=12)
        norm_check_b = 2 * mp.quad(lambda t: norm_b / q_values(t)[1], intervals, maxdegree=12)
        assert abs(norm_check_a - 1) < mp.mpf("1e-35")
        assert abs(norm_check_b - 1) < mp.mpf("1e-35")
        return {
            "tv": tv, "p": p_error, "ell": ell, "roots": roots,
            "normalization_delta": max(abs(norm_check_a - 1), abs(norm_check_b - 1)),
        }
    finally:
        mp.mp.dps = old_dps


def fidelity(sigma_e: np.ndarray, sigma_s: np.ndarray) -> float:
    delta = (np.linalg.det(sigma_e) - 1.0) * (np.linalg.det(sigma_s) - 1.0)
    return float(2.0 / (np.sqrt(np.linalg.det(sigma_e + sigma_s) + delta) - np.sqrt(delta)))


def main() -> None:
    input_bytes = INPUT.read_bytes()
    input_sha = hashlib.sha256(input_bytes).hexdigest()
    assert input_sha == EXPECTED_INPUT_SHA256, "Input covariance file checksum mismatch"
    source = json.loads(input_bytes)
    rows: list[dict[str, object]] = []

    for point in ("SRC", "L1"):
        sigma_e = np.asarray(source[point]["E"], dtype=float)
        sigma_s = np.asarray(source[point]["S"], dtype=float)
        assert np.all(np.linalg.eigvalsh(sigma_e) > 0)
        assert np.all(np.linalg.eigvalsh(sigma_s) > 0)
        f = fidelity(sigma_e, sigma_s)
        assert abs(f - float(source[point]["F"])) < 1e-12
        f_lower = 0.5 * (1.0 - math.sqrt(1.0 - f))
        f_upper = 0.5 * math.sqrt(f)

        hom = optimal_homodyne(sigma_e, sigma_s)
        het_50 = heterodyne_angular(sigma_e, sigma_s, 50)
        het_70 = heterodyne_angular(sigma_e, sigma_s, 70)
        het_delta = abs(het_50["p"] - het_70["p"])
        assert het_delta < mp.mpf("1e-12")
        assert hom["p"] + 1e-12 >= P_H[point], "Fatal: homodyne below Helstrom"
        assert het_70["p"] + mp.mpf("1e-20") >= mp.mpf(repr(P_H[point])), "Fatal: heterodyne below Helstrom"

        a_l, mag, phase = COORDINATES[point]
        rows.append({
            "point": point, "aL": a_l, "mag": mag, "phase": phase,
            "p_H": P_H[point], "F": f, "FvG_lower": f_lower, "FvG_upper": f_upper,
            "qcb_half": source[point]["Q_half"],
            "theta_hom_star_rad": hom["theta"], "p_hom_star": hom["p"],
            "v_E_at_theta_star": hom["v_e"], "v_S_at_theta_star": hom["v_s"],
            "hom_LR_threshold": hom["threshold"],
            "p_het": mp.nstr(het_70["p"], 30),
            "hom_minus_p_H": hom["p"] - P_H[point],
            "het_minus_p_H": float(het_70["p"] - mp.mpf(repr(P_H[point]))),
            "hom_quadrature_delta": hom["quadrature_delta"],
            "het_precision_delta": mp.nstr(het_delta, 10),
            "het_conic_root_count": len(het_70["roots"]),
        })
        print(
            f"{point}: theta*={hom['theta']:.15f}, p_hom={hom['p']:.15f}, "
            f"p_het={mp.nstr(het_70['p'], 20)}, "
            f"hom_check={hom['quadrature_delta']:.3e}, "
            f"het_50_vs_70={mp.nstr(het_delta, 3)}",
            flush=True,
        )

    src, l1 = rows
    print(f"Homodyne absolute reduction SRC-L1: {float(src['p_hom_star']) - float(l1['p_hom_star']):.15f}")
    print(f"Heterodyne absolute reduction SRC-L1: {float(src['p_het']) - float(l1['p_het']):.15f}")
    print(f"Input SHA-256: {input_sha}")
    print(f"Python: {platform.python_version()}; NumPy: {np.__version__}; SciPy: {scipy.__version__}; mpmath: {mp.__version__}")

    columns = list(rows[0])
    output = OUTDIR / "K_T2_RESULTS.csv"
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
