"""Non-blind table spot checks. Same arguments and paths as A_T3_review.py."""
from A_T3_review import R,T,H,Q,np,sqrt,missing,metrics,eigvalsh
from X_O2B3_REPLICATE import blocks
from functools import lru_cache

@lru_cache(None)
def kernel(a,N,lam,ref):
    l=np.linspace(lam,N+(14 if ref else 9)*sqrt(2),12000 if ref else 6000)
    t=np.geomspace(lam,(100 if ref else 50)*a,10000 if ref else 5000)/a
    w=(l[1]-l[0])/l
    w[[0,-1]]*=.5
    g=(N+l)*np.exp(-.25*(l-N)**2)
    f=np.exp(-1j*l/a)*g*w/sqrt(w@(g*g))
    y=np.log(l)
    L,R=[],[]
    for z in np.array_split(t,len(t)//100):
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

def pair(row,ref=False):
    a,r,phase,N,lam,s=[float(row[k]) for k in ("aL","mag","phase","N","Lambda","s")]
    ia,ib,j,ua,ub=kernel(a,N,lam,ref)
    h=sqrt(ia*r*r+ib)
    c=r*np.exp(-1j*phase)
    def B(z,v):
        return np.array([[(z+v).real,-(z-v).imag],[(z+v).imag,(z-v).real]])
    A,C=B(c*ia/h,c*j/h),B(ib/h,j/h)
    S=(1+2*(r*r*ua+ub)/h**2)*np.eye(2)+2*np.sinh(s)**2*(A@A.T+C@C.T)
    M=A@np.diag([-1,1])@C.T
    return S+np.sinh(2*s)*(M+M.T),S

for i in [7,4,5]:
    row=R[i-1]
    sel=next(r for r in Q if r["config_id"]==row["config_id"] and r["point_label"]=="BEST_CANDIDATE")
    print("R",i,"F difference",metrics(*pair(sel))[0]-float(row["best_F"]))
for i in [4,3,1]:
    row=H[i-1]
    print("H",i,"F difference",metrics(*pair(row))[0]-float(row["F"]))
for i in [3,38,17]:
    row=T[i-1]
    sel=next(r for r in Q if all(r[j]==row[j] for j in ("config_id","point_label")))
    E,S=pair(sel)
    n=int(row["nmax"])+1
    # X routine works for even matrix dimensions. Drop the spare level, if any.
    A,B=[blocks(V,n+n%2) for V in (E,S)]
    d=0
    for k in range(2):
        j=(n+1-k)//2
        d+=.5*abs(eigvalsh(A[k][:j,:j]-B[k][:j,:j])).sum()
    print("T",i,"p difference",(1-d)/2-float(row["pH"]))
for i in [8,9,7]:
    row=Q[i-1]
    m=pair(row)
    v=pair(row,True)
    print("Q",i,"residuals in max matrix shifts",*(float(abs(x-y).max()-float(row[k])) for x,y,k in zip(m,v,("max_dsig_ent","max_dsig_sep"))))
for i in [0,1,10]:
    E,S=pair(Q[i])
    n=int(R[i//2]["src_nmax"])+1
    t=[missing(V,n) for V in (E,S)]
    print("original frame",Q[i]["config_id"],Q[i]["point_label"],n,"levels","tails",*t,"allowance",sum(map(sqrt,t))/2)

# G computes its production candidate integrals at round(aL,6), then uses
# the unrounded printed coordinate for refinement. Test and isolate that change.
for i in [8,2,4,6,10,12,14]:
    row=Q[i-1]
    full=pair(row)
    coarse=pair(dict(row,aL=round(float(row["aL"]),6)))
    fine=pair(row,True)
    residual=[float(abs(x-y).max()-float(row[k])) for x,y,k in zip(coarse,fine,("max_dsig_ent","max_dsig_sep"))]
    print("Q",i,"residual using production rounding",*residual,"F residual",metrics(*coarse)[0]-float(R[i//2-1]["best_F"]),"rounding |dV|",max(abs(x-y).max() for x,y in zip(full,coarse)),flush=True)
    assert max(map(abs,residual))<1e-8

