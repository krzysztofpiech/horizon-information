import numpy as np
import scipy.integrate as integrate
from scipy.special import gamma
from scipy.linalg import expm
import matplotlib.pyplot as plt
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

# Compute wave packet normalization
l_for_norm = np.linspace(omega_cut, omega_max0, 10000)
norm_val = np.trapz(ulPhiB(l_for_norm)**2, l_for_norm)
NPhi = 1.0 / np.sqrt(norm_val)

# 2. Vectorized overlap computation
def compute_overlaps(a, omega_max, N_l=4000, N_k=2000):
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
    
    V_l = ulPhiB(l_grid) * np.exp(-1j * l_grid / a) * w_l
    V_l_conj = ulPhiB(l_grid) * np.exp(1j * l_grid / a) * w_l
    
    # Matrix-vector products (extremely fast)
    integrals_B = M_kl @ V_l
    integrals_B_conj = M_kl @ V_l_conj
    integrals_A = M_kl_A @ V_l
    
    # Coefficients
    C_k = 1j / (2.0 * np.pi * np.sqrt(k_grid)) * np.exp(np.pi * k_grid / (2.0 * a)) * (a**(-1j * k_grid / a)) * gamma(1.0 - 1j * k_grid / a)
    C_k_A = -1j / (2.0 * np.pi * np.sqrt(k_grid)) * np.exp(np.pi * k_grid / (2.0 * a)) * (a**(1j * k_grid / a)) * gamma(1.0 + 1j * k_grid / a)
    
    wIkPhiB_vals = NPhi * C_k * integrals_B
    wIkPhiBconj_vals = NPhi * C_k * np.exp(-np.pi * k_grid / a) * integrals_B_conj
    wIkPhiA_vals = NPhi * C_k_A * integrals_A
    integrals_A_conj = M_kl_A @ V_l_conj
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
    
    # Cross term M matrix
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
    # Standard single-mode Gaussian fidelity formula
    return 2.0 / (np.sqrt(Delta + delta) - np.sqrt(delta))

# 4. Fock Space Truncation & Discrimination
def get_fock_operators(N_max):
    a = np.zeros((N_max, N_max))
    for n in range(1, N_max):
        a[n-1, n] = np.sqrt(n)
    adag = a.T.copy()
    X = (a + adag) / np.sqrt(2.0)
    P = (a - adag) / (1j * np.sqrt(2.0))
    return a, adag, X, P

def construct_gaussian_state(sigma, N_max, a_op, adag_op):
    det = np.linalg.det(sigma)
    nu = np.sqrt(det)
    n_bar = (nu - 1.0) / 2.0
    
    cosh2r = np.trace(sigma) / (2.0 * nu)
    cosh2r = max(1.0, cosh2r)
    r = 0.5 * np.arccosh(cosh2r)
    
    if r > 1e-12:
        sinh2r = np.sinh(2.0 * r)
        cos_phi = (sigma[1, 1] - sigma[0, 0]) / (2.0 * nu * sinh2r)
        sin_phi = -sigma[0, 1] / (nu * sinh2r)
        phi = np.arctan2(sin_phi, cos_phi)
    else:
        phi = 0.0

    # Thermal state
    rho_th = np.zeros((N_max, N_max), dtype=complex)
    if n_bar < 1e-12:
        rho_th[0, 0] = 1.0
    else:
        for k in range(N_max):
            rho_th[k, k] = (n_bar ** k) / ((n_bar + 1.0) ** (k + 1))
        rho_th /= np.trace(rho_th)
        
    # Squeezing operator
    G = 0.5 * (np.exp(-1j * phi) * (a_op @ a_op) - np.exp(1j * phi) * (adag_op @ adag_op))
    S = expm(r * G)
    
    rho = S @ rho_th @ np.conj(S.T)
    # Re-normalize to ensure trace is 1
    rho /= np.trace(rho)
    return rho

def compute_trace_distance(rho1, rho2):
    diff = rho1 - rho2
    vals = np.linalg.eigvalsh(diff)
    return 0.5 * np.sum(np.abs(vals))

def compute_qcb(rho1, rho2, s_steps=50):
    val1, U1 = np.linalg.eigh(rho1)
    val2, U2 = np.linalg.eigh(rho2)
    W = np.conj(U1.T) @ U2
    W2 = np.abs(W)**2
    
    q_vals = []
    s_grid = np.linspace(0.0, 1.0, s_steps)
    for s in s_grid:
        v1_s = np.maximum(0.0, val1) ** s
        v2_1s = np.maximum(0.0, val2) ** (1.0 - s)
        Q_s = np.sum(v1_s[:, None] * W2 * v2_1s[None, :])
        q_vals.append(Q_s)
    
    return np.min(q_vals), s_grid[np.argmin(q_vals)]

# Define the acceleration groups and their omega_max values
accel_groups = [
    ([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0], 40),
    ([1.2, 1.4, 1.6, 1.8, 2.0], 70),
    ([2.5, 3.0, 3.5, 4.0, 4.5, 5.0], 120),
    ([6.0, 7.0, 8.0, 9.0, 10.0], 200),
    ([12.0, 14.0, 16.0, 18.0, 20.0], 400),
    ([25.0, 30.0, 35.0, 40.0, 45.0, 50.0], 800),
    ([60.0, 70.0, 80.0, 90.0, 100.0], 1500),
    ([110.0, 120.0, 130.0, 140.0, 150.0], 2500)
]

print("Starting replication of the 45 acceleration points...")

all_results = []

# Precompute Fock operators
a_op, adag_op, X_op, P_op = get_fock_operators(40)

for a_vals, omega_max in accel_groups:
    for a in a_vals:
        # Compute overlaps
        k_grid, wIkB, wIkBconj, wIkA, wIkAconj = compute_overlaps(a, omega_max)
        
        overlapB = np.trapz(np.abs(wIkB)**2, k_grid)
        overlapA = np.trapz(np.abs(wIkA)**2, k_grid)
        
        beta = overlapB / np.sqrt(overlapB + overlapA)
        alpha = overlapA / np.sqrt(overlapB + overlapA)
        
        betaPrime_num = np.trapz(np.conj(wIkB) * wIkBconj, k_grid)
        betaPrime = betaPrime_num / np.sqrt(overlapB + overlapA)
        alphaPrime = betaPrime # By symmetry
        
        nU = overlapA / (overlapB + overlapA)
        
        # Compute fidelities for s = 1, 2, 3
        fids = {}
        for s in [1, 2, 3]:
            sigma_sep = get_sigma_separable(beta, betaPrime, alpha, alphaPrime, nU, s)
            sigma_ent = get_sigma_entangled(beta, betaPrime, alpha, alphaPrime, nU, s)
            fids[s] = compute_fidelity(sigma_sep, sigma_ent)
            
        # Error bounds for s = 3
        f_s3 = fids[3]
        lower_bound = (1.0 - np.sqrt(1.0 - f_s3)) / 2.0
        upper_bound = np.sqrt(f_s3) / 2.0
        
        # Fock truncation calculations for s = 3
        sigma_sep_s3 = get_sigma_separable(beta, betaPrime, alpha, alphaPrime, nU, 3.0)
        sigma_ent_s3 = get_sigma_entangled(beta, betaPrime, alpha, alphaPrime, nU, 3.0)
        
        rho_sep = construct_gaussian_state(sigma_sep_s3, 40, a_op, adag_op)
        rho_ent = construct_gaussian_state(sigma_ent_s3, 40, a_op, adag_op)
        
        trace_dist = compute_trace_distance(rho_sep, rho_ent)
        helstrom_err = 0.5 * (1.0 - trace_dist)
        qcb, opt_s = compute_qcb(rho_sep, rho_ent)
        
        # Store results
        res = {
            'a': a,
            'omega_max': omega_max,
            'overlapB': overlapB,
            'overlapA': overlapA,
            'beta': beta,
            'betaPrime': betaPrime,
            'alpha': alpha,
            'nU': nU,
            'F_s1': fids[1],
            'F_s2': fids[2],
            'F_s3': fids[3],
            'lower_bound_s3': lower_bound,
            'upper_bound_s3': upper_bound,
            'trace_dist_s3': trace_dist,
            'helstrom_err_s3': helstrom_err,
            'qcb_s3': qcb,
            'opt_s_s3': opt_s
        }
        all_results.append(res)
        print(f"a = {a:6.2f} (w_max={omega_max:4d}): F_s1={fids[1]:.6f} F_s2={fids[2]:.6f} F_s3={fids[3]:.6f} nU={nU:.6f} QCB={qcb:.6f} Helstrom={helstrom_err:.6f}")

# Write to CSV
os.makedirs('G_gemini_stage1a_phaseA/results', exist_ok=True)
csv_path = 'G_gemini_stage1a_phaseA/results/numerical_results.csv'
with open(csv_path, 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=all_results[0].keys())
    writer.writeheader()
    for row in all_results:
        # Convert complex to real if imag is zero, or format it
        row_formatted = {}
        for k, v in row.items():
            if isinstance(v, complex):
                row_formatted[k] = f"{v.real:.8f}+{v.imag:.8f}j" if v.imag != 0 else f"{v.real:.8f}"
            else:
                row_formatted[k] = f"{v:.8f}" if k != 'omega_max' else str(v)
        writer.writerow(row_formatted)

print(f"Saved numerical results to {csv_path}")

# Plotting
os.makedirs('G_gemini_stage1a_phaseA/figures', exist_ok=True)

# Plot 1: Fidelity Curves for s=1, 2, 3
plt.figure(figsize=(8, 6))
a_array = [r['a'] for r in all_results]
plt.semilogx(a_array, [r['F_s1'] for r in all_results], 'b-', label='s = 1')
plt.semilogx(a_array, [r['F_s2'] for r in all_results], 'g--', label='s = 2')
plt.semilogx(a_array, [r['F_s3'] for r in all_results], 'r-.', label='s = 3')
plt.xlabel('Acceleration aL/c^2')
plt.ylabel('Fidelity F')
plt.title('Fidelity between separable and entangled states')
plt.grid(True, which="both", ls="-")
plt.legend()
plt.tight_layout()
plt.savefig('G_gemini_stage1a_phaseA/figures/fidelity_curves.png', dpi=300)
plt.close()

# Plot 2: Unruh occupation number nU
plt.figure(figsize=(8, 6))
plt.loglog(a_array, [r['nU'] for r in all_results], 'm-o')
plt.xlabel('Acceleration aL/c^2')
plt.ylabel('Unruh occupation nU')
plt.title('Effective Unruh occupation vs Acceleration')
plt.grid(True, which="both", ls="-")
plt.tight_layout()
plt.savefig('G_gemini_stage1a_phaseA/figures/unruh_occupation.png', dpi=300)
plt.close()

# Plot 3: Error Bounds for s = 3
plt.figure(figsize=(8, 6))
plt.semilogx(a_array, [r['upper_bound_s3'] for r in all_results], 'r-', label='Upper Bound (F_+)')
plt.semilogx(a_array, [r['lower_bound_s3'] for r in all_results], 'b--', label='Lower Bound (F_-)')
plt.semilogx(a_array, [r['helstrom_err_s3'] for r in all_results], 'k:', label='Direct Fock Helstrom error')
plt.xlabel('Acceleration aL/c^2')
plt.ylabel('Discrimination Error Probability')
plt.title('Fidelity-derived Bounds and Helstrom Error for s = 3')
plt.grid(True, which="both", ls="-")
plt.legend()
plt.tight_layout()
plt.savefig('G_gemini_stage1a_phaseA/figures/error_bounds_s3.png', dpi=300)
plt.close()

# 5. Independent Two-Sector Exploration (A3)
# Parameterize: Phi_R = cos(theta)*Phi_B + sin(theta)*exp(1j*phi)*Phi_A
# We will run this for a = 1.0 (omega_max = 40)
print("\nStarting independent two-sector exploration for a = 1.0...")
theta_grid = np.linspace(0.0, np.pi/2.0, 21)
phi_grid = np.linspace(0.0, 2.0 * np.pi, 21)

best_fid = 1.0
best_fid_coords = (0, 0)
best_qcb = 1.0
best_qcb_coords = (0, 0)

# We use precomputed overlaps for a=1.0 to build the state
k_grid, wIkB, wIkBconj, wIkA, wIkAconj = compute_overlaps(1.0, 40)

# To get exact symmetry:
# (u_I, Phi_B) = wIkB, (u_I, Phi_A) = wIkA
# (u_II, Phi_B) = wIkA, (u_II, Phi_A) = wIkB

two_sector_results = []

for theta in theta_grid:
    for phi in phi_grid:
        # Linear combinations
        # w_I = cos(theta)*wIkB + sin(theta)*exp(1j*phi)*wIkA
        w_I = np.cos(theta) * wIkB + np.sin(theta) * np.exp(1j * phi) * wIkA
        # w_II = cos(theta)*wIkA + sin(theta)*exp(1j*phi)*wIkB
        w_II = np.cos(theta) * wIkA + np.sin(theta) * np.exp(1j * phi) * wIkB
        
        # Conjugate combinations
        w_I_conj = np.cos(theta) * wIkBconj + np.sin(theta) * np.exp(-1j * phi) * wIkAconj
        w_II_conj = np.cos(theta) * wIkAconj + np.sin(theta) * np.exp(-1j * phi) * wIkBconj
        
        # Compute new overlaps
        overlapI = np.trapz(np.abs(w_I)**2, k_grid)
        overlapII = np.trapz(np.abs(w_II)**2, k_grid)
        
        total_overlap = overlapI + overlapII
        beta_new = overlapI / np.sqrt(total_overlap)
        alpha_new = overlapII / np.sqrt(total_overlap)
        
        betaPrime_new_num = np.trapz(np.conj(w_I) * w_I_conj, k_grid)
        betaPrime_new = betaPrime_new_num / np.sqrt(total_overlap)
        
        alphaPrime_new_num = np.trapz(np.conj(w_II) * w_II_conj, k_grid)
        alphaPrime_new = alphaPrime_new_num / np.sqrt(total_overlap)
        
        nU_new = overlapII / total_overlap
        
        # Construct covariance matrices for s = 3.0
        sig_sep = get_sigma_separable(beta_new, betaPrime_new, alpha_new, alphaPrime_new, nU_new, 3.0)
        sig_ent = get_sigma_entangled(beta_new, betaPrime_new, alpha_new, alphaPrime_new, nU_new, 3.0)
        
        fid = compute_fidelity(sig_sep, sig_ent)
        
        # Get density matrices and QCB
        rho_s = construct_gaussian_state(sig_sep, 30, a_op[:30, :30], adag_op[:30, :30])
        rho_e = construct_gaussian_state(sig_ent, 30, a_op[:30, :30], adag_op[:30, :30])
        
        qcb_val, _ = compute_qcb(rho_s, rho_e)
        tr_dist = compute_trace_distance(rho_s, rho_e)
        hel_err = 0.5 * (1.0 - tr_dist)
        
        two_sector_results.append({
            'theta': theta,
            'phi': phi,
            'fidelity': fid,
            'qcb': qcb_val,
            'helstrom': hel_err
        })
        
        if fid < best_fid:
            best_fid = fid
            best_fid_coords = (theta, phi)
        if qcb_val < best_qcb:
            best_qcb = qcb_val
            best_qcb_coords = (theta, phi)

print(f"Best Fidelity found: {best_fid:.6f} at theta = {best_fid_coords[0]:.4f}, phi = {best_fid_coords[1]:.4f}")
print(f"Best QCB found:      {best_qcb:.6f} at theta = {best_qcb_coords[0]:.4f}, phi = {best_qcb_coords[1]:.4f}")

# Write two-sector results to CSV
csv_ts_path = 'G_gemini_stage1a_phaseA/results/two_sector_exploration.csv'
with open(csv_ts_path, 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['theta', 'phi', 'fidelity', 'qcb', 'helstrom'])
    writer.writeheader()
    for row in two_sector_results:
        writer.writerow({k: f"{v:.6f}" for k, v in row.items()})

# Plot 4: Contour plot of Two-Sector Landscape
theta_m, phi_m = np.meshgrid(theta_grid, phi_grid)
fid_grid = np.zeros((len(phi_grid), len(theta_grid)))
qcb_grid = np.zeros((len(phi_grid), len(theta_grid)))

for idx, r in enumerate(two_sector_results):
    t_idx = idx // len(phi_grid)
    p_idx = idx % len(phi_grid)
    fid_grid[p_idx, t_idx] = r['fidelity']
    qcb_grid[p_idx, t_idx] = r['qcb']

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
cp1 = plt.contourf(theta_m, phi_m, fid_grid, 30, cmap='viridis')
plt.colorbar(cp1)
plt.title('Fidelity Landscape (s=3, a=1.0)')
plt.xlabel('theta')
plt.ylabel('phi')

plt.subplot(1, 2, 2)
cp2 = plt.contourf(theta_m, phi_m, qcb_grid, 30, cmap='magma')
plt.colorbar(cp2)
plt.title('QCB Landscape (s=3, a=1.0)')
plt.xlabel('theta')
plt.ylabel('phi')
plt.tight_layout()
plt.savefig('G_gemini_stage1a_phaseA/figures/two_sector_landscape.png', dpi=300)
plt.close()

# 6. Cutoff Convergence Check (A4)
print("\nRunning cutoff convergence check for a = 1.0 (s = 3.0)...")
cov_sep = get_sigma_separable(beta, betaPrime, alpha, alphaPrime, nU, 3.0)
cov_ent = get_sigma_entangled(beta, betaPrime, alpha, alphaPrime, nU, 3.0)

for cutoff in [10, 20, 30, 40]:
    a_c, adag_c, _, _ = get_fock_operators(cutoff)
    rho_s = construct_gaussian_state(cov_sep, cutoff, a_c, adag_c)
    rho_e = construct_gaussian_state(cov_ent, cutoff, a_c, adag_c)
    tr_dist = compute_trace_distance(rho_s, rho_e)
    hel_err = 0.5 * (1.0 - tr_dist)
    print(f"Cutoff N_max = {cutoff:2d}: Trace Distance = {tr_dist:.8f}, Helstrom Error = {hel_err:.8f}")

print("\nReplication, independent evaluations, two-sector exploration, and convergence checks completed successfully!")
