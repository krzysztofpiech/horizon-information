"""
C2_CLAUDE_AUDIT_CODE.py — Kimi independent audit of Claude's C2 package.
Geometric k-grid, gentle-measurement tail bound, certified trace distance.
"""
import numpy as np
from scipy.special import loggamma as LG
from scipy.linalg import expm, eigvalsh

N, Lam = 6.0, 0.5

def wu(k, l, a):
    K = (k / a).reshape(-1, 1)
    logl = np.log(np.asarray(l, dtype=complex) / a)[None, :]
    ex = np.pi * K / 2.0 + 1j * K * logl + LG(1.0 - 1j * K)
    sg = (np.sign(k)[:, None] + np.sign(l)[None, :])
    return (1j / (4.0 * np.pi)) * sg * np.exp(ex) / np.sqrt(np.abs(k)[:, None] * np.abs(l)[None, :])

def g_p(l, x0, sign, npar=N):
    al = np.abs(l)
    amp = (npar + al) / (2.0 * np.sqrt(al * npar * np.sqrt(2.0 * np.pi)))
    return amp * np.exp(-((l - sign * npar)**2) / 4.0) * np.exp(-1j * l * x0)

def sec(a, nl=1000, nk=500, kf=25.0):
    lm = np.linspace(Lam, N + 9.0 * np.sqrt(2.0), nl)
    km = kf * max(a, 1.0)
    k = np.geomspace(Lam, km, nk)
    gB = g_p(lm, 1.0/a, +1); gA = g_p(-lm, -1.0/a, -1)
    NB = 1.0/np.sqrt(np.trapezoid(np.abs(gB)**2, lm))
    NA = 1.0/np.sqrt(np.trapezoid(np.abs(gA)**2, lm))
    exf = np.exp(-np.pi * np.abs(k) / a)
    sh2 = 1.0 / np.expm1(np.minimum(2.0 * np.pi * np.abs(k) / a, 700.0))
    Ak, Ask, Bk, Bsk = [np.empty(nk, dtype=complex) for _ in range(4)]
    for i in range(0, nk, 200):
        s = slice(i, min(i+200, nk))
        Kr = wu(k[s], lm, a); Kl = wu(-k[s], -lm, a)
        Ak[s] = NB * np.trapezoid(gB[None,:]*Kr, lm, axis=1)
        Ask[s] = NB * np.trapezoid(np.conj(gB)[None,:]*Kr, lm, axis=1)*exf[s]
        Bk[s] = NA * np.trapezoid(gA[None,:]*Kl, lm, axis=1)
        Bsk[s] = NA * np.trapezoid(np.conj(gA)[None,:]*Kl, lm, axis=1)*exf[s]
    return {'IA':np.trapezoid(np.abs(Bk)**2,k), 'IB':np.trapezoid(np.abs(Ak)**2,k),
            'JA':np.trapezoid(np.conj(Bk)*Bsk,k), 'JB':np.trapezoid(np.conj(Ak)*Ask,k),
            'UA':np.trapezoid(sh2*np.abs(Bk)**2,k), 'UB':np.trapezoid(sh2*np.abs(Ak)**2,k)}

def ov(S, cA=1.0, cB=1.0):
    ns = np.abs(cA)**2*S['IA']+np.abs(cB)**2*S['IB']; n = np.sqrt(ns)
    return (np.conj(cA)*S['IA']/n, np.conj(cA)*S['JA']/n, np.conj(cB)*S['IB']/n, np.conj(cB)*S['JB']/n, (np.abs(cA)**2*S['UA']+np.abs(cB)**2*S['UB'])/ns)

def cv(al, alp, be, bep, nU, s):
    b = (1.0+2.0*nU)*np.eye(2)
    L11 = np.abs(be+np.conj(bep))**2+np.abs(al+np.conj(alp))**2
    L22 = np.abs(be-np.conj(bep))**2+np.abs(al-np.conj(alp))**2
    L12 = 2.0*np.imag(be*bep+al*alp)
    X11 = -np.real((be+np.conj(bep))*(al+np.conj(alp)))
    X22 = np.real((be-np.conj(bep))*(al-np.conj(alp)))
    X12 = -np.imag(be*al+bep*alp)
    return (b + 2.0*np.sinh(s)**2*np.array([[L11,L12],[L12,L22]])
            + 2.0*np.sinh(2.0*s)*np.array([[X11,X12],[X12,X22]]),
            b + 2.0*np.sinh(s)**2*np.array([[L11,L12],[L12,L22]]))

def fd(s1, s2):
    Dl = np.linalg.det(s1+s2); dl = (np.linalg.det(s1)-1.0)*(np.linalg.det(s2)-1.0)
    return 2.0/(np.sqrt(Dl+dl)-np.sqrt(dl)+1e-300)

def wl(sig):
    nu = np.sqrt(np.linalg.det(sig)); ev, V = np.linalg.eigh(sig/nu)
    if np.linalg.det(V)<0: V[:,0] = -V[:,0]
    return nu, ev, V

def qcb(s1, s2, nt=1001):
    n1, e1, V1 = wl(s1); n2, e2, V2 = wl(s2)
    ts = np.linspace(1e-4, 1.0-1e-4, nt)
    Qv = np.empty(nt)
    for i, t in enumerate(ts):
        d1 = (n1+1)**t-(n1-1)**t+1e-300; d2 = (n2+1)**(1-t)-(n2-1)**(1-t)+1e-300
        Vt1 = V1 @ np.diag((((n1+1)**t+(n1-1)**t)/d1)*e1) @ V1.T
        Vt2 = V2 @ np.diag((((n2+1)**(1-t)+(n2-1)**(1-t))/d2)*e2) @ V2.T
        Qv[i] = 2.0 * (2.0**t/d1) * (2.0**(1-t)/d2) / np.sqrt(np.linalg.det(Vt1+Vt2)+1e-300)
    i0 = np.argmin(Qv)
    return Qv[i0], ts[i0]

def rF(sig, nmax):
    nu, ev, V = wl(sig); r = 0.5*np.log(ev[1]); th = np.arctan2(V[1,0],V[0,0])
    d = nmax+1; nv = np.arange(d); nb = (nu-1.0)/2.0
    R = np.diag(np.exp(nv*np.log(nb/(nb+1.0)+1e-300)-np.log(nb+1.0)))
    ad = np.diag(np.sqrt(nv[1:]),k=-1); a = ad.T
    S = expm(0.5*r*(a@a-ad@ad)); R = S@R@S.T
    ph = np.exp(1j*th*nv); R = ph[:,None]*R*np.conj(ph)[None,:]
    return R

def tD(s1, s2, nmax):
    return 0.5*np.sum(np.abs(eigvalsh(rF(s1,nmax)-rF(s2,nmax))))

def nGF(sig, z):
    return 2.0/np.sqrt(np.linalg.det((1.0-z)*sig+(1.0+z)*np.eye(2)))

def tB(sig, nmax, nz=2000):
    lm = np.linalg.eigvalsh(sig)[-1]
    zm = (lm+1.0)/(lm-1.0)
    zs = 1.0+(zm-1.0)*np.linspace(1e-4, 1.0-1e-4, nz)
    return float(np.min(np.array([nGF(sig,z)/z**(nmax+1) for z in zs])))

def certD(sig1, sig2, nmax):
    D = tD(sig1, sig2, nmax)
    e1 = tB(sig1, nmax); e2 = tB(sig2, nmax)
    err = float(np.sqrt(e1)+np.sqrt(e2))
    r1 = rF(sig1, nmax); r2 = rF(sig2, nmax)
    return dict(D=D, err=err, e1=e1, e2=e2, t1=float(np.real(np.trace(r1))), t2=float(np.real(np.trace(r2))))

if __name__ == "__main__":
    # C2.2: Source detector
    print("C2.2: Source detector check")
    for a in [38.4, 38.7, 39.0]:
        S = sec(a, nl=1000, nk=500, kf=25.0)
        al, alp, be, bep, nU = ov(S)
        sg, sgs = cv(al, alp, be, bep, nU, 3.0)
        F = fd(sg, sgs); Q, tq = qcb(sg, sgs)
        D6 = tD(sg, sgs, 600); p6 = 0.5*(1.0-D6)
        c = certD(sg, sgs, 600)
        ok = p6 <= Q/2 + 1e-10
        print(f"  a={a:.1f}: F={F:.8f} p={p6:.8f} Q/2={Q/2:.8f} cert={c['err']:.2e} OK={ok}")

    # C2.3: Joint candidates
    print("\nC2.3: Joint optimum candidates")
    for a, mag, ph, label in [(28.2,1.088,0.065,"Claude"),(28.2,1.088,0.0,"ph=0"),
                               (27.9,1.088,0.065,"a-0.3"),(34.375,1.10,0.0,"ph0")]:
        S = sec(a, nl=1000, nk=500, kf=25.0)
        cA = mag * np.exp(1j*ph)
        al, alp, be, bep, nU = ov(S, cA=cA, cB=1.0)
        sg, sgs = cv(al, alp, be, bep, nU, 3.0)
        F = fd(sg, sgs); D6 = tD(sg, sgs, 600); p6 = 0.5*(1.0-D6)
        print(f"  {label:6s}: F={F:.8f} p={p6:.8f}")

    # Clarification: F-min vs D-min
    print("\nClarification: F-min vs D-min scan")
    bestF = (999, 0); bestD = (999, 0)
    for a in np.linspace(20, 50, 13):
        S = sec(a, nl=1000, nk=500, kf=25.0)
        al, alp, be, bep, nU = ov(S)
        sg, sgs = cv(al, alp, be, bep, nU, 3.0)
        F = fd(sg, sgs); D6 = tD(sg, sgs, 600); p6 = 0.5*(1.0-D6)
        if F < bestF[1]: bestF = (a, F, p6)
        if p6 < bestD[1]: bestD = (a, F, p6)
    print(f"  F-min: aL={bestF[0]:.1f} F={bestF[1]:.8f}")
    print(f"  D-min: aL={bestD[0]:.1f} p={bestD[2]:.8f}")
    print(f"  Same point: {bestF[0]==bestD[0]}")
