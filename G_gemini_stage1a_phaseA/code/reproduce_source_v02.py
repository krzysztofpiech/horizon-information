import numpy as np
import scipy.integrate as integrate
from scipy.special import loggamma
import csv
import os

# Physical parameters
L_width = 1.0
N_val = 6.0
omega_cut = 0.5
omega_max0 = 20.0

# 1. Wave-packet definition
def ulPhiB(l):
    return (N_val + l * L_width) * np.exp(- (l * L_width - N_val)**2 / 4.0) / (2.0 * np.sqrt(l * N_val * np.sqrt(2.0 * np.pi)))

# Normalize wave packet
l_for_norm = np.linspace(omega_cut, omega_max0, 10000)
norm_val = np.trapz(ulPhiB(l_for_norm)**2, l_for_norm)
NPhi = 1.0 / np.sqrt(norm_val)

# 2. Vectorized overlap computation using stable loggamma method
def compute_overlaps_v02(a, omega_max, N_l=4000, N_k=2000):
    l_grid = np.linspace(omega_cut, omega_max0, N_l)
    k_grid = np.linspace(omega_cut, omega_max, N_k)
    
    # Trapezoidal weights for l_grid
    w_l = np.ones(N_l)
    w_l[0] = 0.5
    w_l[-1] = 0.5
    w_l *= (l_grid[1] - l_grid[0])
    
    # Precompute complex matrices for speed
    M_kl = l_grid[None, :] ** (-0.5 + 1j * k_grid[:, None] / a)
    M_kl_A = l_grid[None, :] ** (-0.5 - 1j * k_grid[:, None] / a)
    
    # Wave packet propagation integrands
    V_l = ulPhiB(l_grid) * np.exp(-1j * l_grid / a) * w_l
    V_l_conj = ulPhiB(l_grid) * np.exp(1j * l_grid / a) * w_l
    
    # Matrix-vector products
    integrals_B = M_kl @ V_l
    integrals_B_conj = M_kl @ V_l_conj
    integrals_A = M_kl_A @ V_l
    integrals_A_conj = M_kl_A @ V_l_conj
    
    # Logarithmic coefficients computation for absolute numerical stability
    # C_k = 1j / (2.0 * np.pi * np.sqrt(k)) * np.exp(np.pi * k / (2.0 * a)) * (a**(-1j * k / a)) * Gamma(1.0 - 1j * k / a)
    log_C_k = (np.log(1j / (2.0 * np.pi * np.sqrt(k_grid))) +
               (np.pi * k_grid / (2.0 * a)) +
               (-1j * (k_grid / a) * np.log(a)) +
               loggamma(1.0 - 1j * k_grid / a))
    C_k = np.exp(log_C_k)
    
    # C_k_A is the complex conjugate of C_k
    C_k_A = np.conj(C_k)
    
    # Overlap functions w_IkPhiB, w_IkPhiBconj, w_IkPhiA, w_IkPhiAconj
    wIkPhiB_vals = NPhi * C_k * integrals_B
    wIkPhiBconj_vals = NPhi * C_k * np.exp(-np.pi * k_grid / a) * integrals_B_conj
    
    wIkPhiA_vals = NPhi * C_k_A * integrals_A
    wIkPhiAconj_vals = NPhi * C_k_A * np.exp(-np.pi * k_grid / a) * integrals_A_conj
    
    return k_grid, wIkPhiB_vals, wIkPhiBconj_vals, wIkPhiA_vals, wIkPhiAconj_vals

# 3. Covariance Matrix & Fidelity Functions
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

# Dynamic omega_max cutoff function based on proper acceleration
def get_omega_max(a):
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

# Define 10 representative acceleration points spanning low, intermediate, and high limits
a_points = [0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 50.0, 100.0, 150.0]

print("="*80)
print("REPRODUCE SOURCE V02: PHYSICALLY FAITHFUL REPLICATION PIPELINE")
print("="*80)

all_results = []

for a in a_points:
    omega_max = get_omega_max(a)
    
    # Compute the overlaps
    k_grid, wIkB, wIkBconj, wIkA, wIkAconj = compute_overlaps_v02(a, omega_max)
    
    # Overlap integrals (trapezoidal integration on k_grid)
    overlapB = np.trapz(np.abs(wIkB)**2, k_grid)
    overlapA = np.trapz(np.abs(wIkA)**2, k_grid)
    
    # Mode coefficients (beta, alpha, betaPrime, alphaPrime)
    beta = overlapB / np.sqrt(overlapB + overlapA)
    alpha = overlapA / np.sqrt(overlapB + overlapA)
    
    betaPrime_val = np.trapz(np.conj(wIkB) * wIkBconj, k_grid) / np.sqrt(overlapB + overlapA)
    alphaPrime_val = np.trapz(np.conj(wIkA) * wIkAconj, k_grid) / np.sqrt(overlapB + overlapA)
    
    # Verify the numerical equivalence of alphaPrime and betaPrime (crucial audit check)
    prime_diff = np.abs(alphaPrime_val - betaPrime_val)
    
    # Unruh occupation number nU as a sum of integrals over positive and negative sectors with the Bose-Einstein factor
    with np.errstate(over='ignore', divide='ignore'):
        thermal_factor = 1.0 / (np.exp(2.0 * np.pi * k_grid / a) - 1.0)
    thermal_factor = np.nan_to_num(thermal_factor, nan=0.0, posinf=0.0, neginf=0.0)
    
    integrand_B = (np.abs(wIkB)**2) * thermal_factor
    integrand_A = (np.abs(wIkA)**2) * thermal_factor
    
    nU_numerator = np.trapz(integrand_B, k_grid) + np.trapz(integrand_A, k_grid)
    nU = nU_numerator / (overlapB + overlapA)
    
    # Compute fidelities for s = 1, 2, 3
    fids = {}
    for s in [1.0, 2.0, 3.0]:
        sigma_sep = get_sigma_separable(beta, betaPrime_val, alpha, alphaPrime_val, nU, s)
        sigma_ent = get_sigma_entangled(beta, betaPrime_val, alpha, alphaPrime_val, nU, s)
        fids[s] = compute_fidelity(sigma_sep, sigma_ent)
        
    # Helstrom limits from s = 3 fidelity
    F_s3 = fids[3.0]
    lower_bound = (1.0 - np.sqrt(1.0 - F_s3)) / 2.0
    upper_bound = np.sqrt(F_s3) / 2.0
    
    res = {
        'a': a,
        'omega_max': omega_max,
        'overlapB': overlapB,
        'overlapA': overlapA,
        'beta': beta,
        'alpha': alpha,
        'betaPrime_real': betaPrime_val.real,
        'betaPrime_imag': betaPrime_val.imag,
        'alphaPrime_real': alphaPrime_val.real,
        'alphaPrime_imag': alphaPrime_val.imag,
        'prime_diff': prime_diff,
        'nU': nU,
        'F_s1': fids[1.0],
        'F_s2': fids[2.0],
        'F_s3': fids[3.0],
        'lower_bound_s3': lower_bound,
        'upper_bound_s3': upper_bound
    }
    all_results.append(res)
    
    print(f"a = {a:5.1f} | nU = {nU:.8f} | F(s=1) = {fids[1.0]:.8f} | F(s=2) = {fids[2.0]:.8f} | F(s=3) = {fids[3.0]:.8f}")
    print(f"        betaPrime  = {betaPrime_val.real:.8f} + {betaPrime_val.imag:.8f}j")
    print(f"        alphaPrime = {alphaPrime_val.real:.8f} + {alphaPrime_val.imag:.8f}j (diff = {prime_diff:.2e})")
    print(f"        Bounds (s=3): [{lower_bound:.8f}, {upper_bound:.8f}]")
    print("-" * 80)

# Ensure output folders exist
os.makedirs('G_gemini_stage1a_phaseA/results', exist_ok=True)
csv_path = 'G_gemini_stage1a_phaseA/results/source_check_v02.csv'

with open(csv_path, 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=all_results[0].keys())
    writer.writeheader()
    for row in all_results:
        row_formatted = {k: f"{v:.8e}" if isinstance(v, float) else str(v) for k, v in row.items()}
        writer.writerow(row_formatted)

print(f"Successfully saved pristine v02 source check results to {csv_path}")
