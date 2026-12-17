"""Non-blind T1 audit. Run in a folder containing C and K CSVs. No repository imports."""
from math import sqrt
import csv, random
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh
from functools import lru_cache

def read(name):
    with open(name,newline='',encoding='utf-8-sig') as f:
        rows=list(csv.DictReader(f))
    out={(r["seed"],r["variation"]):r for r in rows}
    assert len(rows)==len(out)==14
    return out

@lru_cache(None)
def kernel(a):
    # Same trapezoidal nodes. Strip common Mellin phases and use |Gamma(1+ix)|².
    l=np.linspace(.5,6+9*sqrt(2),6000)
    t=np.geomspace(.5,25*a,4000)/a
    w=(l[1]-l[0])/l
    w[[0,-1]]*=.5
    g=(6+l)*np.exp(-.25*(l-6)**2)
    f=np.exp(-1j*l/a)*g*w/sqrt(w@(g*g))
    y=np.log(l)
    L,R=[],[]
    for z in np.array_split(t,40):
        A=np.exp(1j*np.outer(z,y))
        R.extend(A@f)
        L.extend((A@f.conj()).conj())
    L,R=np.array(L),np.array(R)
    w=np.gradient(t)
    w[[0,-1]]*=.5
    w/= -2*np.pi*np.expm1(-2*np.pi*t)
    q=np.exp(-np.pi*t)
    u=w*q*q/(1-q*q)
    return w@abs(L)**2,w@abs(R)**2,(w*q)@(L*R).conj(),u@abs(L)**2,u@abs(R)**2

def pair(a,r,phase):
    ia,ib,j,ua,ub=kernel(a)
    h=sqrt(ia*r*r+ib)
    c=r*np.exp(-1j*phase)
    def T(z,v):
        return np.array([[(z+v).real,-(z-v).imag],[(z+v).imag,(z-v).real]])
    A,B=T(c*ia/h,c*j/h),T(ib/h,j/h)
    S=(1+2*(r*r*ua+ub)/h**2)*np.eye(2)+2*np.sinh(3)**2*(A@A.T+B@B.T)
    M=A@np.diag([-1,1])@B.T
    return S+np.sinh(6)*(M+M.T),S

def block(V,m):
    # Same finite squeeze convention as T1, 0..600. Use a real symmetric
    # tridiagonal matrix per parity instead of a dense matrix exponential.
    x,y=np.linalg.eigvalsh(V)
    r=np.log(y/x)/4
    theta=.5*np.arctan2(-2*V[0,1],V[1,1]-V[0,0])
    nu=sqrt(x*y)
    n=np.arange(m,601,2)
    k=n[1:]
    lam,Q=eigh_tridiagonal(np.zeros(len(n)),r/2*np.sqrt(k*(k-1)))
    U=(Q*np.exp(1j*lam))@Q.T
    w=(2/(nu+1))*((nu-1)/(nu+1))**n
    ph=np.exp(1j*n*(theta-np.pi/4))
    return (U*w)@U.conj().T*ph[:,None]*ph.conj()[None,:]

def aux(V,t):
    x,y=np.linalg.eigvalsh(V)
    nu=sqrt(x*y)
    p=2/(nu+1)
    h=-np.expm1(t*np.log1p(-p))
    z=1+2*np.linspace(.0001,.9999,4000)/(y-1)
    tail=min(2*z**(-601)/np.sqrt((1+z+x*(1-z))*(1+z+y*(1-z))))
    return x,nu,tail,p**t/h,(2/h-1)/nu
def compute(E,S):
    t=np.linspace(.0001,.9999,2001)
    x,e,u,ge,me=aux(E,t)
    y,s,v,gs,ms=aux(S,1-t)
    z=np.linalg.det(E+S)
    h=(e*e-1)*(s*s-1)
    F=2*(sqrt(z+h)+sqrt(h))/z
    Q=min(ge*gs/np.sqrt((e*me)**2+(s*ms)**2+(z-e*e-s*s)*me*ms))
    D=0
    tr=np.zeros(2)
    for m in (0,1):
        a,b=block(E,m),block(S,m)
        D+=.5*abs(eigvalsh(a-b)).sum()
        tr+=[a.trace().real,b.trace().real]
    return dict(F=F,qcb_half=Q,nu_ent=e,nu_sep=s,lam_min_ent=x,lam_min_sep=y,
                tail_bound_ent=u,tail_bound_sep=v,gentle_bound=sqrt(u)+sqrt(v),
                trace_ent=tr[0],trace_sep=tr[1],D_600=D,p_600=(1-D)/2)

o=read('K_O2B2A_RESULTS.csv')
v=read('K_O2B2A_RESULTS_v02.csv')
c=read('C_O2B2_INPUT_CHECKS.csv')
assert o.keys()==v.keys()==c.keys()
for k in v:
    for j in ('aL','mag','phase'):
        assert float(o[k][j])==float(v[k][j])==float(c[k][j])
for f,g in zip(('F','qcb_half','nu_ent','p_600'),('F_recomputed','qcb_half_recomputed','nu_ent_recomputed','p600_recomputed')):
    d=max((abs(float(v[k][f])-float(c[k][g])),k) for k in v)
    print(f,'max diff v2-C',d)
    assert d[0]<1e-9
for f in ('D_600','p_600'):
    print(f,'max diff v2-v1',max((abs(float(v[k][f])-float(o[k][f])),k) for k in v))
    for k in v:
        assert abs(float(v[k][f])-float(o[k][f]))<=max(2e-15,0.5*10**(-len(o[k][f].split('.')[-1])))
sample=random.Random(17122026).sample([k for k in v if k[1]!='center'],4)
print('random first',sample,flush=True)
rows={}
for k in sample+[k for k in v if k not in sample]:
    r=v[k]
    result=compute(*pair(*(float(r[j]) for j in ('aL','mag','phase'))))
    rows[k]={f:float(abs(x-float(r[f]))) for f,x in result.items()}
    if k in sample:
        print(k,'F, nu_ent, p_600',*(float(result[j]) for j in ('F','nu_ent','p_600')),flush=True)
for f in result:
    print(f,'max recalculation vs v2',max((row[f],k) for k,row in rows.items()))
assert max(max(row.values()) for row in rows.values())<1e-9

