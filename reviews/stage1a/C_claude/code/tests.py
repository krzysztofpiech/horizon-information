"""Benchmark validations for core.py (Task C5/C6 support). All deterministic."""

import numpy as np
import core


def test_thermal_benchmarks():
    """Thermal pair: trace distance, QCB and number GF against analytic values."""
    n1, n2 = 1.0, 2.0
    s1 = (2 * n1 + 1) * np.eye(2)
    s2 = (2 * n2 + 1) * np.eye(2)
    ns = np.arange(6000)
    p1 = (1 / (n1 + 1)) * (n1 / (n1 + 1)) ** ns
    p2 = (1 / (n2 + 1)) * (n2 / (n2 + 1)) ** ns
    D_exact = 0.5 * np.sum(np.abs(p1 - p2))
    out = core.certified_D(s1, s2, 300)
    assert abs(out["D"] - D_exact) < 1e-9, (out["D"], D_exact)
    ts = np.linspace(1e-4, 1 - 1e-4, 2001)
    Q_exact = min(float(np.sum(p1 ** t * p2 ** (1 - t))) for t in ts)
    Q_g, _ = core.qcb(s1, s2)
    assert abs(Q_g - Q_exact) < 1e-9, (Q_g, Q_exact)
    # generating function against the analytic geometric sum, thermal case:
    # sum_n p_n z^n = (1/(n1+1)) / (1 - z n1/(n1+1)) for z n1/(n1+1) < 1
    for z in (0.5, 1.3):
        ratio = z * n1 / (n1 + 1)
        assert ratio < 1.0
        G_direct = (1.0 / (n1 + 1)) / (1.0 - ratio)
        assert abs(core.number_gf(s1, z) - G_direct) < 1e-9, (z, G_direct)
    return dict(D_exact=float(D_exact), D_fock=out["D"], Q_exact=Q_exact, Q_gauss=float(Q_g))


def test_gf_squeezed_thermal():
    """Number GF against the constructed Fock state for a rotated squeezed thermal."""
    th, r, nu = 0.7, 0.6, 3.0
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    sig = R @ np.diag([np.exp(-2 * r), np.exp(2 * r)]) @ R.T * nu
    rho = core.gaussian_rho_fock(sig, 400)
    pn = np.real(np.diag(rho))
    errs = {}
    for z in (0.6, 1.05):
        G_num = float(np.sum(pn * z ** np.arange(401)))
        G_ana = core.number_gf(sig, z)
        errs[z] = abs(G_num - G_ana)
        assert errs[z] < 1e-8, (z, G_num, G_ana)
    return {str(z): float(e) for z, e in errs.items()}


def test_cov_reproduction():
    th, r, nu = 0.7, 0.6, 3.0
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    sig = R @ np.diag([np.exp(-2 * r), np.exp(2 * r)]) @ R.T * nu
    cv = core.covariance_check(core.gaussian_rho_fock(sig, 250))
    err = float(np.max(np.abs(cv - sig)))
    assert err < 1e-12, err
    return dict(cov_abs_err=err)


def test_tail_bound_validity():
    """Tail bound must upper-bound the actual constructed tail mass."""
    th, r, nu = 0.3, 0.8, 9.0
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    sig = R @ np.diag([np.exp(-2 * r), np.exp(2 * r)]) @ R.T * nu
    rho = core.gaussian_rho_fock(sig, 1200)
    pn = np.real(np.diag(rho))
    checks = {}
    for n0 in (100, 200, 400):
        actual = float(np.sum(pn[n0 + 1:]))
        bound = core.tail_bound(sig, n0)
        assert bound >= actual, (n0, actual, bound)
        checks[n0] = dict(actual=actual, bound=bound)
    return {str(k): v for k, v in checks.items()}


if __name__ == "__main__":
    import json
    out = dict(
        thermal=test_thermal_benchmarks(),
        gf_squeezed_thermal=test_gf_squeezed_thermal(),
        cov=test_cov_reproduction(),
        tail=test_tail_bound_validity(),
    )
    print(json.dumps(out, indent=2))
    print("ALL TESTS PASSED")
