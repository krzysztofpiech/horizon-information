"""Blind replication. Run in an empty output directory with NumPy and SciPy."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize_scalar
from scipy.linalg import eigvalsh
import json,csv
from pathlib import Path
points={'SRC':(38.7005,1,0),'L1':(4.7890625,1.8140625,2.638219114160645)}
def gl(edges,n):
    x,w=roots_legendre(n)
    h=np.diff(edges)[:,None]/2
    return (edges[:-1,None]+h*(1+x)).ravel(),(h*w).ravel()
def integrate(a,r,phase,m):
    # y=log(2|l|); Omega=|k|/a. Gamma reflection and the principal
    # logarithm give the same common squared prefactor in both sectors.
    y,w=gl(np.linspace(0,np.log(40),9),48*m)
    l=.5*np.exp(y)
    g=(6+l)*np.exp(-.25*(l-6)**2)
    g/=np.sqrt(w@g**2)
    top=96*m
    t,v=gl(np.r_[.5/a,.15,.25,.5,1,np.arange(2,top+1,2)],16*m)
    C=v/(-2*np.pi*np.expm1(-2*np.pi*t))
    q=np.exp(-np.pi*t)
    f=w*g*np.exp(-1j*l/a)
    B=[];A=[]
    for z in np.array_split(t,max(1,len(t)//256)):
        M=np.exp(1j*np.outer(z,y))
        B.extend(M@f);A.extend(M.conj()@f)
    A,B=np.array(A),np.array(B)
    # First endpoint term of integrated high-frequency tail (hard IR edge).
    tail=(6.5*np.exp(-.25*5.5**2))**2/(2*np.pi*top)
    tail/=w@((6+l)**2*np.exp(-.5*(l-6)**2))
    I=C@abs(A)**2+tail; J=C@abs(B)**2+tail
    K=(C*q)@np.conj(A*B)
    U=(C*q*q/(1-q*q))@(r*r*abs(A)**2+abs(B)**2)
    norm=np.sqrt(r*r*I+J)
    c=r*np.exp(-1j*phase)
    return c*I/norm,c*K/norm,J/norm,K/norm,U/norm**2
def cov(z):
    a,d,b,e,u=z
    x,y=a+d.conjugate(),b+e.conjugate()
    h,j=a-d.conjugate(),b-e.conjugate()
    t=2*(a*d+b*e).imag
    S=(1+2*u)*np.eye(2)+2*np.sinh(3)**2*np.array([[abs(x)**2+abs(y)**2,t],[t,abs(h)**2+abs(j)**2]])
    k=-(a*b+d*e).imag
    E=S+2*np.sinh(6)*np.array([[-(x*y).real,k],[k,(h*j).real]])
    return E,S
det=np.linalg.det
def metrics(E,S):
    delta=(det(E)-1)*(det(S)-1)
    D=det(E+S)
    F=2*(np.sqrt(D+delta)+np.sqrt(delta))/D
    def power(V,t):
        nu=np.sqrt(det(V))
        p=2/(nu+1)
        h=-np.expm1(t*np.log1p(-p))
        return p**t/h,V*((2/h-1)/nu)
    def bound(t):
        a,A=power(E,t); b,B=power(S,1-t)
        return a*b/np.sqrt(det(A+B))
    res=minimize_scalar(bound,method='bounded',bounds=(1e-8,1-1e-8),options={'xatol':1e-12})
    return F,res.fun,res.x
def blocks(V,n):
    # Bargmann kernel p0 exp[(A z² + conj(A) w²)/2 + B zw].
    # Differentiate in z after rotating A to the positive real axis.
    den=det(V+np.eye(2))
    A=(V[0,0]-V[1,1]+2j*V[0,1])/den
    B=(det(V)-1)/den
    s=np.sqrt(np.arange(n+1))
    R=np.zeros((n,n))
    R[0,0]=2/np.sqrt(den)
    for k in range(2,n,2):
        R[0,k]=R[0,k-2]*abs(A)*s[k-1]/s[k]
    for k in range(1,n):
        R[k]=(abs(A)*s[k-1]*R[k-2]+B*s[:n]*np.roll(R[k-1],1))/s[k]
    phase=np.exp(1j*np.angle(A)*np.arange(n//2))
    return [R[i::2,i::2]*phase[:,None]*phase.conj() for i in (0,1)]
def solve(v,m):
    z=integrate(*v,m)
    E,S=cov(z)
    F,Q,t=metrics(E,S)
    lo,hi=(1-np.sqrt(1-F))/2,np.sqrt(F)/2
    assert min(det(E),det(S))>=1 and np.linalg.eigvalsh([E,S]).min()>0
    return dict(overlaps_re_im={k:[x.real,x.imag] for k,x in zip(['alpha','alpha_prime','beta','beta_prime'],z)},nU=z[-1],E=E.tolist(),S=S.tolist(),det_E=det(E),det_S=det(S),F=F,Q_half=Q,t=t,FvdG=[lo,hi])
def missing(V,n):
    # Photon-number PGF = p0 / sqrt((1-x z)(1-y z)).
    # Evaluate its coefficient recurrence at 55 decimal digits so
    # truncation error is independent of binary64 trace cancellation.
    from decimal import Decimal as D, localcontext
    with localcontext() as ctx:
        ctx.prec=55
        a,b,c=map(D,[V[0][0],V[0][1],V[1][1]])
        den=(a+1)*(c+1)-b*b
        xy=((a-1)*(c-1)-b*b)/den
        half=(a*c-b*b-1)/den
        prev,cur=D(0),2/den.sqrt()
        tail=D(1)
        for k in range(n):
            tail-=cur
            prev,cur=cur,((2*k+1)*half*cur-k*xy*prev)/(k+1)
        return float(tail)
def project(out):
    A,B=[blocks(np.array(out[k]),2200) for k in ('E','S')]
    data=[]
    for n in (1000,1400,2200):
        h=n//2
        traces=[sum(np.trace(x[:h,:h]).real for x in X) for X in (A,B)]
        D=sum(abs(eigvalsh(x[:h,:h]-y[:h,:h],check_finite=False)).sum() for x,y in zip(A,B))/2
        p=(1-D)/2
        assert out['FvdG'][0]<=p<=min(out['Q_half'],out['FvdG'][1])
        # Gentle measurement lemma, exact arithmetic. No renormalization.
        tails=[missing(out[k],n) for k in ('E','S')]
        err=sum(np.sqrt(v) for v in tails)/2
        data.append(dict(nmax=n,trace_E=traces[0],trace_S=traces[1],D=D,p_H=p,tail_E=tails[0],tail_S=tails[1],gentle_p_bound=err))
        print(data[-1],flush=True)
    return data
if __name__=='__main__':
    result={}
    for name,v in points.items():
        out=solve(v,2)
        out['coarse']=solve(v,1)
        out['fock']=project(out)
        result[name]=out
    result['reduction']=result['SRC']['fock'][-1]['p_H']-result['L1']['fock'][-1]['p_H']
    Path('X_O2B3_BLIND.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    with open('X_O2B3_RESULTS.csv','w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['id','F','Q_half',*out['fock'][0]])
        writer.writeheader()
        for name in points:
            r=result[name]
            for row in r['fock']:
                writer.writerow(dict(id=name,F=r['F'],Q_half=r['Q_half'],**row))
