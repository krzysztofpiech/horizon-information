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
        # Fallback mapping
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
    """
    Computes overlap integrals chunk-by-chunk over k to prevent memory bloat
    and construct only chunk_size x N_l matrices.
    
    Alice's sector is evaluated after the variable change q = -k > 0, which maps
    negative frequencies onto the positive grid q in [omega_cut, omega_max].
    This corresponds to using C_k_A = conj(C_k) and M_kl_A = conj(M_kl).
    """
    l_grid = np.linspace(omega_cut, omega_max0, N_l)
    k_grid = get_k_grid(omega_cut, omega_max, N_k, grid_type)
    
    # Trapezoidal weights for the l_grid integration
    w_l = np.ones(N_l)
    w_l[0] = 0.5
    w_l[-1] = 0.5
    w_l *= (l_grid[1] - l_grid[0])
    
    # Wave packet propagation integrands (Minkowski sector)
    V_l = ulPhiB(l_grid) * np.exp(-1j * l_grid / a) * w_l
    V_l_conj = ulPhiB(l_grid) * np.exp(1j * l_grid / a) * w_l
    
    # Pre-allocate output arrays of size N_k
    wIkPhiB_vals = np.zeros(N_k, dtype=complex)
    wIkPhiB_conj_vals = np.zeros(N_k, dtype=complex)
    wIkPhiA_vals = np.zeros(N_k, dtype=complex)
    wIkPhiA_conj_vals = np.zeros(N_k, dtype=complex)
    
    for start_idx in range(0, N_k, chunk_size):
        end_idx = min(start_idx + chunk_size, N_k)
        k_chunk = k_grid[start_idx:end_idx]
        
        # Compute projection matrices for this k-chunk
        M_kl_chunk = l_grid[None, :] ** (-0.5 + 1j * k_chunk[:, None] / a)
        M_kl_A_chunk = l_grid[None, :] ** (-0.5 - 1j * k_chunk[:, None] / a)
        
        # Perform extremely fast matrix-vector multiplications
        integrals_B = M_kl_chunk @ V_l
        integrals_B_conj = M_kl_chunk @ V_l_conj
        integrals_A = M_kl_A_chunk @ V_l
        integrals_A_conj = M_kl_A_chunk @ V_l_conj
        
        # Logarithmic prefactor formulation to ensure numerical stability
        log_C_k = (np.log(1j / (2.0 * np.pi * np.sqrt(k_chunk))) +
                   (np.pi * k_chunk / (2.0 * a)) +
                   (-1j * (k_chunk / a) * np.log(a)) +
                   loggamma(1.0 - 1j * k_chunk / a))
        C_k = np.exp(log_C_k)
        C_k_A = np.conj(C_k) # Conjugate coefficient for Alice sector
        
        # Store results for this chunk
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
    # Return single-mode Gaussian fidelity
    return 2.0 / (np.sqrt(Delta + delta) - np.sqrt(delta))

# 6. Run Configuration and Verification
def verify_chunk_size_invariance():
    """
    Verifies that chunked overlap computation yields results that are invariant under chunk size changes.
    Matches double precision tolerance.
    """
    print("--- Verifying chunk-size invariance ---")
    k_grid1, wB1, _, _, _ = compute_overlaps_chunked(35.0, 800.0, N_l=1000, N_k=1000, chunk_size=100, grid_type='uniform')
    k_grid2, wB2, _, _, _ = compute_overlaps_chunked(35.0, 800.0, N_l=1000, N_k=1000, chunk_size=500, grid_type='uniform')
    k_grid3, wB3, _, _, _ = compute_overlaps_chunked(35.0, 800.0, N_l=1000, N_k=1000, chunk_size=1000, grid_type='uniform')
    
    diff_12 = np.max(np.abs(wB1 - wB2))
    diff_23 = np.max(np.abs(wB2 - wB3))
    print(f"Max difference chunk size 100 vs 500: {diff_12:.2e}")
    print(f"Max difference chunk size 500 vs 1000: {diff_23:.2e}")
    assert diff_12 < 1e-13 and diff_23 < 1e-13, "ERROR: Chunk size invariance failed!"
    print("Chunk size invariance verified successfully!")

# Define the control points
a_points = [20, 35, 50, 100, 150]
grid_types = ['uniform', 'logarithmic', 'piecewise']
Nk_values = [2000, 4000, 8000]

print("="*80)
print("G1b: NUMERICAL CONVERGENCE REPLICATION SWEEP")
print("="*80)

verify_chunk_size_invariance()

results_list = []

# sweep over configurations
for a in a_points:
    omega_max = get_omega_max(a)
    print(f"\nEvaluating acceleration a = {a} (omega_max = {omega_max})")
    
    # Determine which N_l values to test based on the requirements
    # N_l = 4000 is the baseline. For a = 35 and a = 100, we also compare N_l = 2000, 4000, 8000.
    if a in [35, 100]:
        N_l_values = [2000, 4000, 8000]
    else:
        N_l_values = [4000]
        
    for N_l in N_l_values:
        for grid_type in grid_types:
            for N_k in Nk_values:
                # Use a standard chunk_size of 1000
                chunk_size = 1000
                
                t_start = time.perf_counter()
                
                # Compute overlaps
                k_grid, wB, wB_conj, wA, wA_conj = compute_overlaps_chunked(
                    a, omega_max, N_l=N_l, N_k=N_k, chunk_size=chunk_size, grid_type=grid_type
                )
                
                # Overlap integrals
                overlapB = trapz_custom(np.abs(wB)**2, k_grid)
                overlapA = trapz_custom(np.abs(wA)**2, k_grid)
                
                # Check for physical consistency
                if overlapB + overlapA <= 0:
                    print(f"Warning: Zero overlap for a={a}, grid={grid_type}, Nk={N_k}")
                    continue
                
                # Mode coefficients
                beta = overlapB / np.sqrt(overlapB + overlapA)
                alpha = overlapA / np.sqrt(overlapB + overlapA)
                
                betaPrime = trapz_custom(np.conj(wB) * wB_conj, k_grid) / np.sqrt(overlapB + overlapA)
                alphaPrime = trapz_custom(np.conj(wA) * wA_conj, k_grid) / np.sqrt(overlapB + overlapA)
                
                # Bose-Einstein distribution factor for Unruh thermal occupation number
                with np.errstate(over='ignore', divide='ignore'):
                    thermal_factor = 1.0 / (np.exp(2.0 * np.pi * k_grid / a) - 1.0)
                thermal_factor = np.nan_to_num(thermal_factor, nan=0.0, posinf=0.0, neginf=0.0)
                
                nU_numerator = trapz_custom(np.abs(wB)**2 * thermal_factor, k_grid) + trapz_custom(np.abs(wA)**2 * thermal_factor, k_grid)
                nU = nU_numerator / (overlapB + overlapA)
                
                # Compute determinants and fidelities for s = 1, 2, 3
                fids = {}
                det_sep = {}
                det_ent = {}
                for s in [1.0, 2.0, 3.0]:
                    sig_sep = get_sigma_separable(beta, betaPrime, alpha, alphaPrime, nU, s)
                    sig_ent = get_sigma_entangled(beta, betaPrime, alpha, alphaPrime, nU, s)
                    
                    det_sep[s] = np.linalg.det(sig_sep)
                    det_ent[s] = np.linalg.det(sig_ent)
                    fids[s] = compute_fidelity(sig_sep, sig_ent)
                
                t_end = time.perf_counter()
                runtime = t_end - t_start
                
                res = {
                    'a': a,
                    'N_l': N_l,
                    'N_k': N_k,
                    'grid_type': grid_type,
                    'chunk_size': chunk_size,
                    'overlapB': overlapB,
                    'overlapA': overlapA,
                    'beta': beta,
                    'alpha': alpha,
                    'betaPrime_real': betaPrime.real,
                    'betaPrime_imag': betaPrime.imag,
                    'alphaPrime_real': alphaPrime.real,
                    'alphaPrime_imag': alphaPrime.imag,
                    'nU': nU,
                    'F_s1': fids[1.0],
                    'F_s2': fids[2.0],
                    'F_s3': fids[3.0],
                    'det_sig_sep_s1': det_sep[1.0],
                    'det_sig_ent_s1': det_ent[1.0],
                    'det_sig_sep_s2': det_sep[2.0],
                    'det_sig_ent_s2': det_ent[2.0],
                    'det_sig_sep_s3': det_sep[3.0],
                    'det_sig_ent_s3': det_ent[3.0],
                    'runtime': runtime
                }
                results_list.append(res)
                print(f"  N_l={N_l:4d} | N_k={N_k:4d} | {grid_type:11s} | nU={nU:.6f} | F_s1={fids[1.0]:.6f} | F_s3={fids[3.0]:.6f} | t={runtime:.3f}s")

# Write to CSV
csv_path = 'G1b_convergence_results.csv'
headers = list(results_list[0].keys())
with open(csv_path, 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    for row in results_list:
        writer.writerow(row)

print(f"\nSaved sweep results to {csv_path}")

# 7. Automated Convergence Analysis
print("\n" + "="*80)
print("AUTOMATED CONVERGENCE AND CRITERIA CHECK")
print("="*80)

# We check convergence for each (a, grid_type) combinations
for a in a_points:
    print(f"\n--- Acceleration a = {a} ---")
    
    # We will look at N_l = 4000 baseline results for different grid types on k
    for grid_type in grid_types:
        # Find calculations for this a and grid_type with N_l = 4000
        matches = [r for r in results_list if r['a'] == a and r['grid_type'] == grid_type and r['N_l'] == 4000]
        if not matches:
            continue
            
        # Sort by N_k
        matches_sorted = sorted(matches, key=lambda x: x['N_k'])
        if len(matches_sorted) < 2:
            continue
            
        # Take the two finest (usually N_k = 4000 and N_k = 8000)
        c_second = matches_sorted[-2]
        c_finest = matches_sorted[-1]
        
        nU_second = c_second['nU']
        nU_finest = c_finest['nU']
        
        # relative change in nU
        if nU_finest > 0:
            nU_rel_change = abs(nU_finest - nU_second) / nU_finest
        else:
            nU_rel_change = abs(nU_finest - nU_second)
            
        # absolute change in fidelities
        F1_diff = abs(c_finest['F_s1'] - c_second['F_s1'])
        F2_diff = abs(c_finest['F_s2'] - c_second['F_s2'])
        F3_diff = abs(c_finest['F_s3'] - c_second['F_s3'])
        
        # physical consistency: covariance determinants >= 1.0 (with small tolerance)
        physicality_ok = True
        for s in [1.0, 2.0, 3.0]:
            det_sep = c_finest[f'det_sig_sep_s{int(s)}']
            det_ent = c_finest[f'det_sig_ent_s{int(s)}']
            if det_sep < 1.0 - 1e-11 or det_ent < 1.0 - 1e-11:
                physicality_ok = False
                
        # criteria check
        nU_ok = nU_rel_change < 5e-3
        fid_ok = F1_diff < 5e-4 and F2_diff < 5e-4 and F3_diff < 5e-4
        
        converged = nU_ok and fid_ok and physicality_ok
        
        status = "CONVERGED" if converged else "NOT CONVERGED"
        print(f"Grid: {grid_type:11s} (N_k {c_second['N_k']} -> {c_finest['N_k']}) | {status}")
        print(f"  rel d(nU):  {nU_rel_change:.2e} (Passed: {nU_ok})")
        print(f"  abs d(F1):  {F1_diff:.2e} | d(F2): {F2_diff:.2e} | d(F3): {F3_diff:.2e} (Passed: {fid_ok})")
        print(f"  Physical:   {physicality_ok} (det_sep={c_finest['det_sig_sep_s1']:.4f}, det_ent={c_finest['det_sig_ent_s1']:.4f})")

# Let's also check N_l convergence for a = 35 and a = 100 (using piecewise grid as representative)
print("\n--- N_l grid convergence at a = 35 and a = 100 (piecewise grid, N_k = 4000) ---")
for a in [35, 100]:
    matches = [r for r in results_list if r['a'] == a and r['grid_type'] == 'piecewise' and r['N_k'] == 4000]
    if not matches:
        continue
    # Sort by N_l
    matches_sorted = sorted(matches, key=lambda x: x['N_l'])
    if len(matches_sorted) < 2:
        continue
    c_second = matches_sorted[-2]
    c_finest = matches_sorted[-1]
    
    nU_second = c_second['nU']
    nU_finest = c_finest['nU']
    
    if nU_finest > 0:
        nU_rel_change = abs(nU_finest - nU_second) / nU_finest
    else:
        nU_rel_change = abs(nU_finest - nU_second)
        
    F1_diff = abs(c_finest['F_s1'] - c_second['F_s1'])
    F2_diff = abs(c_finest['F_s2'] - c_second['F_s2'])
    F3_diff = abs(c_finest['F_s3'] - c_second['F_s3'])
    
    nU_ok = nU_rel_change < 5e-3
    fid_ok = F1_diff < 5e-4 and F2_diff < 5e-4 and F3_diff < 5e-4
    
    print(f"a = {a:3d} (N_l {c_second['N_l']} -> {c_finest['N_l']}):")
    print(f"  rel d(nU):  {nU_rel_change:.2e} (Passed: {nU_ok})")
    print(f"  abs d(F1):  {F1_diff:.2e} | d(F2): {F2_diff:.2e} | d(F3): {F3_diff:.2e} (Passed: {fid_ok})")
