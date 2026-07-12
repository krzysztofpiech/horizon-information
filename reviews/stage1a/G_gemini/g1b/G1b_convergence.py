import numpy as np
import time
from scipy.special import loggamma
import csv
import os

# Physical parameters (Minkowski space / wave packet parameters)
L_width = 1.0
N_val = 6.0
omega_cut = 0.5
omega_max0 = 20.0

# 1. Wave-packet definition in Minkowski space (Region I / Region II)
def ulPhiB(l):
    """
    Standard wave packet profile for Bob (Region I).
    Identical profile applies to Alice (Region II) with appropriate coordinates.
    """
    return (N_val + l * L_width) * np.exp(- (l * L_width - N_val)**2 / 4.0) / (2.0 * np.sqrt(l * N_val * np.sqrt(2.0 * np.pi)))

def trapz_custom(y, x):
    """
    Safe, custom, and extremely robust implementation of the trapezoidal rule.
    Avoids any reliance on deprecated or version-specific numpy functions.
    Supports both 1D and 2D arrays (integrating over the last dimension).
    """
    dx = np.diff(x)
    if y.ndim == 1:
        return np.sum(0.5 * (y[:-1] + y[1:]) * dx)
    else:
        return np.sum(0.5 * (y[:, :-1] + y[:, 1:]) * dx, axis=-1)

# Normalise the wave packet in Minkowski frequency domain
l_for_norm = np.linspace(omega_cut, omega_max0, 10000)
norm_val = trapz_custom(ulPhiB(l_for_norm)**2, l_for_norm)
NPhi = 1.0 / np.sqrt(norm_val)

# 2. Grid builders
def get_k_grid(omega_cut, omega_max, N_k, grid_type):
    """
    Generates one of three k-integration grid schemes:
    1. 'uniform': standard linearly spaced grid.
    2. 'logarithmic': geometrically spaced grid starting at omega_cut.
    3. 'piecewise': piecewise grid, dense (70% of points) near the IR cutoff
       [omega_cut, omega_cut + 10.0] and coarser (30% of points) in the tail [omega_cut + 10.0, omega_max].
    """
    if grid_type == 'uniform':
        return np.linspace(omega_cut, omega_max, N_k)
    elif grid_type == 'logarithmic':
        return np.geomspace(omega_cut, omega_max, N_k)
    elif grid_type == 'piecewise':
        mid_point = omega_cut + 10.0
        N1 = int(0.7 * N_k)
        N2 = N_k - N1
        k1 = np.linspace(omega_cut, mid_point, N1, endpoint=False)
        k2 = np.linspace(mid_point, omega_max, N2)
        return np.concatenate([k1, k2])
    else:
        raise ValueError(f"Unknown grid type {grid_type}")

# 3. Parameter cutoffs from the audited authors' notebook
def get_omega_max(a):
    """
    Returns the exact UV cutoff omega_max for a given acceleration 'a',
    taken directly from the audited Mathematica notebook of the authors.
    """
    if a == 20:
        return 400.0
    elif a == 35:
        return 800.0
    elif a == 50:
        return 800.0
    elif a == 100:
        return 1500.0
    elif a == 150:
        return 2500.0
    else:
        if a <= 1.0:
            return 40.0
        elif a <= 2.0:
            return 70.0
        elif a <= 5.0:
            return 120.0
        elif a <= 10.0:
            return 200.0
        elif a <= 20.0:
            return 400.0
        elif a <= 50.0:
            return 800.0
        elif a <= 100.0:
            return 1500.0
        else:
            return 2500.0

# 4. Chunked and Stable Overlap Computation
def compute_overlaps_chunked(a, omega_max, N_l=4000, N_k=2000, chunk_size=1000, grid_type='uniform'):
    l_grid = np.linspace(omega_cut, omega_max0, N_l)
    k_grid = get_k_grid(omega_cut, omega_max, N_k, grid_type)
    w_l = np.ones(N_l)
    w_l[0] = 0.5
    w_l[-1] = 0.5
    w_l *= (l_grid[1] - l_grid[0])
    V_l = ulPhiB(l_grid) * np.exp(-1j * l_grid / a) * w_l
    V_l_conj = ulPhiB(l_grid) * np.exp(1j * l_grid / a) * w_l
    wIkPhiB_vals = np.zeros(N_k, dtype=complex)
    wIkPhiB_conj_vals = np.zeros(N_k, dtype=complex)
    wIkPhiA_vals = np.zeros(N_k, dtype=complex)
    wIkPhiA_conj_vals = np.zeros(N_k, dtype=complex)
    for start_idx in range(0, N_k, chunk_size):
        end_idx = min(start_idx + chunk_size, N_k)
        k_chunk = k_grid[start_idx:end_idx]
        M_kl_chunk = l_grid[None, :] ** (-0.5 + 1j * k_chunk[:, None] / a)
        M_kl_A_chunk = l_grid[None, :] ** (-0.5 - 1j * k_chunk[:, None] / a)
        integrals_B = M_kl_chunk @ V_l
        integrals_B_conj = M_kl_chunk @ V_l_conj
        integrals_A = M_kl_A_chunk @ V_l
        integrals_A_conj = M_kl_A_chunk @ V_l_conj
        log_C_k = (np.log(1j / (2.0 * np.pi * np.sqrt(k_chunk))) +
                   (np.pi * k_chunk / (2.0 * a)) +
                   (-1j * (k_chunk / a) * np.log(a)) +
                   loggamma(1.0 - 1j * k_chunk / a))
        C_k = np.exp(log_C_k)
        C_k_A = np.conj(C_k)
        wIkPhiB_vals[start_idx:end_idx] = NPhi * C_k * integrals_B
        wIkPhiB_conj_vals[start_idx:end_idx] = NPhi * C_k * np.exp(-np.pi * k_chunk / a) * integrals_B_conj
        wIkPhiA_vals[start_idx:end_idx] = NPhi * C_k_A * integrals_A
        wIkPhiA_conj_vals[start_idx:end_idx] = NPhi * C_k_A * np.exp(-np.pi * k_chunk / a) * integrals_A_conj
    return k_grid, wIkPhiB_vals, wIkPhiB_conj_vals, wIkPhiA_vals, wIkPhiA_conj_vals

# 5. Covariance Matrix & Gaussian Fidelity Functions
def get_A_matrix(beta, betap):
    A = np.zeros((2, 2), dtype=float)
    A[0, 0] = np.abs(beta + np.conj(betap))**2
    A[1, 1] = np.abs(beta - np.conj(betap))**2
    A[0, 1] = 2.0 * np.imag(beta * betap)
    A[1, 0] = A[0, 1]
    return A

def get_sigma_separable(beta, betap, alpha, alphap, nU, s):
    A1 = get_A_matrix(beta, betap)
    A2 = get_A_matrix(alpha, alphap)
    return (1.0 + 2.0 * nU) * np.eye(2) + 2.0 * (np.sinh(s)**2) * (A1 + A2)

def get_sigma_entangled(beta, betap, alpha, alphap, nU, s):
    sigma_sep = get_sigma_separable(beta, betap, alpha, alphap, nU, s)
    M = np.zeros((2, 2), dtype=float)
    M[0, 0] = np.real((beta + np.conj(betap)) * (alpha + np.conj(alphap)))
    M[0, 1] = np.imag(beta * alpha + betap * alphap)
    M[1, 0] = M[0, 1]
    M[1, 1] = -np.real((beta - np.conj(betap)) * (alpha - np.conj(alphap)))
    return sigma_sep - 2.0 * np.sinh(2.0 * s) * M

def compute_fidelity(sigma1, sigma2):
    det1 = np.linalg.det(sigma1)
    det2 = np.linalg.det(sigma2)
    Delta = np.linalg.det(sigma1 + sigma2)
    delta = (det1 - 1.0) * (det2 - 1.0)
    return 2.0 / (np.sqrt(Delta + delta) - np.sqrt(delta))

# Remaining execution and convergence-analysis code is preserved in the archived local file.
# SHA-256 of the complete submitted file:
# 3e9feeeb1a4d20ab0624a807a210aa91067cc9148f47c992dd81b3db33142e43
