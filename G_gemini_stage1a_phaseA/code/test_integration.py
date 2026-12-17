import numpy as np
import scipy.integrate as integrate
from scipy.special import gamma

L_width = 1.0
N_val = 6.0
omega_cut = 0.5
omega_max0 = 20.0
a = 1.0
omega_max = 40.0

def ulPhiB(l):
    return (N_val + l * L_width) * np.exp(- (l * L_width - N_val)**2 / 4.0) / (2.0 * np.sqrt(l * N_val * np.sqrt(2.0 * np.pi)))

# Compute NPhi
l_for_norm = np.linspace(omega_cut, omega_max0, 5000)
norm_val = np.trapz(ulPhiB(l_for_norm)**2, l_for_norm)
NPhi = 1.0 / np.sqrt(norm_val)

N_l = 4000
N_k = 2000

l_grid = np.linspace(omega_cut, omega_max0, N_l)
k_grid = np.linspace(omega_cut, omega_max, N_k)

# Trapezoidal weights for l_grid
w_l = np.ones(N_l)
w_l[0] = 0.5
w_l[-1] = 0.5
w_l *= (l_grid[1] - l_grid[0])

# Complex matrices
M_kl = l_grid[None, :] ** (-0.5 + 1j * k_grid[:, None] / a)
M_kl_A = l_grid[None, :] ** (-0.5 - 1j * k_grid[:, None] / a)

V_l = ulPhiB(l_grid) * np.exp(-1j * l_grid / a) * w_l
V_l_conj = ulPhiB(l_grid) * np.exp(1j * l_grid / a) * w_l

integrals_B = M_kl @ V_l
integrals_B_conj = M_kl @ V_l_conj
integrals_A = M_kl_A @ V_l

C_k = 1j / (2.0 * np.pi * np.sqrt(k_grid)) * np.exp(np.pi * k_grid / (2.0 * a)) * (a**(-1j * k_grid / a)) * gamma(1.0 - 1j * k_grid / a)
C_k_A = -1j / (2.0 * np.pi * np.sqrt(k_grid)) * np.exp(np.pi * k_grid / (2.0 * a)) * (a**(1j * k_grid / a)) * gamma(1.0 + 1j * k_grid / a)

wIkPhiB_vals = NPhi * C_k * integrals_B
wIkPhiBconj_vals = NPhi * C_k * np.exp(-np.pi * k_grid / a) * integrals_B_conj
wIkPhiA_vals = NPhi * C_k_A * integrals_A

overlapB = np.trapz(np.abs(wIkPhiB_vals)**2, k_grid)
overlapA = np.trapz(np.abs(wIkPhiA_vals)**2, k_grid)

beta = overlapB / np.sqrt(overlapB + overlapA)
alpha = overlapA / np.sqrt(overlapB + overlapA)

betaPrime_num = np.trapz(np.conj(wIkPhiB_vals) * wIkPhiBconj_vals, k_grid)
betaPrime = betaPrime_num / np.sqrt(overlapB + overlapA)

nU = overlapA / (overlapB + overlapA)

print(f"For a = {a}:")
print(f"overlapB: {overlapB:.8f}")
print(f"overlapA: {overlapA:.8f}")
print(f"beta:     {beta:.8f}")
print(f"alpha:    {alpha:.8f}")
print(f"betaPrime: {betaPrime:.8f}")
print(f"nU:        {nU:.8f}")
