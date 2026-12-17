import numpy as np
from scipy.linalg import expm

def get_fock_operators(N_max):
    # Annihilation operator a
    a = np.zeros((N_max, N_max))
    for n in range(1, N_max):
        a[n-1, n] = np.sqrt(n)
    
    # Creation operator adag
    adag = a.T.copy()
    
    # Quadrature operators
    X = (a + adag) / np.sqrt(2.0)
    P = (a - adag) / (1j * np.sqrt(2.0))
    
    return a, adag, X, P

def construct_gaussian_state(sigma, N_max):
    # Symplectic eigenvalue
    det = np.linalg.det(sigma)
    nu = np.sqrt(det)
    
    # Mean photon number of thermal state
    n_bar = (nu - 1.0) / 2.0
    
    # Squeezing parameters r and phi
    cosh2r = np.trace(sigma) / (2.0 * nu)
    # Clamp cosh2r to avoid numerical issues
    cosh2r = max(1.0, cosh2r)
    r = 0.5 * np.arccosh(cosh2r)
    
    if r > 1e-12:
        sinh2r = np.sinh(2.0 * r)
        cos_phi = (sigma[1, 1] - sigma[0, 0]) / (2.0 * nu * sinh2r)
        sin_phi = -sigma[0, 1] / (nu * sinh2r)
        phi = np.arctan2(sin_phi, cos_phi)
    else:
        phi = 0.0

    a, adag, _, _ = get_fock_operators(N_max)
    
    # Thermal state in Fock basis
    rho_th = np.zeros((N_max, N_max), dtype=complex)
    if n_bar < 1e-12:
        rho_th[0, 0] = 1.0
    else:
        for k in range(N_max):
            rho_th[k, k] = (n_bar ** k) / ((n_bar + 1.0) ** (k + 1))
        # Normalize to ensure trace is 1
        rho_th /= np.trace(rho_th)
        
    # Squeezing operator
    # S(r, phi) = exp(r * G)
    # G = 0.5 * (exp(-i*phi) * a^2 - exp(i*phi) * adag^2)
    G = 0.5 * (np.exp(-1j * phi) * (a @ a) - np.exp(1j * phi) * (adag @ adag))
    S = expm(r * G)
    
    # Squeezed thermal state
    rho = S @ rho_th @ np.conj(S.T)
    return rho

# Let's test this
N_max = 40
a, adag, X, P = get_fock_operators(N_max)

# Create a sample covariance matrix
# e.g., a squeezed state with s = 1.0 and thermal noise nU = 0.1
# Let's use some arbitrary values
sigma = np.array([[2.5, 0.8], [0.8, 1.4]])

rho = construct_gaussian_state(sigma, N_max)

# Calculate covariance matrix from rho
# sigma_calc = [[2*tr(rho X^2), tr(rho {X, P})], [tr(rho {X, P}), 2*tr(rho P^2)]]
# Note: since displacement is zero, tr(rho X) = tr(rho P) = 0
X2 = X @ X
P2 = P @ P
XP_PX = X @ P + P @ X

s_xx = np.real(np.trace(rho @ X2)) * 2.0
s_pp = np.real(np.trace(rho @ P2)) * 2.0
s_xp = np.real(np.trace(rho @ XP_PX))

sigma_calc = np.array([[s_xx, s_xp], [s_xp, s_pp]])

print("Original sigma:")
print(sigma)
print("Calculated sigma from Fock representation:")
print(sigma_calc)
print("Difference:")
print(sigma - sigma_calc)
print("Trace of rho:", np.trace(rho))
