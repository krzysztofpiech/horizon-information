"""Faithful Python translation of the authors' Mathematica notebook
(01_source_paper/zenodo/..., SHA-256 498c12b9...) for the C3 comparison.

Independent of core.py's fixed-grid quadrature: uses adaptive Gauss-Kronrod
(scipy.integrate.quad, target 1e-9) and the notebook's OWN integration limits:

  * Minkowski l-range: [wcut, wmax0] = [1/2L, 20]  (packet normalization too);
  * Rindler k-range:   [wcut, wmax(a)] with the notebook's staged schedule
    wmax = 40 (a<=1), 70 (<=2), 120 (<=5), 200 (<=10), 400 (<=20),
    800 (<=50), 1500 (<=100), 2500 (<=150);
  * alpha' = beta' taken from the notebook's own symmetry statement
    ("alpha' (not used explicitly; by symmetry alpha' = beta')") -- we also
    verify it numerically here;
  * covariance matrices and fidelity exactly as in the notebook cells
    (verified identical to paper Eqs. 13-15 and to core.covariance_pair).

Comparing this translation against core.py's pipeline quantifies (i) the
fixed-grid quadrature error of the production code and (ii) the effect of
integration-limit choices -- the two things a Zenodo *data* comparison would
have probed. It does not replace executing the authors' notebook in
Mathematica, which the project should still do once (any license) to pin
reference numbers.
"""

import json
import numpy as np
from scipy.integrate import quad
from scipy.special import loggamma

L = 1.0
NN = 6.0
WCUT = 0.5 / L
WMAX0 = 20.0


def wmax_schedule(a):
    for hi, wm in [(1.0, 40.0), (2.0, 70.0), (5.0, 120.0), (10.0, 200.0),
                   (20.0, 400.0), (50.0, 800.0), (100.0, 1500.0), (150.0, 2500.0)]:
        if a <= hi:
            return wm
    return 4000.0


def ul_phiB(l):
    return (NN + abs(l) * L) * np.exp(-(l * L - NN) ** 2 / 4.0) \
        / (2.0 * np.sqrt(abs(l) * NN * np.sqrt(2.0 * np.pi)))


def ul_phiA(l):
    return (NN + abs(l) * L) * np.exp(-(l * L + NN) ** 2 / 4.0) \
        / (2.0 * np.sqrt(abs(l) * NN * np.sqrt(2.0 * np.pi)))


def wIk_ul_vec(k, lvec, a):
    """Principal branch, exactly as Mathematica Power for negative real base;
    vectorized over lvec (all of one sign)."""
    z = np.pi * k / (2 * a) + (1j * k / a) * np.log(lvec.astype(complex) / a) \
        + loggamma(1 - 1j * k / a)
    sgn = np.sign(k) + np.sign(lvec)
    return (1j / (4 * np.pi * np.sqrt(np.abs(k * lvec)))) * sgn * np.exp(z)


def _cquad(f, lo, hi, **kw):
    re = quad(lambda x: f(x).real, lo, hi, limit=400, epsabs=1e-11,
              epsrel=1e-11, **kw)[0]
    im = quad(lambda x: f(x).imag, lo, hi, limit=400, epsabs=1e-11,
              epsrel=1e-11, **kw)[0]
    return re + 1j * im


# inner l-integrals: fixed Gauss-Legendre nodes (vectorized); 512 vs 1024
# node convergence is reported by the __main__ block
_GL_N = 512


def _gl_nodes(lo, hi, n=None):
    x, w = np.polynomial.legendre.leggauss(n or _GL_N)
    return 0.5 * (hi - lo) * x + 0.5 * (hi + lo), 0.5 * (hi - lo) * w


_LNODE, _LWGT = _gl_nodes(WCUT, WMAX0)
NPHI = 1.0 / np.sqrt(np.sum(_LWGT * ul_phiB(_LNODE) ** 2))


def wIk_phiB(k, a, nodes=None):
    ln, lw = nodes or (_LNODE, _LWGT)
    return NPHI * np.sum(lw * ul_phiB(ln) * wIk_ul_vec(k, ln, a)
                         * np.exp(-1j * ln / a))


def wIk_phiBconj(k, a, nodes=None):
    ln, lw = nodes or (_LNODE, _LWGT)
    return NPHI * np.sum(lw * ul_phiB(ln) * wIk_ul_vec(k, ln, a)
                         * np.exp(1j * ln / a)) * np.exp(-np.pi * abs(k) / a)


def wIk_phiA(k, a, nodes=None):
    ln, lw = nodes or (_LNODE, _LWGT)
    return NPHI * np.sum(lw * ul_phiA(-ln) * wIk_ul_vec(k, -ln, a)
                         * np.exp(-1j * ln / a))


def wIk_phiAconj(k, a, nodes=None):
    ln, lw = nodes or (_LNODE, _LWGT)
    return NPHI * np.sum(lw * ul_phiA(-ln) * wIk_ul_vec(k, -ln, a)
                         * np.exp(1j * ln / a)) * np.exp(-np.pi * abs(k) / a)


def notebook_point(a):
    wmax = wmax_schedule(a)
    oB = quad(lambda k: abs(wIk_phiB(k, a)) ** 2, WCUT, wmax,
              limit=400, epsabs=1e-11)[0]
    oA = quad(lambda k: abs(wIk_phiA(k, a)) ** 2, -wmax, -WCUT,
              limit=400, epsabs=1e-11)[0]
    den = np.sqrt(oB + oA)
    beta = oB / den
    alpha = oA / den
    betap = _cquad(lambda k: np.conj(wIk_phiB(k, a)) * wIk_phiBconj(k, a),
                   WCUT, wmax) / den
    alphap = _cquad(lambda k: np.conj(wIk_phiA(k, a)) * wIk_phiAconj(k, a),
                    -wmax, -WCUT) / den
    nU = (quad(lambda k: abs(wIk_phiB(k, a)) ** 2
               / np.expm1(2 * np.pi * abs(k) / a), WCUT, wmax,
               limit=400, epsabs=1e-12)[0]
          + quad(lambda k: abs(wIk_phiA(k, a)) ** 2
                 / np.expm1(2 * np.pi * abs(k) / a), -wmax, -WCUT,
                 limit=400, epsabs=1e-12)[0]) / (oB + oA)
    return dict(a=a, wmax=wmax, beta=beta, alpha=alpha,
                betap=[betap.real, betap.imag],
                alphap=[alphap.real, alphap.imag], nU=nU,
                alphap_minus_betap=abs(alphap - betap))


def sigma_sep(beta, betap, alpha, alphap, nU, s):
    A1 = np.array([[abs(beta + np.conj(betap)) ** 2, 2 * np.imag(beta * betap)],
                   [2 * np.imag(beta * betap), abs(beta - np.conj(betap)) ** 2]])
    A2 = np.array([[abs(alpha + np.conj(alphap)) ** 2, 2 * np.imag(alpha * alphap)],
                   [2 * np.imag(alpha * alphap), abs(alpha - np.conj(alphap)) ** 2]])
    return (1 + 2 * nU) * np.eye(2) + 2 * np.sinh(s) ** 2 * (A1 + A2)


def sigma_ent(beta, betap, alpha, alphap, nU, s):
    M = np.array([[np.real((beta + np.conj(betap)) * (alpha + np.conj(alphap))),
                   np.imag(beta * alpha + betap * alphap)],
                  [np.imag(beta * alpha + betap * alphap),
                   -np.real((beta - np.conj(betap)) * (alpha - np.conj(alphap)))]])
    return sigma_sep(beta, betap, alpha, alphap, nU, s) - 2 * np.sinh(2 * s) * M


def fidelity(sig, sigc):
    D = np.linalg.det(sig + sigc)
    d = (np.linalg.det(sig) - 1) * (np.linalg.det(sigc) - 1)
    return 2.0 / (np.sqrt(D + d) - np.sqrt(d))


if __name__ == "__main__":
    import sys
    sys.path.insert(0, ".")
    import core
    P = json.loads(open("params.json").read())
    core.NPAR = P["model"]["N"]
    core.LAM = P["model"]["Lambda"]

    # inner-quadrature convergence: GL 512 vs 1024 on a representative overlap
    n1024 = _gl_nodes(WCUT, WMAX0, 1024)
    gl_conv = max(abs(wIk_phiB(k, 35.0) - wIk_phiB(k, 35.0, nodes=n1024))
                  for k in (1.0, 8.0, 30.0, 200.0))
    print(f"GL 512 vs 1024 max diff: {gl_conv:.2e}")

    out = [dict(gl_512_vs_1024=float(gl_conv))]
    for a in (2.0, 10.0, 35.0, 34.24397980373012, 100.0):
        nb = notebook_point(a)
        bp = nb["betap"][0] + 1j * nb["betap"][1]
        ap = nb["alphap"][0] + 1j * nb["alphap"][1]
        F = {}
        for s in (1.0, 2.0, 3.0):
            F[str(s)] = float(fidelity(
                sigma_sep(nb["beta"], bp, nb["alpha"], ap, nb["nU"], s),
                sigma_ent(nb["beta"], bp, nb["alpha"], ap, nb["nU"], s)))
        # production pipeline at the same a
        S = core.sector_integrals(a, nl=P["quadrature"]["nl"],
                                  nk=P["quadrature"]["nk"],
                                  kmax_fac=P["quadrature"]["kmax_fac"],
                                  lspan=P["quadrature"]["lspan"])
        o = core.overlaps_from_sectors(S)
        Fc = {}
        for s in (1.0, 2.0, 3.0):
            Fc[str(s)] = float(core.fidelity(*core.covariance_pair(*o, s)))
        row = dict(nb, fidelity_nb=F, core=dict(
            alpha=float(abs(o[0])), beta=float(abs(o[2])),
            alphap=[float(np.real(o[1])), float(np.imag(o[1]))],
            betap=[float(np.real(o[3])), float(np.imag(o[3]))],
            nU=float(o[4]), fidelity=Fc))
        row["diff"] = dict(
            alpha=abs(nb["alpha"] - row["core"]["alpha"]),
            beta=abs(nb["beta"] - row["core"]["beta"]),
            nU=abs(nb["nU"] - row["core"]["nU"]),
            F3=abs(F["3.0"] - Fc["3.0"]))
        out.append(row)
        print(f"a={a}: nb F(s=3)={F['3.0']:.6f} core F(s=3)={Fc['3.0']:.6f} "
              f"dF={row['diff']['F3']:.2e} dalpha={row['diff']['alpha']:.2e} "
              f"dnU={row['diff']['nU']:.2e}")
    json.dump(out, open("../results/notebook_comparison.json", "w"), indent=2)
    print("[saved] notebook_comparison.json")
