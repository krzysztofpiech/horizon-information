#!/usr/bin/env python3
"""
Task T3 — Robustness Study in (N, Lambda, s)
Reviewer ID: G (Producer)
Date: 2026-12-17

Independent implementation of:
  1. Rindler-Minkowski wave-packet overlap integrals on a geometric k-grid
     (log-space Gamma evaluation, principal branch in left sector, exact
     Bose-Einstein thermal factor for n_U).
  2. Source working-point search (equal weights c_A = c_B = 1, aL minimizing
     squared-overlap Gaussian fidelity F, Eq. 15 of arXiv:2512.24424v2).
  3. Covariance-level two-sector screen over aL in [2, 60], mag in [0.5, 2.6],
     and periodic phase in [-pi, pi) with canonical phase wrapping (never
     clipped), ranking by both squared-overlap fidelity F and Pirandola-Lloyd
     Gaussian QCB, followed by wrapped local refinement and 1D boundary checks.
  4. Exact-projection truncated-Fock Helstrom error p_H via unconditionally
     stable lower-triangle Bargmann-kernel recurrence with parity-block
     diagonalization, validated against padded matrix-exponential construction
     and covariance reconstruction, with generating-function Markov tail bounds
     and gentle-measurement truncation certificates.
  5. 2x quadrature & UV-range refinement cross-check with 50-digit mpmath
     Fuchs-van de Graaf error propagation bounds.

Units: c = L = 1. Covariance convention: sigma_vac = I_2. Equal priors.
Terminology rule: every selected point is designated strictly as the
"best screened candidate" or "best located candidate" (never a global extremum).
"""

import csv
import gc
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import expm
from scipy.optimize import minimize, minimize_scalar
from scipy.special import loggamma

# NumPy 1.x / 2.x trapezoidal compatibility
_TRAPZ = getattr(np, "trapezoid", np.trapz)

HERE = Path(__file__).resolve().parent
PARAMS_PATH = HERE / "G_T3_PARAMS.json"


# ============================================================================
# 1. Phase Wrapping & Circular Geometry (no phase clipping anywhere)
# ============================================================================

def wrap_phase(phi):
    """Wrap angle(s) canonically into [-pi, pi)."""
    return ((phi + np.pi) % (2.0 * np.pi)) - np.pi


def circular_phase_diff(phi1, phi2):
    """Shortest signed angular distance wrap(phi1 - phi2) in [-pi, pi)."""
    return float(wrap_phase(phi1 - phi2))


def normalized_basin_distance(p1, p2):
    """Dimensionless distance between two (aL, mag, phase) candidates."""
    da = (p1[0] - p2[0]) / 0.5
    dm = (p1[1] - p2[1]) / 0.05
    dp = circular_phase_diff(p1[2], p2[2]) / 0.1
    return math.sqrt(da * da + dm * dm + dp * dp)


# ============================================================================
# 2. Independent Physics Core: Overlaps, Covariances, Fidelity, Gaussian QCB
# ============================================================================

def g_packet(l, x0, sign, npar):
    """Minkowski positive-frequency wave packet amplitude (paper Eq. 29)."""
    al = np.abs(l)
    amp = (npar + al) / (2.0 * np.sqrt(al * npar * np.sqrt(2.0 * np.pi)))
    return amp * np.exp(-((l - sign * npar) ** 2) / 4.0) * np.exp(-1j * l * x0)


def w_u_kernel(k, l, a):
    """Bogoliubov overlap kernel (w_{I,k}, u_l), paper Eq. (30), in log space."""
    K = (k / a)[:, None]
    logl = np.log(np.asarray(l, dtype=np.complex128) / a)[None, :]
    expo = (0.5 * np.pi) * K + 1j * K * logl + loggamma(1.0 - 1j * K)
    sgn = np.sign(k)[:, None] + np.sign(l)[None, :]
    return (1j / (4.0 * np.pi)) * sgn * np.exp(expo) / np.sqrt(
        np.abs(k)[:, None] * np.abs(l)[None, :]
    )


def compute_sector_integrals(a, npar, lam, nl=6000, nk=4000, kmax_fac=25.0,
                             lspan=9.0, k_chunk=400):
    """Compute the six sector integrals (I_B, J_B, U_B, I_A, J_A, U_A) on a
    geometric Rindler k-grid in [lam, kmax_fac * max(a, 1)].

    Uses exact trapezoidal weights and BLAS matrix multiplication together with
    the exact principal-branch symmetry w_u_kernel(-k, -l, a) = conj(w_u_kernel(k, l, a))
    for k > 0, l > 0 (verified to machine precision ~2e-16 against direct evaluation
    while keeping gB and gA explicitly distinct)."""
    a = float(a)
    lmax = npar + lspan * math.sqrt(2.0)
    l = np.linspace(lam, lmax, nl)
    dl = (lmax - lam) / (nl - 1)
    wl = np.full(nl, dl, dtype=np.float64)
    wl[0] = 0.5 * dl
    wl[-1] = 0.5 * dl

    kmax = kmax_fac * max(a, 1.0)
    k = np.geomspace(lam, kmax, nk)

    gB = g_packet(l, 1.0 / a, +1.0, npar)
    gA = g_packet(-l, -1.0 / a, -1.0, npar)
    NB = 1.0 / math.sqrt(float(np.dot(wl, np.abs(gB) ** 2)))
    NA = 1.0 / math.sqrt(float(np.dot(wl, np.abs(gA) ** 2)))

    exf = np.exp(-np.pi * k / a)
    inv_sqrt_l = 1.0 / np.sqrt(l)
    log_la = np.log(l / a)

    rhs = np.column_stack([
        NB * gB * wl * inv_sqrt_l,
        NB * np.conj(gB) * wl * inv_sqrt_l,
        NA * np.conj(gA) * wl * inv_sqrt_l,
        NA * gA * wl * inv_sqrt_l,
    ])

    K_all = k / a
    pref_all = (1j / (2.0 * np.pi)) * np.exp(
        (0.5 * np.pi) * K_all + loggamma(1.0 - 1j * K_all)
    ) / np.sqrt(k)

    A_k = np.empty(nk, dtype=np.complex128)
    As_k = np.empty(nk, dtype=np.complex128)
    B_k = np.empty(nk, dtype=np.complex128)
    Bs_k = np.empty(nk, dtype=np.complex128)

    for i0 in range(0, nk, k_chunk):
        sl = slice(i0, min(i0 + k_chunk, nk))
        theta = np.outer(K_all[sl], log_la)
        E = np.cos(theta) + 1j * np.sin(theta)
        M = E @ rhs
        pf = pref_all[sl]
        A_k[sl] = pf * M[:, 0]
        As_k[sl] = pf * M[:, 1] * exf[sl]
        # Principal-branch identity: WU_L(-k, -l, a) = conj(WU_R(k, l, a))
        # => WU_L @ v = conj(WU_R @ conj(v))
        B_k[sl] = np.conj(pf * M[:, 2])
        Bs_k[sl] = np.conj(pf * M[:, 3]) * exf[sl]

    # Bose-Einstein thermal factor 1 / (exp(2*pi*|k|/a) - 1)
    arg = np.minimum(2.0 * np.pi * k / a, 700.0)
    bose = 1.0 / np.expm1(arg)

    return {
        "I_B": float(_TRAPZ(np.abs(A_k) ** 2, k)),
        "J_B": complex(_TRAPZ(np.conj(A_k) * As_k, k)),
        "U_B": float(_TRAPZ(bose * (np.abs(A_k) ** 2), k)),
        "I_A": float(_TRAPZ(np.abs(B_k) ** 2, k)),
        "J_A": complex(_TRAPZ(np.conj(B_k) * Bs_k, k)),
        "U_A": float(_TRAPZ(bose * (np.abs(B_k) ** 2), k)),
    }


def _sector_worker(args):
    a, npar, lam, q = args
    return a, compute_sector_integrals(
        a, npar, lam,
        nl=q["nl"], nk=q["nk"], kmax_fac=q["kmax_fac"],
        lspan=q["lspan"], k_chunk=q["k_chunk"]
    )


def overlaps_from_sectors(S, mag, phase):
    """Map sector integrals to (alpha, alpha', beta, beta', nU) for
    psi_R proportional to c_A psi_A + c_B psi_B with c_B = 1, c_A = mag * exp(i*phase)."""
    cA = mag * np.exp(1j * phase)
    norm2 = (mag * mag) * S["I_A"] + S["I_B"]
    inv_n = 1.0 / np.sqrt(norm2)
    al = np.conj(cA) * S["I_A"] * inv_n
    alp = np.conj(cA) * S["J_A"] * inv_n
    be = S["I_B"] * inv_n
    bep = S["J_B"] * inv_n
    nU = ((mag * mag) * S["U_A"] + S["U_B"]) / norm2
    return al, alp, be, bep, nU


def covariance_pair(al, alp, be, bep, nU, s):
    """Single-mode Gaussian covariance matrices (sigma_ent, sigma_sep), paper Eqs. (13)-(14)."""
    base = (1.0 + 2.0 * nU) * np.eye(2)
    loc11 = abs(be + np.conj(bep)) ** 2 + abs(al + np.conj(alp)) ** 2
    loc22 = abs(be - np.conj(bep)) ** 2 + abs(al - np.conj(alp)) ** 2
    loc12 = 2.0 * np.imag(be * bep + al * alp)
    loc = np.array([[loc11, loc12], [loc12, loc22]], dtype=np.float64)

    x11 = -np.real((be + np.conj(bep)) * (al + np.conj(alp)))
    x22 = np.real((be - np.conj(bep)) * (al - np.conj(alp)))
    x12 = -np.imag(be * al + bep * alp)
    cross = np.array([[x11, x12], [x12, x22]], dtype=np.float64)

    sh2 = math.sinh(s) ** 2
    sh2s = math.sinh(2.0 * s)
    sig_e = base + 2.0 * sh2 * loc + 2.0 * sh2s * cross
    sig_s = base + 2.0 * sh2 * loc
    return sig_e, sig_s


def fidelity_scalar(sig_e, sig_s):
    """Squared-overlap Gaussian fidelity F (paper Eq. 15)."""
    det_e = float(np.linalg.det(sig_e))
    det_s = float(np.linalg.det(sig_s))
    Delta = float(np.linalg.det(sig_e + sig_s))
    delta = (det_e - 1.0) * (det_s - 1.0)
    return 2.0 / (math.sqrt(Delta + delta) - math.sqrt(max(delta, 0.0)))


def fidelity_mpmath(sig1, sig2, dps=50):
    """50-digit arbitrary-precision Gaussian fidelity for small covariance shifts."""
    with mp.workdps(dps):
        a11, a12, a22 = mp.mpf(float(sig1[0, 0])), mp.mpf(float(sig1[0, 1])), mp.mpf(float(sig1[1, 1]))
        b11, b12, b22 = mp.mpf(float(sig2[0, 0])), mp.mpf(float(sig2[0, 1])), mp.mpf(float(sig2[1, 1]))
        d1 = a11 * a22 - a12 * a12
        d2 = b11 * b22 - b12 * b12
        Delta = (a11 + b11) * (a22 + b22) - (a12 + b12) ** 2
        delta = (d1 - 1) * (d2 - 1)
        F = mp.mpf(2) / (mp.sqrt(Delta + delta) - mp.sqrt(delta))
        one_minus_F = max(mp.mpf(0), mp.mpf(1) - F)
        return float(F), float(one_minus_F)


def fidelity_grid_vectorized(S, mag_arr, phase_arr, s):
    """Vectorized squared-overlap fidelity F over (mag_arr[:,None], phase_arr[None,:])."""
    mag = mag_arr[:, None]
    exp_neg_ip = np.exp(-1j * phase_arr)[None, :]
    cA_conj = mag * exp_neg_ip

    I_A, J_A, U_A = S["I_A"], S["J_A"], S["U_A"]
    I_B, J_B, U_B = S["I_B"], S["J_B"], S["U_B"]

    norm2 = (mag * mag) * I_A + I_B
    inv_n = 1.0 / np.sqrt(norm2)

    al = cA_conj * (I_A * inv_n)
    alp = cA_conj * (J_A * inv_n)
    be = I_B * inv_n
    bep = J_B * inv_n
    nU = ((mag * mag) * U_A + U_B) / norm2

    base = 1.0 + 2.0 * nU
    be_p = be + np.conj(bep)
    be_m = be - np.conj(bep)
    al_p = al + np.conj(alp)
    al_m = al - np.conj(alp)

    loc11 = (np.abs(be_p) ** 2) + (np.abs(al_p) ** 2)
    loc22 = (np.abs(be_m) ** 2) + (np.abs(al_m) ** 2)
    loc12 = 2.0 * np.imag(be * bep + al * alp)

    x11 = -np.real(be_p * al_p)
    x22 = np.real(be_m * al_m)
    x12 = -np.imag(be * al + bep * alp)

    c_loc = 2.0 * (math.sinh(s) ** 2)
    c_crs = 2.0 * math.sinh(2.0 * s)

    s11 = base + c_loc * loc11
    s22 = base + c_loc * loc22
    s12 = c_loc * loc12

    e11 = s11 + c_crs * x11
    e22 = s22 + c_crs * x22
    e12 = s12 + c_crs * x12

    det_s = s11 * s22 - s12 * s12
    det_e = e11 * e22 - e12 * e12
    Delta = (e11 + s11) * (e22 + s22) - (e12 + s12) ** 2
    delta = np.maximum(0.0, (det_e - 1.0) * (det_s - 1.0))
    return 2.0 / (np.sqrt(Delta + delta) - np.sqrt(delta))


def _williamson_1mode(sig):
    nu = math.sqrt(float(np.linalg.det(sig)))
    evals, V = np.linalg.eigh(sig / nu)
    if np.linalg.det(V) < 0.0:
        V[:, 0] = -V[:, 0]
    return nu, evals, V


def gaussian_qcb(sig1, sig2, ngrid=1001):
    """Pirandola-Lloyd (2008) exact single-mode Gaussian QCB Q = min_t Tr(rho1^t rho2^{1-t})."""
    nu1, ev1, V1 = _williamson_1mode(sig1)
    nu2, ev2, V2 = _williamson_1mode(sig2)
    ts = np.linspace(1e-4, 1.0 - 1e-4, ngrid)

    # Vectorized over t
    p1 = (nu1 + 1.0) ** ts
    m1 = (nu1 - 1.0) ** ts
    G1 = (2.0 ** ts) / (p1 - m1)
    L1 = (p1 + m1) / (p1 - m1)

    t2 = 1.0 - ts
    p2 = (nu2 + 1.0) ** t2
    m2 = (nu2 - 1.0) ** t2
    G2 = (2.0 ** t2) / (p2 - m2)
    L2 = (p2 + m2) / (p2 - m2)

    # V1 @ diag(ev1) @ V1.T = sig1 / nu1
    # Wait: Vt1 = L1(t) * (V1 @ diag(ev1) @ V1.T) = (L1(t) / nu1) * sig1!
    # Check: V1 @ diag(L1 * ev1) @ V1.T = L1 * (V1 @ diag(ev1) @ V1.T) = (L1 / nu1) * sig1!
    c1 = L1 / nu1
    c2 = L2 / nu2
    m00 = c1 * sig1[0, 0] + c2 * sig2[0, 0]
    m11 = c1 * sig1[1, 1] + c2 * sig2[1, 1]
    m01 = c1 * sig1[0, 1] + c2 * sig2[0, 1]
    detV = m00 * m11 - m01 * m01
    vals = 2.0 * G1 * G2 / np.sqrt(detV)
    idx = int(np.argmin(vals))
    return float(vals[idx]), float(ts[idx])


def check_covariance_physicality(sig):
    """Verify positivity and Heisenberg uncertainty relation nu >= 1."""
    evals = np.linalg.eigvalsh(sig)
    det = float(evals[0] * evals[1])
    nu = math.sqrt(max(det, 0.0))
    return {
        "lam_min": float(evals[0]),
        "lam_max": float(evals[1]),
        "nu": nu,
        "physical": bool(evals[0] > 0.0 and nu >= 1.0 - 1e-11),
    }


# ============================================================================
# 3. Exact-Projection Fock Engine (Stable Lower-Triangle Bargmann Recurrence)
# ============================================================================

def tail_bound_markov(sig, nmax, nz=4000):
    """Rigorous generating-function Markov bound on P(n > nmax) = Tr[(1-P) rho]:
    P(n > nmax) <= min_{1 < z < z_max} z^{-(nmax+1)} * 2 / sqrt(det[(1-z)sig + (1+z)I])."""
    lam_max = float(np.linalg.eigvalsh(sig)[-1])
    if lam_max <= 1.0 + 1e-14:
        return 0.0
    z_max = (lam_max + 1.0) / (lam_max - 1.0)
    # Dense sampling near the minimizing z using both linear and log spacing in (z-1)
    u1 = np.linspace(1e-5, 1.0 - 1e-5, nz // 2)
    u2 = np.geomspace(1e-7, 1.0 - 1e-5, nz // 2)
    u = np.concatenate([u1, u2])
    zs = 1.0 + (z_max - 1.0) * u
    s00, s01, s11 = float(sig[0, 0]), float(sig[0, 1]), float(sig[1, 1])
    detM = ((1.0 - zs) * s00 + (1.0 + zs)) * ((1.0 - zs) * s11 + (1.0 + zs)) - ((1.0 - zs) * s01) ** 2
    valid = detM > 0.0
    zs = zs[valid]
    detM = detM[valid]
    # Compute in log space to avoid overflow in z^(nmax+1)
    log_val = math.log(2.0) - 0.5 * np.log(detM) - (nmax + 1) * np.log(zs)
    min_log = float(np.min(log_val))
    if min_log < -700.0:
        return 0.0
    return float(math.exp(min_log))


def rho_fock_real_blocks(sig, nmax):
    """Compute exact real symmetric parity blocks (rho_even, rho_odd) in rotated
    basis and rotation angle phi such that P rho P = U(phi) rho_real U(phi)^dag.

    Uses strictly lower-triangle Bargmann-kernel recurrence (n <= m everywhere),
    guaranteeing |alpha|*sqrt((m-1)/m) + |beta|*sqrt(n/m) < 1 at every step."""
    A = 0.5 * (sig + np.eye(2))
    evals, V = np.linalg.eigh(A)
    if np.linalg.det(V) < 0.0:
        V[:, 0] = -V[:, 0]
    phi = math.atan2(float(V[1, 0]), float(V[0, 0]))
    a1, a2 = float(evals[0]), float(evals[1])
    C0 = 1.0 / math.sqrt(a1 * a2)
    alpha = -0.5 * (1.0 / a1 - 1.0 / a2)
    beta = 1.0 - 0.5 * (1.0 / a1 + 1.0 / a2)

    dim = nmax + 1
    ne = nmax // 2 + 1
    no = (nmax + 1) // 2
    rho_e = np.zeros((ne, ne), dtype=np.float64)
    rho_o = np.zeros((no, no), dtype=np.float64)
    sq_e = np.sqrt(np.arange(0, 2 * ne, 2, dtype=np.float64))
    sq_o = np.sqrt(np.arange(1, 2 * no, 2, dtype=np.float64))

    rho_e[0, 0] = C0
    if no > 0:
        rho_o[0, 0] = beta * C0

    for m in range(2, dim):
        inv_sqm = 1.0 / math.sqrt(float(m))
        c_a = alpha * math.sqrt(m - 1.0) * inv_sqm
        c_b = beta * inv_sqm
        if m % 2 == 0:
            j = m // 2
            row = c_a * rho_e[j - 1, :j]
            if j > 1:
                row[1:] += c_b * sq_e[1:j] * rho_o[j - 1, :j - 1]
            rho_e[j, :j] = row
            rho_e[j, j] = c_a * rho_e[j, j - 1] + beta * rho_o[j - 1, j - 1]
        else:
            j = m // 2
            row = c_a * rho_o[j - 1, :j] + c_b * sq_o[:j] * rho_e[j, :j]
            rho_o[j, :j] = row
            rho_o[j, j] = c_a * rho_o[j, j - 1] + beta * rho_e[j, j]

    # Mirror lower triangle to upper triangle
    i_e, j_e = np.triu_indices(ne, 1)
    rho_e[i_e, j_e] = rho_e[j_e, i_e]
    i_o, j_o = np.triu_indices(no, 1)
    rho_o[i_o, j_o] = rho_o[j_o, i_o]

    return rho_e, rho_o, phi


def exact_projection_helstrom(sig_e, sig_s, nmax):
    """Compute trace distance D(P rho_e P, P rho_s P), Helstrom error p_H,
    retained traces, and rigorous Markov gentle-measurement certificate.
    Processes even and odd parity blocks sequentially to minimize peak RAM."""
    re_e, ro_e, phi_e = rho_fock_real_blocks(sig_e, nmax)
    re_s, ro_s, phi_s = rho_fock_real_blocks(sig_s, nmax)

    tr_e = float(np.trace(re_e) + np.trace(ro_e))
    tr_s = float(np.trace(re_s) + np.trace(ro_s))

    ne = re_e.shape[0]
    no = ro_e.shape[0]

    # Even parity block
    # Rotate both by -phi_s so only relative phase dphi = phi_e - phi_s is needed!
    dphi = phi_e - phi_s
    ph_e = np.exp(1j * dphi * np.arange(0, 2 * ne, 2, dtype=np.float64))
    diff_e = (ph_e[:, None] * re_e) * np.conj(ph_e)[None, :] - re_s
    del re_e, re_s
    D_e = 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(diff_e))))
    del diff_e

    # Odd parity block
    ph_o = np.exp(1j * dphi * np.arange(1, 2 * no, 2, dtype=np.float64))
    diff_o = (ph_o[:, None] * ro_e) * np.conj(ph_o)[None, :] - ro_s
    del ro_e, ro_s
    D_o = 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(diff_o))))
    del diff_o
    gc.collect()

    D = D_e + D_o
    pH = 0.5 * (1.0 - D)

    eps_e_markov = tail_bound_markov(sig_e, nmax)
    eps_s_markov = tail_bound_markov(sig_s, nmax)
    cert_hw_markov = 0.5 * (math.sqrt(eps_e_markov) + math.sqrt(eps_s_markov))

    eps_e_exact = max(0.0, 1.0 - tr_e)
    eps_s_exact = max(0.0, 1.0 - tr_s)
    cert_hw_exact = 0.5 * (math.sqrt(eps_e_exact) + math.sqrt(eps_s_exact))

    return {
        "nmax": int(nmax),
        "D": D,
        "pH": pH,
        "trace_ent": tr_e,
        "trace_sep": tr_s,
        "eps_ent_exact": eps_e_exact,
        "eps_sep_exact": eps_s_exact,
        "cert_hw_exact_tail": cert_hw_exact,
        "eps_ent_markov": eps_e_markov,
        "eps_sep_markov": eps_s_markov,
        "cert_hw_markov": cert_hw_markov,
    }


def validate_bargmann_against_expm(sig, nmax=200, pad=400):
    """Cross-check Bargmann recurrence against padded matrix exponential and
    covariance reconstruction."""
    nu, evals, V = _williamson_1mode(sig)
    r = 0.5 * math.log(float(evals[1]))
    theta = math.atan2(float(V[1, 0]), float(V[0, 0]))
    dim = nmax + pad + 1
    nvec = np.arange(dim, dtype=np.float64)
    nbar = (nu - 1.0) / 2.0
    logp = nvec * math.log(nbar / (nbar + 1.0) + 1e-300) - math.log(nbar + 1.0)
    rho = np.diag(np.exp(logp))
    adag = np.diag(np.sqrt(nvec[1:]), -1)
    aop = adag.T
    S = expm(0.5 * r * (aop @ aop - adag @ adag))
    rho = (S @ rho @ S.T)[:nmax + 1, :nmax + 1]
    ph = np.exp(1j * theta * np.arange(nmax + 1, dtype=np.float64))
    rho_expm = (ph[:, None] * rho) * np.conj(ph)[None, :]

    re_b, ro_b, phi_b = rho_fock_real_blocks(sig, nmax)
    ph_e = np.exp(1j * phi_b * np.arange(0, nmax + 1, 2, dtype=np.float64))
    ph_o = np.exp(1j * phi_b * np.arange(1, nmax + 1, 2, dtype=np.float64))
    rho_b = np.zeros((nmax + 1, nmax + 1), dtype=np.complex128)
    rho_b[0::2, 0::2] = (ph_e[:, None] * re_b) * np.conj(ph_e)[None, :]
    rho_b[1::2, 1::2] = (ph_o[:, None] * ro_b) * np.conj(ph_o)[None, :]

    max_diff = float(np.max(np.abs(rho_b - rho_expm)))
    # Covariance reconstruction check
    n_small = np.arange(nmax + 1, dtype=np.float64)
    ad = np.diag(np.sqrt(n_small[1:]), -1)
    ao = ad.T
    xop = (ao + ad) / math.sqrt(2.0)
    pop = (ao - ad) / (1j * math.sqrt(2.0))
    cv = lambda A, B: float(np.real(np.trace(rho_b @ (A @ B + B @ A))))
    sig_rec = np.array([[cv(xop, xop), cv(xop, pop)], [cv(pop, xop), cv(pop, pop)]])
    cov_diff = float(np.max(np.abs(sig_rec - sig)))
    return max_diff, cov_diff


def choose_nmax_sequence(sig_e, sig_s):
    """Select a 4-point nmax convergence sequence sized from lam_max(sig_e, sig_s),
    targeting exact tail < 1e-7 and observed |Delta pH| << 1e-6."""
    lam_max = max(float(np.linalg.eigvalsh(sig_e)[-1]),
                  float(np.linalg.eigvalsh(sig_s)[-1]))
    # For a Gaussian tail with largest covariance eigenvalue lam_max:
    # P(n > nmax) decays roughly as exp(-2*nmax / lam_max).
    # Want 2*nmax/lam_max ~ 18-24 => nmax ~ 10 * lam_max (capped for 4GB RAM).
    if lam_max <= 25.0:
        seq = [150, 300, 500, 800]
    elif lam_max <= 60.0:
        seq = [300, 600, 900, 1200]
    elif lam_max <= 140.0:
        seq = [600, 1000, 1600, 2200]
    elif lam_max <= 260.0:
        seq = [1000, 1600, 2200, 3000]
    elif lam_max <= 550.0:
        seq = [1500, 2500, 3500, 5000]
    elif lam_max <= 1000.0:
        seq = [3000, 5000, 6500, 8000]
    else:
        seq = [4000, 6000, 8000, 10000]
    return seq, lam_max


def converge_fock_point(sig_e, sig_s, F_val, Q_val, label=""):
    """Run nmax convergence sequence and verify all physical & theoretical bounds."""
    seq, lam_max = choose_nmax_sequence(sig_e, sig_s)
    rows = []
    for nm in seq:
        t0 = time.perf_counter()
        res = exact_projection_helstrom(sig_e, sig_s, nm)
        res["wall_s"] = time.perf_counter() - t0
        res["lam_max_pair"] = lam_max
        res["delta_pH_prev_nmax"] = abs(res["pH"] - rows[-1]["pH"]) if rows else float("nan")
        rows.append(res)

    # Check convergence between last two cutoffs; if delta > 5e-7 and nm < 11000, step up once
    delta_last = abs(rows[-1]["pH"] - rows[-2]["pH"])
    while delta_last > 5e-7 and rows[-1]["nmax"] < 11000:
        nm_next = min(11500, int(rows[-1]["nmax"] * 1.25))
        if nm_next <= rows[-1]["nmax"]:
            break
        t0 = time.perf_counter()
        res = exact_projection_helstrom(sig_e, sig_s, nm_next)
        res["wall_s"] = time.perf_counter() - t0
        res["lam_max_pair"] = lam_max
        res["delta_pH_prev_nmax"] = abs(res["pH"] - rows[-1]["pH"])
        rows.append(res)
        delta_last = abs(rows[-1]["pH"] - rows[-2]["pH"])

    final = rows[-1]
    fvg_lo = 0.5 * (1.0 - math.sqrt(max(0.0, 1.0 - F_val)))
    fvg_hi = 0.5 * math.sqrt(F_val)
    qcb_half = 0.5 * Q_val
    hw = final["cert_hw_markov"]

    # Rigorous assertions
    assert final["trace_ent"] <= 1.0 + 1e-10, f"{label}: trace_ent > 1"
    assert final["trace_sep"] <= 1.0 + 1e-10, f"{label}: trace_sep > 1"
    assert final["eps_ent_exact"] <= final["eps_ent_markov"] + 1e-10, f"{label}: exact tail > Markov bound (ent)"
    assert final["eps_sep_exact"] <= final["eps_sep_markov"] + 1e-10, f"{label}: exact tail > Markov bound (sep)"
    assert fvg_lo - hw - 1e-9 <= final["pH"] <= fvg_hi + hw + 1e-9, (
        f"{label}: pH={final['pH']} outside FvG [{fvg_lo}, {fvg_hi}] +/- {hw}"
    )
    assert final["pH"] <= qcb_half + hw + 1e-9, (
        f"{label}: pH={final['pH']} > QCB/2={qcb_half} + {hw}"
    )

    return rows, final


# ============================================================================
# 4. Source Working Point Search & Periodic Two-Sector Screening
# ============================================================================

def find_source_working_point(npar, lam, s, q_screen, q_prod,
                              sector_cache=None, aL_grid=None, aL_range=(1.0, 300.0)):
    """Find source working point: equal weights (mag=1, phase=0), aL minimizing F."""
    a_lo, a_hi = aL_range
    # Reuse precomputed [2, 60] cache and add sparse tail points below 2 and above 60
    pts_S = []
    if sector_cache is not None and aL_grid is not None:
        for a in aL_grid:
            pts_S.append((float(a), sector_cache[float(a)]))
        extra_a = np.concatenate([
            np.array([1.0, 1.4], dtype=np.float64),
            np.geomspace(68.0, a_hi, 12)
        ])
    else:
        extra_a = np.geomspace(a_lo, a_hi, 40)

    with ProcessPoolExecutor(max_workers=2) as ex:
        extra_S = list(ex.map(_sector_worker, [(float(a), npar, lam, q_screen) for a in extra_a]))
    pts_S.extend(extra_S)
    pts_S.sort(key=lambda x: x[0])

    a_list = [p[0] for p in pts_S]
    f_vals = []
    for a, S in pts_S:
        al, alp, be, bep, nU = overlaps_from_sectors(S, 1.0, 0.0)
        se, ss = covariance_pair(al, alp, be, bep, nU, s)
        f_vals.append(fidelity_scalar(se, ss))

    i_best = int(np.argmin(f_vals))
    # Expand right if best is at the upper edge
    while i_best == len(a_list) - 1 and a_hi < 5000.0:
        a_new_hi = a_hi * 4.0
        more_a = np.geomspace(a_hi * 1.15, a_new_hi, 10)
        with ProcessPoolExecutor(max_workers=2) as ex:
            more_S = list(ex.map(_sector_worker, [(float(a), npar, lam, q_screen) for a in more_a]))
        for a, S in more_S:
            al, alp, be, bep, nU = overlaps_from_sectors(S, 1.0, 0.0)
            se, ss = covariance_pair(al, alp, be, bep, nU, s)
            a_list.append(float(a))
            f_vals.append(fidelity_scalar(se, ss))
        a_hi = a_new_hi
        i_best = int(np.argmin(f_vals))

    # Bracket around i_best and refine with exact production quadrature via bounded Brent
    b_lo = float(a_list[max(0, i_best - 2)])
    b_hi = float(a_list[min(len(a_list) - 1, i_best + 2)])

    def obj_F(a_val):
        S = compute_sector_integrals(
            float(a_val), npar, lam,
            nl=q_prod["nl"], nk=q_prod["nk"], kmax_fac=q_prod["kmax_fac"],
            lspan=q_prod["lspan"], k_chunk=q_prod["k_chunk"]
        )
        al, alp, be, bep, nU = overlaps_from_sectors(S, 1.0, 0.0)
        se, ss = covariance_pair(al, alp, be, bep, nU, s)
        return fidelity_scalar(se, ss)

    res = minimize_scalar(obj_F, bounds=(b_lo, b_hi), method="bounded",
                          options={"xatol": 1e-4, "maxiter": 25})
    a_src = float(res.x)
    S_src = compute_sector_integrals(
        a_src, npar, lam,
        nl=q_prod["nl"], nk=q_prod["nk"], kmax_fac=q_prod["kmax_fac"],
        lspan=q_prod["lspan"], k_chunk=q_prod["k_chunk"]
    )
    return a_src, S_src, float(res.fun)


def build_aL_screen_grid(segments):
    pts = []
    for seg in segments:
        arr = np.arange(seg["start"], seg["stop"] + 0.5 * seg["step"], seg["step"])
        pts.append(arr)
    return np.unique(np.round(np.concatenate(pts), 8))


def precompute_screen_sectors(npar, lam, aL_grid, q_screen):
    """Precompute sector integrals for all aL in the screening grid (cached by (N, Lambda))."""
    with ProcessPoolExecutor(max_workers=2) as ex:
        pairs = list(ex.map(_sector_worker, [(float(a), npar, lam, q_screen) for a in aL_grid]))
    return {a: S for a, S in pairs}


def screen_and_refine_two_sector(cfg, sector_cache, aL_grid, params):
    """Full 3D covariance-level screen over aL in [2,60], mag in [0.5,2.6],
    periodic phase in [-pi, pi), followed by wrapped local refinement."""
    npar, lam, s = cfg["N"], cfg["Lambda"], cfg["s"]
    dom = params["domain"]
    sg = params["screen_grid"]
    q_prod = params["quadrature"]["production"]

    mag_grid = np.linspace(dom["mag_min"], dom["mag_max"], sg["mag_points"])
    # Uniform periodic grid over [-pi, pi) — endpoint=False so -pi and +pi are not duplicated
    phase_grid = np.linspace(-np.pi, np.pi, sg["phase_points"], endpoint=False)

    # 1. Vectorized full-grid F scan across all aL
    slice_best = []
    top_pool = []
    for aL in aL_grid:
        S = sector_cache[float(aL)]
        F_mat = fidelity_grid_vectorized(S, mag_grid, phase_grid, s)
        idx_min = int(np.argmin(F_mat))
        im, ip = divmod(idx_min, len(phase_grid))
        f_min = float(F_mat[im, ip])
        slice_best.append((f_min, float(aL), float(mag_grid[im]), float(phase_grid[ip])))

        # Also extract top 3 distinct points in this aL slice for global basin pool
        flat_order = np.argpartition(F_mat.ravel(), 8)[:8]
        for flat_i in flat_order:
            jm, jp = divmod(int(flat_i), len(phase_grid))
            top_pool.append((float(F_mat[jm, jp]), float(aL), float(mag_grid[jm]), float(phase_grid[jp])))

    top_pool.sort(key=lambda x: x[0])

    # 2. Pick top circularly distinct basins by F AND evaluate QCB on top candidates
    distinct_F_seeds = []
    for f_v, aL, mg, ph in top_pool:
        cand = (aL, mg, ph)
        if all(normalized_basin_distance(cand, (x[1], x[2], x[3])) > 1.5 for x in distinct_F_seeds):
            distinct_F_seeds.append((f_v, aL, mg, ph))
        if len(distinct_F_seeds) >= sg["top_basins_to_refine"]:
            break

    # Also compute QCB on every slice's best point + top 120 F points to detect any QCB-distinct basin
    qcb_candidates = []
    seen_qcb = []
    for item in (slice_best + top_pool[:120]):
        _, aL, mg, ph = item
        if all(normalized_basin_distance((aL, mg, ph), (x[1], x[2], x[3])) > 0.35 for x in seen_qcb):
            S = sector_cache[aL]
            al, alp, be, bep, nU = overlaps_from_sectors(S, mg, ph)
            se, ss = covariance_pair(al, alp, be, bep, nU, s)
            Q, _ = gaussian_qcb(se, ss, ngrid=501)
            F_v = fidelity_scalar(se, ss)
            seen_qcb.append((Q, aL, mg, ph, F_v))
    seen_qcb.sort(key=lambda x: x[0])

    distinct_Q_seeds = []
    for q_v, aL, mg, ph, f_v in seen_qcb:
        cand = (aL, mg, ph)
        if all(normalized_basin_distance(cand, (x[1], x[2], x[3])) > 1.5 for x in distinct_Q_seeds):
            distinct_Q_seeds.append((q_v, aL, mg, ph, f_v))
        if len(distinct_Q_seeds) >= 3:
            break

    # Merge seeds (deduplicated) for wrapped production-quadrature refinement
    seeds = []
    for f_v, aL, mg, ph in distinct_F_seeds:
        seeds.append(("F_seed", aL, mg, ph))
    for q_v, aL, mg, ph, f_v in distinct_Q_seeds:
        if all(normalized_basin_distance((aL, mg, ph), (x[1], x[2], x[3])) > 0.8 for x in seeds):
            seeds.append(("QCB_seed", aL, mg, ph))

    # 3. Stage-A fast cubic-spline local refinement (phase UNCONSTRAINED & WRAPPED)
    a_arr = np.asarray(aL_grid, dtype=np.float64)
    sp_IB = CubicSpline(a_arr, [sector_cache[float(a)]["I_B"] for a in a_arr])
    sp_JBr = CubicSpline(a_arr, [sector_cache[float(a)]["J_B"].real for a in a_arr])
    sp_JBi = CubicSpline(a_arr, [sector_cache[float(a)]["J_B"].imag for a in a_arr])
    sp_UB = CubicSpline(a_arr, [sector_cache[float(a)]["U_B"] for a in a_arr])
    sp_IA = CubicSpline(a_arr, [sector_cache[float(a)]["I_A"] for a in a_arr])
    sp_JAr = CubicSpline(a_arr, [sector_cache[float(a)]["J_A"].real for a in a_arr])
    sp_JAi = CubicSpline(a_arr, [sector_cache[float(a)]["J_A"].imag for a in a_arr])
    sp_UA = CubicSpline(a_arr, [sector_cache[float(a)]["U_A"] for a in a_arr])

    def get_spline_S(aL_val):
        av = float(np.clip(aL_val, a_arr[0], a_arr[-1]))
        return {
            "I_B": float(sp_IB(av)),
            "J_B": complex(float(sp_JBr(av)), float(sp_JBi(av))),
            "U_B": float(sp_UB(av)),
            "I_A": float(sp_IA(av)),
            "J_A": complex(float(sp_JAr(av)), float(sp_JAi(av))),
            "U_A": float(sp_UA(av)),
        }

    def refine_seed_spline(a0, m0, p0, metric="F"):
        def obj(x):
            a_raw, m_raw, p_raw = float(x[0]), float(x[1]), float(x[2])
            pen = 0.0
            a_cl = a_raw
            if a_raw < dom["aL_min"]:
                pen += 10.0 * (dom["aL_min"] - a_raw) ** 2 + 0.1 * (dom["aL_min"] - a_raw)
                a_cl = dom["aL_min"]
            elif a_raw > dom["aL_max"]:
                pen += 10.0 * (a_raw - dom["aL_max"]) ** 2 + 0.1 * (a_raw - dom["aL_max"])
                a_cl = dom["aL_max"]
            m_cl = m_raw
            if m_raw < dom["mag_min"]:
                pen += 10.0 * (dom["mag_min"] - m_raw) ** 2 + 0.1 * (dom["mag_min"] - m_raw)
                m_cl = dom["mag_min"]
            elif m_raw > dom["mag_max"]:
                pen += 10.0 * (m_raw - dom["mag_max"]) ** 2 + 0.1 * (m_raw - dom["mag_max"])
                m_cl = dom["mag_max"]
            p_wr = float(wrap_phase(p_raw))
            S = get_spline_S(a_cl)
            al, alp, be, bep, nU = overlaps_from_sectors(S, m_cl, p_wr)
            se, ss = covariance_pair(al, alp, be, bep, nU, s)
            if metric == "F":
                val = fidelity_scalar(se, ss)
            else:
                val, _ = gaussian_qcb(se, ss, ngrid=501)
            return val + pen

        x0 = np.array([a0, m0, p0], dtype=np.float64)
        da_init = 0.25 if a0 < dom["aL_max"] - 0.5 else -0.25
        dm_init = 0.04 if m0 < dom["mag_max"] - 0.08 else -0.04
        init_simplex = np.array([
            x0,
            x0 + np.array([da_init, 0.0, 0.0]),
            x0 + np.array([0.0, dm_init, 0.0]),
            x0 + np.array([0.0, 0.0, 0.08]),
        ])
        res = minimize(
            obj, x0, method="Nelder-Mead",
            options={"initial_simplex": init_simplex, "xatol": 1e-4, "fatol": 1e-9, "maxiter": 250}
        )
        return (
            float(np.clip(res.x[0], dom["aL_min"], dom["aL_max"])),
            float(np.clip(res.x[1], dom["mag_min"], dom["mag_max"])),
            float(wrap_phase(res.x[2])),
            float(res.fun),
        )

    spline_finalists = []
    for kind, a0, m0, p0 in seeds[:5]:
        af, mf, pf, vf = refine_seed_spline(a0, m0, p0, metric="F")
        spline_finalists.append(("F", f"{kind}_F_refined", af, mf, pf, vf))
    for q_v, a0, m0, p0, f_v in distinct_Q_seeds[:3]:
        af, mf, pf, vq = refine_seed_spline(a0, m0, p0, metric="QCB")
        spline_finalists.append(("QCB", "QCB_seed_QCB_refined", af, mf, pf, vq))

    # Deduplicate Stage-A finalists separately by metric, keeping top 2 F and top 2 QCB basins
    stageA_F = sorted([x for x in spline_finalists if x[0] == "F"], key=lambda x: x[5])
    stageA_Q = sorted([x for x in spline_finalists if x[0] == "QCB"], key=lambda x: x[5])
    to_polish = []
    for item in stageA_F[:2] + stageA_Q[:2]:
        _, skind, af, mf, pf, _ = item
        if all(normalized_basin_distance((af, mf, pf), (t[2], t[3], t[4])) > 0.15 or t[0] != item[0]
               for t in to_polish):
            to_polish.append(item)

    # 3b. Stage-B exact production-quadrature polish via nested 1D Brent in aL + exact 2D wrapped (mag, phase)
    prod_S_cache = {}

    def get_prod_S(aL_val):
        key = round(float(aL_val), 6)
        if key not in prod_S_cache:
            prod_S_cache[key] = compute_sector_integrals(
                key, npar, lam,
                nl=q_prod["nl"], nk=q_prod["nk"], kmax_fac=q_prod["kmax_fac"],
                lspan=q_prod["lspan"], k_chunk=q_prod["k_chunk"]
            )
        return prod_S_cache[key]

    def solve_mag_phase_at_S(S, m_init, p_init, metric="F"):
        def obj2d(y):
            m_raw, p_raw = float(y[0]), float(y[1])
            pen = 0.0
            m_cl = m_raw
            if m_raw < dom["mag_min"]:
                pen += 10.0 * (dom["mag_min"] - m_raw) ** 2 + 0.1 * (dom["mag_min"] - m_raw)
                m_cl = dom["mag_min"]
            elif m_raw > dom["mag_max"]:
                pen += 10.0 * (m_raw - dom["mag_max"]) ** 2 + 0.1 * (m_raw - dom["mag_max"])
                m_cl = dom["mag_max"]
            p_wr = float(wrap_phase(p_raw))
            al, alp, be, bep, nU = overlaps_from_sectors(S, m_cl, p_wr)
            se, ss = covariance_pair(al, alp, be, bep, nU, s)
            if metric == "F":
                val = fidelity_scalar(se, ss)
            else:
                val, _ = gaussian_qcb(se, ss, ngrid=501)
            return val + pen

        y0 = np.array([m_init, p_init], dtype=np.float64)
        dm = 0.02 if m_init < dom["mag_max"] - 0.04 else -0.02
        simp = np.array([y0, y0 + np.array([dm, 0.0]), y0 + np.array([0.0, 0.04])])
        r2 = minimize(obj2d, y0, method="Nelder-Mead",
                      options={"initial_simplex": simp, "xatol": 1e-5, "fatol": 1e-10, "maxiter": 200})
        return float(np.clip(r2.x[0], dom["mag_min"], dom["mag_max"])), float(wrap_phase(r2.x[1])), float(r2.fun)

    def polish_exact_prod(a0, m0, p0, metric="F"):
        a_lo = max(dom["aL_min"], a0 - 0.45)
        a_hi = min(dom["aL_max"], a0 + 0.45)
        state = {"m": m0, "p": p0}

        def obj1d(a_val):
            S = get_prod_S(a_val)
            m_b, p_b, val = solve_mag_phase_at_S(S, state["m"], state["p"], metric=metric)
            state["m"], state["p"] = m_b, p_b
            return val

        res1 = minimize_scalar(obj1d, bounds=(a_lo, a_hi), method="bounded",
                               options={"xatol": 1.5e-3, "maxiter": 12})
        cand_a = [float(res1.x)]
        # Explicitly test exact box edges if the polish window touches them
        if a_lo <= dom["aL_min"] + 1e-6:
            cand_a.append(float(dom["aL_min"]))
        if a_hi >= dom["aL_max"] - 1e-6:
            cand_a.append(float(dom["aL_max"]))

        best_pack = None
        for av in cand_a:
            S_v = get_prod_S(av)
            mv, pv, val = solve_mag_phase_at_S(S_v, state["m"], state["p"], metric=metric)
            if best_pack is None or val < best_pack[0]:
                best_pack = (val, av, mv, pv, S_v)

        _, a_f, m_f, p_f, S_f = best_pack
        al, alp, be, bep, nU = overlaps_from_sectors(S_f, m_f, p_f)
        se, ss = covariance_pair(al, alp, be, bep, nU, s)
        F_f = fidelity_scalar(se, ss)
        Q_f, t_qcb = gaussian_qcb(se, ss, ngrid=sg["qcb_t_grid"])
        return {
            "aL": a_f, "mag": m_f, "phase": p_f,
            "F": F_f, "QCB": Q_f, "QCB_half": 0.5 * Q_f, "t_qcb": t_qcb,
            "S": S_f, "sig_e": se, "sig_s": ss, "nU": float(nU),
            "metric": metric
        }

    refined_list = []
    for metric, skind, af, mf, pf, _ in to_polish:
        rp = polish_exact_prod(af, mf, pf, metric=metric)
        rp["seed_kind"] = skind
        refined_list.append(rp)

    # Deduplicate refined finalists
    unique_finalists = []
    for item in sorted(refined_list, key=lambda x: x["QCB_half"]):
        cand = (item["aL"], item["mag"], item["phase"])
        if all(normalized_basin_distance(cand, (u["aL"], u["mag"], u["phase"])) > 0.25 for u in unique_finalists):
            unique_finalists.append(item)

    # Also ensure lowest-F finalist is included
    best_F_item = min(refined_list, key=lambda x: x["F"])
    if all(normalized_basin_distance((best_F_item["aL"], best_F_item["mag"], best_F_item["phase"]),
                                     (u["aL"], u["mag"], u["phase"])) > 0.25 for u in unique_finalists):
        unique_finalists.append(best_F_item)

    # 4. Evaluate moderate-cutoff direct truncated-Fock pH on each distinct finalist
    #    so selection among close F-best vs QCB-best candidates is grounded in direct pH!
    for u in unique_finalists:
        lam_m = max(float(np.linalg.eigvalsh(u["sig_e"])[-1]),
                    float(np.linalg.eigvalsh(u["sig_s"])[-1]))
        nm_rank = int(min(2400, max(300, round(3.0 * lam_m))))
        r_mod = exact_projection_helstrom(u["sig_e"], u["sig_s"], nm_rank)
        u["pH_rank"] = r_mod["pH"]
        u["nmax_rank"] = nm_rank

    best_cand = min(unique_finalists, key=lambda x: x["pH_rank"])
    best_F_cand = min(refined_list, key=lambda x: x["F"])
    best_QCB_cand = min(refined_list, key=lambda x: x["QCB_half"])

    # 5. Wrapped 1D local profiles & interiority flags around best_cand
    im = params["interiority_margins"]
    a_b, m_b, p_b = best_cand["aL"], best_cand["mag"], best_cand["phase"]
    at_aL_lo = a_b <= dom["aL_min"] + im["aL_exact_tol"]
    at_aL_hi = a_b >= dom["aL_max"] - im["aL_exact_tol"]
    at_mag_lo = m_b <= dom["mag_min"] + im["mag_exact_tol"]
    at_mag_hi = m_b >= dom["mag_max"] - im["mag_exact_tol"]

    near_aL = (a_b <= dom["aL_min"] + im["aL_near_tol"]) or (a_b >= dom["aL_max"] - im["aL_near_tol"])
    near_mag = (m_b <= dom["mag_min"] + im["mag_near_tol"]) or (m_b >= dom["mag_max"] - im["mag_near_tol"])

    is_interior = not (at_aL_lo or at_aL_hi or at_mag_lo or at_mag_hi)
    boundary_flags = []
    if at_aL_lo: boundary_flags.append("AT_aL_MIN")
    if at_aL_hi: boundary_flags.append("AT_aL_MAX")
    if at_mag_lo: boundary_flags.append("AT_mag_MIN")
    if at_mag_hi: boundary_flags.append("AT_mag_MAX")
    if not boundary_flags:
        if near_aL or near_mag:
            boundary_flags.append("INTERIOR_NEAR_EDGE")
        else:
            boundary_flags.append("STRICTLY_INTERIOR")

    # Wrapped 1D phase profile check (center vs +/- 0.05 rad wrapped)
    S_b = best_cand["S"]
    phase_prof = {}
    for lbl, dp in [("minus", -0.05), ("center", 0.0), ("plus", +0.05)]:
        pw = float(wrap_phase(p_b + dp))
        al, alp, be, bep, nU = overlaps_from_sectors(S_b, m_b, pw)
        se, ss = covariance_pair(al, alp, be, bep, nU, s)
        phase_prof[lbl] = fidelity_scalar(se, ss)

    # 1D mag profile check
    mag_prof = {}
    for lbl, dm in [("minus", -0.025), ("center", 0.0), ("plus", +0.025)]:
        mv = m_b + dm
        if dom["mag_min"] <= mv <= dom["mag_max"]:
            al, alp, be, bep, nU = overlaps_from_sectors(S_b, mv, p_b)
            se, ss = covariance_pair(al, alp, be, bep, nU, s)
            mag_prof[lbl] = fidelity_scalar(se, ss)
        else:
            mag_prof[lbl] = float("nan")

    best_cand["is_interior"] = is_interior
    best_cand["boundary_status"] = "|".join(boundary_flags)
    best_cand["phase_prof_F"] = phase_prof
    best_cand["mag_prof_F"] = mag_prof

    return {
        "best_candidate": best_cand,
        "best_F_candidate": best_F_cand,
        "best_QCB_candidate": best_QCB_cand,
        "finalists": unique_finalists,
        "slice_best": slice_best,
    }


# ============================================================================
# 5. Quadrature Refinement Check (2x density & range + 50-digit FvG bound)
# ============================================================================

def quadrature_check_point(cfg, label, aL, mag, phase, sig_e_prod, sig_s_prod, pH_prod, nmax_obs, q_ref):
    """Compare production covariance pair against 2x refined quadrature and compute
    rigorous 50-digit Fuchs-van de Graaf shift bound on |Delta pH|."""
    S_ref = compute_sector_integrals(
        aL, cfg["N"], cfg["Lambda"],
        nl=q_ref["nl"], nk=q_ref["nk"], kmax_fac=q_ref["kmax_fac"],
        lspan=q_ref["lspan"], k_chunk=q_ref["k_chunk"]
    )
    al, alp, be, bep, nU = overlaps_from_sectors(S_ref, mag, phase)
    se_ref, ss_ref = covariance_pair(al, alp, be, bep, nU, cfg["s"])

    max_dsig_e = float(np.max(np.abs(se_ref - sig_e_prod)))
    max_dsig_s = float(np.max(np.abs(ss_ref - sig_s_prod)))
    _, omF_e = fidelity_mpmath(sig_e_prod, se_ref, dps=50)
    _, omF_s = fidelity_mpmath(sig_s_prod, ss_ref, dps=50)
    fvg_bound_dp = 0.5 * (math.sqrt(omF_e) + math.sqrt(omF_s))

    # Observed pH shift at moderate-to-high cutoff
    nm_cmp = min(nmax_obs, 3000)
    p_prod_cmp = exact_projection_helstrom(sig_e_prod, sig_s_prod, nm_cmp)["pH"]
    p_ref_cmp = exact_projection_helstrom(se_ref, ss_ref, nm_cmp)["pH"]
    obs_dp = abs(p_ref_cmp - p_prod_cmp)

    return {
        "config_id": cfg["id"],
        "N": cfg["N"],
        "Lambda": cfg["Lambda"],
        "s": cfg["s"],
        "point_label": label,
        "aL": aL,
        "mag": mag,
        "phase": phase,
        "max_dsig_ent": max_dsig_e,
        "max_dsig_sep": max_dsig_s,
        "fvg_bound_dp": fvg_bound_dp,
        "obs_dp_at_nmax": obs_dp,
        "nmax_cmp": nm_cmp,
    }


# ============================================================================
# 6. Main Driver
# ============================================================================

def main():
    t_all_start = time.perf_counter()
    with open(PARAMS_PATH, "r", encoding="utf-8") as f:
        params = json.load(f)

    q_screen = params["quadrature"]["screen"]
    q_prod = params["quadrature"]["production"]
    q_ref = params["quadrature"]["refined"]
    aL_grid = build_aL_screen_grid(params["screen_grid"]["aL_segments"])

    print("=" * 84)
    print("TASK T3 — ROBUSTNESS IN (N, Lambda, s)  [Reviewer G, Producer]")
    print("=" * 84)

    # ------------------------------------------------------------------------
    # Step 0: Self-validation of Bargmann Fock engine & baseline controls
    # ------------------------------------------------------------------------
    print("\n[Step 0] Validating Bargmann exact-projection engine vs padded expm & baseline controls...")
    controls = params["baseline"]["reference_controls"]
    control_rows = []
    for ctrl_name, ctrl in controls.items():
        S_c = compute_sector_integrals(
            ctrl["aL"], 6.0, 0.5,
            nl=q_prod["nl"], nk=q_prod["nk"], kmax_fac=q_prod["kmax_fac"],
            lspan=q_prod["lspan"], k_chunk=q_prod["k_chunk"]
        )
        al, alp, be, bep, nU = overlaps_from_sectors(S_c, ctrl["mag"], ctrl["phase"])
        se, ss = covariance_pair(al, alp, be, bep, nU, 3.0)
        F_c = fidelity_scalar(se, ss)
        Q_c, _ = gaussian_qcb(se, ss, ngrid=params["screen_grid"]["qcb_t_grid"])
        if ctrl_name == "L1":
            diff_expm, diff_cov = validate_bargmann_against_expm(se, nmax=200, pad=500)
            print(f"  Bargmann vs padded expm (L1, nmax=200): max|drho|={diff_expm:.2e}, cov_err={diff_cov:.2e}")
            assert diff_expm < 1e-12, f"Bargmann vs expm mismatch: {diff_expm}"
        res_c = exact_projection_helstrom(se, ss, 3000)
        err_vs_ref = abs(res_c["pH"] - ctrl["expected_pH"])
        print(
            f"  Control {ctrl_name:3s} (aL={ctrl['aL']:.7f}, mag={ctrl['mag']:.7f}, phase={ctrl['phase']:.6f}): "
            f"pH={res_c['pH']:.12f} (ref={ctrl['expected_pH']:.12f}, diff={err_vs_ref:.2e}, "
            f"cert_hw={res_c['cert_hw_markov']:.2e}, F={F_c:.8f}, QCB/2={0.5*Q_c:.8f})"
        )
        assert err_vs_ref < 1e-7, f"Baseline control {ctrl_name} mismatch: {err_vs_ref}"
        control_rows.append({
            "control_id": ctrl_name,
            "aL": ctrl["aL"], "mag": ctrl["mag"], "phase": ctrl["phase"],
            "F": F_c, "QCB_half": 0.5 * Q_c, "pH_nmax3000": res_c["pH"],
            "ref_pH": ctrl["expected_pH"], "abs_diff_vs_ref": err_vs_ref,
            "trace_ent": res_c["trace_ent"], "trace_sep": res_c["trace_sep"],
            "cert_hw_markov": res_c["cert_hw_markov"],
        })

    # ------------------------------------------------------------------------
    # Step 1: Precompute screening sector integrals per unique (N, Lambda)
    # ------------------------------------------------------------------------
    unique_NL = []
    for cfg in params["configurations"]:
        key = (cfg["N"], cfg["Lambda"])
        if key not in unique_NL:
            unique_NL.append(key)

    sector_caches = {}
    print(f"\n[Step 1] Precomputing geometric-grid sector integrals for {len(unique_NL)} unique (N, Lambda) pairs x {len(aL_grid)} aL points...")
    for (N_v, L_v) in unique_NL:
        t0 = time.perf_counter()
        sector_caches[(N_v, L_v)] = precompute_screen_sectors(N_v, L_v, aL_grid, q_screen)
        print(f"  Cached (N={N_v}, Lambda={L_v}) in {time.perf_counter() - t0:.1f}s")

    # ------------------------------------------------------------------------
    # Step 2: Run full T3 protocol for all 7 configurations
    # ------------------------------------------------------------------------
    results_rows = []
    screen_rows = []
    fock_rows = []
    quad_rows = []

    for cfg in params["configurations"]:
        cid = cfg["id"]
        N_v, L_v, s_v = cfg["N"], cfg["Lambda"], cfg["s"]
        print("\n" + "-" * 84)
        print(f"Configuration {cid}: N={N_v}, Lambda={L_v}, s={s_v} (varied: {cfg['varied']})")
        print("-" * 84)

        # 2a. Source working point (mag=1, phase=0, aL minimizing F)
        t0 = time.perf_counter()
        a_src, S_src, F_src = find_source_working_point(
            N_v, L_v, s_v, q_screen, q_prod,
            sector_cache=sector_caches[(N_v, L_v)], aL_grid=aL_grid
        )
        al_s, alp_s, be_s, bep_s, nU_src = overlaps_from_sectors(S_src, 1.0, 0.0)
        sig_e_src, sig_s_src = covariance_pair(al_s, alp_s, be_s, bep_s, nU_src, s_v)
        phys_e_src = check_covariance_physicality(sig_e_src)
        phys_s_src = check_covariance_physicality(sig_s_src)
        assert phys_e_src["physical"] and phys_s_src["physical"], f"{cid}: non-physical source covariance!"
        Q_src, t_qcb_src = gaussian_qcb(sig_e_src, sig_s_src, ngrid=params["screen_grid"]["qcb_t_grid"])
        print(f"  [Source] aL_src={a_src:.6f}, F={F_src:.8f}, QCB/2={0.5*Q_src:.8f}, nU={nU_src:.6f} ({time.perf_counter()-t0:.1f}s)")

        # 2b. Two-sector covariance screen + wrapped refinement
        t0 = time.perf_counter()
        scr = screen_and_refine_two_sector(cfg, sector_caches[(N_v, L_v)], aL_grid, params)
        best = scr["best_candidate"]
        best_F = scr["best_F_candidate"]
        best_Q = scr["best_QCB_candidate"]
        phys_e_b = check_covariance_physicality(best["sig_e"])
        phys_s_b = check_covariance_physicality(best["sig_s"])
        assert phys_e_b["physical"] and phys_s_b["physical"], f"{cid}: non-physical candidate covariance!"
        print(
            f"  [Best Screened Candidate] aL={best['aL']:.6f}, mag={best['mag']:.6f}, phase={best['phase']:+.6f} "
            f"| F={best['F']:.8f}, QCB/2={best['QCB_half']:.8f}, status={best['boundary_status']} ({time.perf_counter()-t0:.1f}s)"
        )

        # Record all distinct finalists in screen summary
        for rank_i, fin in enumerate(scr["finalists"], start=1):
            screen_rows.append({
                "config_id": cid, "N": N_v, "Lambda": L_v, "s": s_v,
                "finalist_rank": rank_i,
                "seed_kind": fin["seed_kind"],
                "aL": fin["aL"], "mag": fin["mag"], "phase": fin["phase"],
                "F": fin["F"], "QCB_half": fin["QCB_half"],
                "pH_rank": fin["pH_rank"], "nmax_rank": fin["nmax_rank"],
                "is_selected": bool(fin is best),
                "is_interior": bool(best["is_interior"]) if (fin is best) else "",
                "boundary_status": best["boundary_status"] if (fin is best) else "",
                "phase_prof_minus": best["phase_prof_F"]["minus"] if (fin is best) else "",
                "phase_prof_center": best["phase_prof_F"]["center"] if (fin is best) else "",
                "phase_prof_plus": best["phase_prof_F"]["plus"] if (fin is best) else "",
                "mag_prof_minus": best["mag_prof_F"]["minus"] if (fin is best) else "",
                "mag_prof_center": best["mag_prof_F"]["center"] if (fin is best) else "",
                "mag_prof_plus": best["mag_prof_F"]["plus"] if (fin is best) else "",
            })

        # 2c. Converged direct truncated-Fock Helstrom error at Source and Best Screened Candidate
        print("  [Fock Convergence - Source]")
        src_fock_seq, src_fock_fin = converge_fock_point(sig_e_src, sig_s_src, F_src, Q_src, label=f"{cid}_SRC")
        for r in src_fock_seq:
            print(
                f"    nmax={r['nmax']:5d}: pH={r['pH']:.10f}, tr=({r['trace_ent']:.8f},{r['trace_sep']:.8f}), "
                f"hw_exact={r['cert_hw_exact_tail']:.2e}, hw_markov={r['cert_hw_markov']:.2e}, t={r['wall_s']:.2f}s"
            )
            fock_rows.append({"config_id": cid, "N": N_v, "Lambda": L_v, "s": s_v, "point_label": "SOURCE", **r})

        print("  [Fock Convergence - Best Screened Candidate]")
        best_fock_seq, best_fock_fin = converge_fock_point(best["sig_e"], best["sig_s"], best["F"], best["QCB"], label=f"{cid}_BEST")
        for r in best_fock_seq:
            print(
                f"    nmax={r['nmax']:5d}: pH={r['pH']:.10f}, tr=({r['trace_ent']:.8f},{r['trace_sep']:.8f}), "
                f"hw_exact={r['cert_hw_exact_tail']:.2e}, hw_markov={r['cert_hw_markov']:.2e}, t={r['wall_s']:.2f}s"
            )
            fock_rows.append({"config_id": cid, "N": N_v, "Lambda": L_v, "s": s_v, "point_label": "BEST_CANDIDATE", **r})

        # 2d. 2x Quadrature & UV-range refinement cross-check
        qchk_src = quadrature_check_point(
            cfg, "SOURCE", a_src, 1.0, 0.0,
            sig_e_src, sig_s_src, src_fock_fin["pH"], src_fock_fin["nmax"], q_ref
        )
        qchk_best = quadrature_check_point(
            cfg, "BEST_CANDIDATE", best["aL"], best["mag"], best["phase"],
            best["sig_e"], best["sig_s"], best_fock_fin["pH"], best_fock_fin["nmax"], q_ref
        )
        quad_rows.extend([qchk_src, qchk_best])
        print(
            f"  [Quadrature 2x Check] SRC: FvG_dp<={qchk_src['fvg_bound_dp']:.2e} (obs={qchk_src['obs_dp_at_nmax']:.2e}) | "
            f"BEST: FvG_dp<={qchk_best['fvg_bound_dp']:.2e} (obs={qchk_best['obs_dp_at_nmax']:.2e})"
        )

        # 2e. Relative improvement
        pH_src = src_fock_fin["pH"]
        pH_best = best_fock_fin["pH"]
        rel_imp_pct = 100.0 * (pH_src - pH_best) / pH_src
        print(f"  >>> SUMMARY {cid}: pH_src={pH_src:.8f} -> pH_best={pH_best:.8f} | improvement={rel_imp_pct:.2f}% | {best['boundary_status']}")

        results_rows.append({
            "config_id": cid,
            "varied": cfg["varied"],
            "N": N_v,
            "Lambda": L_v,
            "s": s_v,
            # Source point
            "src_aL": a_src,
            "src_nU": nU_src,
            "src_F": F_src,
            "src_QCB_half": 0.5 * Q_src,
            "src_FvG_lo": 0.5 * (1.0 - math.sqrt(max(0.0, 1.0 - F_src))),
            "src_FvG_hi": 0.5 * math.sqrt(F_src),
            "src_pH": pH_src,
            "src_nmax": src_fock_fin["nmax"],
            "src_trace_ent": src_fock_fin["trace_ent"],
            "src_trace_sep": src_fock_fin["trace_sep"],
            "src_delta_pH_nmax": src_fock_fin["delta_pH_prev_nmax"],
            "src_cert_hw_exact": src_fock_fin["cert_hw_exact_tail"],
            "src_cert_hw_markov": src_fock_fin["cert_hw_markov"],
            "src_quad_fvg_bound": qchk_src["fvg_bound_dp"],
            "src_lam_max": max(phys_e_src["lam_max"], phys_s_src["lam_max"]),
            "src_nu_ent": phys_e_src["nu"],
            "src_nu_sep": phys_s_src["nu"],
            # Best screened candidate
            "best_aL": best["aL"],
            "best_mag": best["mag"],
            "best_phase": best["phase"],
            "best_nU": best["nU"],
            "best_F": best["F"],
            "best_QCB_half": best["QCB_half"],
            "best_FvG_lo": 0.5 * (1.0 - math.sqrt(max(0.0, 1.0 - best["F"]))),
            "best_FvG_hi": 0.5 * math.sqrt(best["F"]),
            "best_pH": pH_best,
            "best_nmax": best_fock_fin["nmax"],
            "best_trace_ent": best_fock_fin["trace_ent"],
            "best_trace_sep": best_fock_fin["trace_sep"],
            "best_delta_pH_nmax": best_fock_fin["delta_pH_prev_nmax"],
            "best_cert_hw_exact": best_fock_fin["cert_hw_exact_tail"],
            "best_cert_hw_markov": best_fock_fin["cert_hw_markov"],
            "best_quad_fvg_bound": qchk_best["fvg_bound_dp"],
            "best_lam_max": max(phys_e_b["lam_max"], phys_s_b["lam_max"]),
            "best_nu_ent": phys_e_b["nu"],
            "best_nu_sep": phys_s_b["nu"],
            # F-screen vs QCB-screen reference locations
            "best_F_aL": best_F["aL"],
            "best_F_mag": best_F["mag"],
            "best_F_phase": best_F["phase"],
            "best_QCB_aL": best_Q["aL"],
            "best_QCB_mag": best_Q["mag"],
            "best_QCB_phase": best_Q["phase"],
            # Headline comparison & domain interiority
            "abs_improvement": pH_src - pH_best,
            "rel_improvement_pct": rel_imp_pct,
            "is_interior": best["is_interior"],
            "boundary_status": best["boundary_status"],
        })

    # ------------------------------------------------------------------------
    # Step 3: Write CSV outputs & JSON summary
    # ------------------------------------------------------------------------
    def write_csv(path, rows):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    write_csv(HERE / "G_T3_RESULTS.csv", results_rows)
    write_csv(HERE / "G_T3_SCREEN_SUMMARY.csv", screen_rows)
    write_csv(HERE / "G_T3_FOCK_CONVERGENCE.csv", fock_rows)
    write_csv(HERE / "G_T3_QUADRATURE_CHECK.csv", quad_rows)

    total_wall = time.perf_counter() - t_all_start
    meta = {
        "total_wall_seconds": total_wall,
        "controls": control_rows,
        "results": results_rows,
    }
    with open(HERE / "G_T3_SUMMARY.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)

    print("\n" + "=" * 84)
    print(f"TASK T3 COMPUTATION COMPLETE in {total_wall:.1f}s")
    print("=" * 84)
    for r in results_rows:
        print(
            f"{r['config_id']:17s} | src_aL={r['src_aL']:7.3f} pH_src={r['src_pH']:.6f} | "
            f"best=({r['best_aL']:6.3f},{r['best_mag']:5.3f},{r['best_phase']:+6.3f}) pH_best={r['best_pH']:.6f} | "
            f"imp={r['rel_improvement_pct']:6.2f}% | {r['boundary_status']}"
        )


if __name__ == "__main__":
    main()
