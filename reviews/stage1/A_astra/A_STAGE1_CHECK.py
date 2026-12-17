"""Audit diagnostics. Does not update any O2b file. See report for conventions."""
from pathlib import Path
import math, sys, json, hashlib
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigvalsh
from scipy.integrate import quad
here = Path(__file__).resolve().parent
src = here.parents[1]/'optimization/X_codex/o2b3'
def verify(name,sha):
    raw=(src/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==sha
    return raw
data=json.loads(verify('X_O2B3_BLIND.json','513583b0f5838fd72d4a745fc2b19f2d1530643fd151e54390be5824a54ec449'))
verify('X_O2B3_REPLICATE.py','40368d16d13737d88b85e5c7e069cd503a44720f619d87b38d6708356f8128ad')
sys.path.insert(0,str(src))
import X_O2B3_REPLICATE as X

def rotation(u,v):
    return np.array([[(u+v).real,-(u-v).imag],[(u+v).imag,(u-v).real]])

def direct_moments(z,sign):
    a,d,b,e,U=z
    A,B=rotation(a,d),rotation(b,e)
    T=np.hstack((A,B))
    Z=sign*np.sinh(6)*np.diag([1.,-1.])
    V=np.cosh(6)*np.eye(4)
    V[:2,2:]=V[2:,:2]=Z
    return (1+2*U)*np.eye(2)+T@(V-np.eye(4))@T.T

def energy(a,n):
    # Positive one-packet energy density, even around the packet centre.
    t,w=roots_legendre(n)
    l=0.5+(t+1)*9.75
    g=(6+l)*np.exp(-(l-6)**2/4)
    x=(t+1)/(2*a)
    y=np.exp(-1j*np.outer(x,l))@(9.75*w*g)
    return 0.5-(w@abs(y)**2)/(2*a*2*np.pi*9.75*(w@g**2))

def hom(E,S):
    B=np.linalg.inv(np.linalg.cholesky(S))
    w,U=np.linalg.eigh(B@E@B.T)
    i=np.argmax(abs(np.log(w)))
    v=B.T@U[:,i]
    angle=math.atan2(v[1],v[0])%math.pi
    r=max(w[i],1/w[i])
    x=math.sqrt(math.log(r)/(r-1)) if r>1 else 1.
    err=(math.erfc(x*math.sqrt(r/2))+math.erf(x/math.sqrt(2)))/2
    return angle,r,err

def hom_grid(E,S):
    t=np.linspace(0,np.pi,200001)
    u=np.array([np.cos(t),np.sin(t)])
    q=((E@u)*u).sum(axis=0)/((S@u)*u).sum(axis=0)
    rg=max(q.max(),1/q.min())
    x=np.linspace(0,10,1000001)
    return np.trapezoid(np.minimum(np.exp(-x*x/2),np.sqrt(rg)*np.exp(-rg*x*x/2)),x)/np.sqrt(2*np.pi)

def classical(E,S):
    # Whiten S. Decide E iff r^2*h(angle) < -log det(E/S).
    lam=eigvalsh(E,S)
    z=-np.log(lam).sum()
    def prob(c):
        def f(t):
            h=c[0]*np.cos(t)**2+c[1]*np.sin(t)**2
            if h==0: return float(z>0)
            if h>0: return -np.expm1(-max(0.,z/h)/2)
            return np.exp(-max(0.,z/h)/2)
        pts=[np.arctan(np.sqrt(-c[0]/c[1]))] if c[0]*c[1]<0 else []
        val,err=quad(f,0,np.pi/2,points=pts,epsabs=2e-13,epsrel=2e-13)
        assert err<1e-11
        return 2*val/np.pi
    return (1-prob(1-lam)+prob(1/lam-1))/2

def by_slices(E,S):
    # Independent Cartesian integration of min densities in whitened coordinates.
    a,b=eigvalsh(E,S)
    assert a<1<b
    def integrand(x):
        t=math.sqrt(max(0,(x*x*(1/a-1)+math.log(a*b))/(1-1/b)))
        # E is the smaller density inside [-t,t], S outside.
        return (math.exp(-x*x/(2*a))/math.sqrt(a)*math.erf(t/math.sqrt(2*b))+
                math.exp(-x*x/2)*math.erfc(t/math.sqrt(2)))/math.sqrt(2*math.pi)
    edge=math.sqrt(max(0,-math.log(a*b)/(1/a-1)))
    return quad(integrand,0,12,points=[edge],epsabs=1e-13,epsrel=1e-13)[0]

def sandwich(E,S):
    # Symplectic standard form S -> nu I, common pure seed in that frame.
    nu=np.sqrt(np.linalg.det(S))
    v=nu*eigvalsh(E,S)
    seed=np.array([.05,20.])
    assert np.all(v>seed) and np.all(nu>seed)
    A,B=np.diag(v-seed),np.diag(nu-seed)
    p=classical(A,B)
    assert abs(p-by_slices(A,B))<1e-10
    return p

def alt_projection(E,S):
    # Opposite squeezing sign, diagnostic only. Rotate and symplectically
    # balance the largest variances to reduce numerical truncation.
    nu=np.sqrt(np.linalg.det(S))
    v=nu*eigvalsh(E,S)
    w=np.maximum(v,nu)
    scale=np.sqrt(w.prod())/w
    assert abs(scale.prod()-1)<1e-12
    V,W=np.diag(v*scale),np.diag(nu*scale)
    n=3200
    A,B=X.blocks(V,n),X.blocks(W,n)
    for k in (1600,2400,3200):
        h=k//2
        diff=[(x[:h,:h]-y[:h,:h]).real for x,y in zip(A,B)]
        assert all(abs(x.imag).max()<1e-10 for x in A+B)
        p=.5-.25*sum(abs(eigvalsh(d,check_finite=False)).sum() for d in diff)
        bound=sum(np.sqrt(X.missing(M.tolist(),k)) for M in (V,W))/2
        print('  phase0 levels, p, tail allowance',k,'%.12f %.3g'%(p,bound))

def band(a,r,phase,m):
    # Finite-band variant of X log-frequency quadrature. No endpoint correction.
    y,w=X.gl(np.linspace(0,np.log(40),9),48*m)
    l=.5*np.exp(y)
    g=(6+l)*np.exp(-.25*(l-6)**2)
    g/=np.sqrt(w@g**2)
    t,v=X.gl(np.r_[.5/a,.15,.25,.5,1,np.arange(2,96*m+1,2)],16*m)
    C=v/(-2*np.pi*np.expm1(-2*np.pi*t))
    q=np.exp(-np.pi*t)
    f=w*g*np.exp(-1j*l/a)
    M=np.exp(1j*np.outer(t,y))
    A,B=M.conj()@f,M@f
    I,J=C@abs(A)**2,C@abs(B)**2
    K=(C*q)@np.conj(A*B)
    weight=C*(r*r*abs(A)**2+abs(B)**2)
    U=weight@(q*q/(1-q*q))
    norm=np.sqrt(weight.sum())
    c=r*np.exp(-1j*phase)
    return X.cov([c*I/norm,c*K/norm,J/norm,K/norm,U/norm**2]), (weight@t)/norm**2

def invariants(v,m):
    E,S=X.cov(X.integrate(*v,m))
    return np.log([np.sqrt(np.linalg.det(E)),np.sqrt(np.linalg.det(S)),eigvalsh(E,S)[0]])

def valley():
    u=np.array([-.37,.73,.58])
    u/=np.linalg.norm(u)
    scales=np.array([.0625,.0125,.025])
    c=np.array(X.points['L1'])
    for h,m in [(1/4,1),(1/8,2)]:
        J=np.array([(invariants(c+x,m)-invariants(c-x,m))/(2*h)
                    for x in np.diag(h*scales)]).T
        print('valley h',h,'singular values',np.linalg.svd(J,compute_uv=False),'J u',J@u)

if __name__=='__main__':
    np.set_printoptions(precision=10)
    for name,args in X.points.items():
        a,r,phi=args
        print(name,'d/L, exterior energy(64,128), bare intensity',1/a,energy(a,64),energy(a,128),.5*math.erfc(math.sqrt(2)/a))
        for key in ('coarse','fine'):
            d=data[name] if key=='fine' else data[name][key]
            E,S=map(np.array,(d['E'],d['S']))
            angle,R,p=hom(E,S)
            grid=hom_grid(E,S)
            assert abs(grid-p)<1e-8
            assert abs(classical(E+np.eye(2),S+np.eye(2))-by_slices(E+np.eye(2),S+np.eye(2)))<1e-10
            print(key,'theta,R,p_hom,grid,p_het,mixture_lower',angle,R,p,grid,classical(E+np.eye(2),S+np.eye(2)),sandwich(E,S))
        z=[complex(*x) for x in d['overlaps_re_im'].values()]+[d['nU']]
        for sign,V in [(-1,E),(0,S),(1,2*S-E)]:
            delta=abs(direct_moments(z,sign)-V).max()
            print('moment sign, max residual',sign,delta)
            assert delta<1e-10
        print('phase0 theta,ratio,p_hom',*hom(2*S-E,S))
        alt_projection(2*S-E,S)
        for m in (1,2):
            (V,W),mean=band(*args,m)
            print('band Omega, mean Omega, max dV, p_hom, lower',96*m,mean,max(abs(V-E).max(),abs(W-S).max()),hom(V,W)[2],sandwich(V,W))
    for args in [(4.7890625,1,0),(38.7005,*X.points['L1'][1:])]:
        for m in (1,2):
            d=X.solve(args,m)
            print('cross control',args,m,'F,p_lower,p_upper',d['F'],*d['FvdG'])
    valley()
