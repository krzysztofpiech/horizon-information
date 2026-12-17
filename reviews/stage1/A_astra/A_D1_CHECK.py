"""Audit of M v1. Python 3.12, standard library only. Run without arguments."""
from cmath import exp
from math import sqrt, tanh, cosh, sinh, pi, asinh, hypot
from random import Random
from collections import defaultdict

def apply(state,coeff):
    out=defaultdict(complex)
    for ns,z in state.items():
        for j,(u,v) in enumerate(coeff):
            n=ns[j]
            if n: out[ns[:j]+(n-1,)+ns[j+1:]]+=z*u*sqrt(n)
            out[ns[:j]+(n+1,)+ns[j+1:]]+=z*v*sqrt(n+1)
    return out

def inner(a,b):
    return sum(z.conjugate()*b.get(k,0) for k,z in a.items())

def direct(psi,coeff):
    d=apply(psi,coeff)
    h=apply(psi,[(v.conjugate(),u.conjugate()) for u,v in coeff])
    x={i:(d[i]+h[i])/sqrt(2) for i in d.keys()|h.keys()}
    p={i:(d[i]-h[i])/(1j*sqrt(2)) for i in x}
    return tuple(2*inner(u,v).real for u,v in ((x,x),(x,p),(p,p)))

def fock(coeff,s,theta,L):
    # Purify each thermal input with its own ancillary mode for the S test.
    z=[tanh(s)**n/cosh(s) for n in range(L)]
    E={(n,n,0):x*exp(1j*theta*n) for n,x in enumerate(z)}
    S={(n,m,0,n,m):x*y for n,x in enumerate(z) for m,y in enumerate(z)}
    assert max(abs(inner(q,q)-1) for q in (E,S))<1e-12
    return direct(E,coeff),direct(S,coeff)

def moments(coeff,s,theta):
    (a,u),(b,v),_=coeff
    F=a.conjugate()*v+b.conjugate()*u
    N=sinh(s)**2
    K=exp(1j*theta)*sinh(s)*cosh(s)
    n=sum(abs(y)**2 for _,y in coeff)+N*sum(abs(x)**2 for x in (a,b,u,v))+2*(K.conjugate()*F).real
    m=2*N*(a*u+b*v)+2*K*a*b+2*K.conjugate()*u*v
    return 1+2*n+2*m.real,2*m.imag,1+2*n-2*m.real

def printed(coeff,s):
    (a,u),(b,v),_=coeff
    x,y=a+u.conjugate(),b+v.conjugate()
    r,t=a-u.conjugate(),b-v.conjugate()
    w=1+2*sum(abs(z)**2 for _,z in coeff)
    N=2*sinh(s)**2
    S=w+N*(abs(x)**2+abs(y)**2),2*N*(a*u+b*v).imag,w+N*(abs(r)**2+abs(t)**2)
    M=-(x*y).real,-(a*b+u*v).imag,(r*t).real
    return tuple(q+2*sinh(2*s)*m for q,m in zip(S,M)),S

def dist(a,b): return max(abs(x-y) for x,y in zip(a,b))
def show(k,t):
    x,y,z=t
    print(k,'xx xp pp trace determinant min_eigenvalue',
          ' '.join('%.10f'%v for v in (x,y,z,x+z,x*z-y*y,(x+z-hypot(x-z,2*y))/2)))

s=asinh(1)
a,u,b,v=(1+1j)/2,(1+1j*sqrt(3))/4,(sqrt(3)-1j)/4,1j/4
complex_case=[(a,u),(b,v),(-2*(a*u+b*v),.5)]
print('F as defined in M 4.1:',a.conjugate()*v+b.conjugate()*u)
rng=Random(17012026)
for label,coeff in [('balanced',[(1/sqrt(2),0),(1/sqrt(2),0),(0,0)]),('complex',complex_case)]:
    print(label)
    assert abs(sum(abs(x)**2-abs(y)**2 for x,y in coeff)-1)<1e-13
    assert abs(sum(x*y for x,y in coeff))<1e-13
    Ep,Sp=printed(coeff,s)
    E,S=fock(coeff,s,0,80)
    show('E at 0',E)
    show('S',S)
    show('Eq13',Ep)
    assert dist(S,Sp)<1e-11
    assert dist(E,tuple(2*x-y for x,y in zip(Sp,Ep)))<1e-11
    for theta in [0,pi/2,pi]:
        Et,St=fock(coeff,s,theta,64)
        assert dist(Et,moments(coeff,s,theta))<1e-11 and dist(St,S)<1e-11
        if theta==pi: assert dist(Et,Ep)<1e-11
    # Draw parameters to check signs other than the worked cases.
    for j in range(5):
        h=rng.uniform(0.1,0.84)
        theta=rng.uniform(-pi,pi)
        Et,St=fock(coeff,h,theta,64)
        assert dist(Et,moments(coeff,h,theta))<1e-11 and dist(St,printed(coeff,h)[1])<1e-11
print('PASS: direct quadrature tests on the supplied algebraic examples')
