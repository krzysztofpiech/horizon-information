"""Non-blind A coordinator checks on G's 14 published working points.
Run with path to the unmodified G_T3.zip. No G code is imported or executed.
Uses NumPy, SciPy and the X_O2B3_REPLICATE module from the project.
"""
from pathlib import Path
import hashlib,sys,zipfile,io,csv,json,random
import numpy as np
from math import sqrt
from scipy.linalg import eigvalsh
from X_O2B3_REPLICATE import gl, missing, metrics
path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=="f8c71d8a87c7abd67676cbb8f7db3736f47480c6c0e58eaf10aad326bf21942f"
with zipfile.ZipFile(path) as z:
    assert z.testzip() is None and len(z.namelist())==9
    files={Path(p).name:z.read(p) for p in z.namelist()}
manifest=files["G_T3_ENVIRONMENT.md"].decode()
for name,buf in files.items():
    if name!="G_T3_ENVIRONMENT.md":
        assert any(name in ln and str(len(buf)) in ln and hashlib.sha256(buf).hexdigest() in ln for ln in manifest.splitlines())
def table(name):
    return list(csv.DictReader(io.StringIO(files["G_T3_"+name+".csv"].decode())))
R,H,T,Q=map(table,("RESULTS","SCREEN_SUMMARY","FOCK_CONVERGENCE","QUADRATURE_CHECK"))
assert list(map(len,(R,H,T,Q)))==[7,8,56,14]
rng=random.Random(17122026)
for tab in (R,H,T,Q):
    print("sample rows (1-based data)",rng.sample(range(1,1+len(tab)),3))
cfg=json.loads(files["G_T3_PARAMS.json"])["configurations"]
assert {(r["config_id"],float(r["N"]),float(r["Lambda"]),float(r["s"])) for r in R}=={(r["id"],r["N"],r["Lambda"],r["s"]) for r in cfg}
for t in T:
    assert abs(float(t["D"])+2*float(t["pH"])-1)<1e-13
    for how in ["markov","exact"]:
        bound=.5*sum(sqrt(float(t["eps_"+state+"_"+how])) for state in ("ent","sep"))
        assert abs(bound-float(t["cert_hw_"+("exact_tail" if how=="exact" else how)]))<1e-13
for t in Q:
    assert float(t["obs_dp_at_nmax"])<=float(t["fvg_bound_dp"])+1e-14
for t in H:
    assert 2<float(t["aL"])<60 and .5<float(t["mag"])<2.6 and -np.pi<=float(t["phase"])<np.pi
    if t['is_selected']=="True":
        for col in ("phase","mag"):
            assert float(t[col+"_prof_center"])<min(float(t[col+"_prof_"+u]) for u in ("minus","plus"))
for r in R:
    red=1-float(r["best_pH"])/float(r["src_pH"])
    assert abs(100*red-float(r["rel_improvement_pct"]))<1e-11
    for role,which in (("src","SOURCE"),("best","BEST_CANDIDATE")):
        sel=lambda row: row["config_id"]==r["config_id"] and row["point_label"]==which
        hist=sorted(filter(sel,T),key=lambda t:int(t["nmax"]))
        assert len(hist)==4 and float(hist[-1]["pH"])==float(r[role+"_pH"])
        assert [float(t["fvg_bound_dp"]) for t in filter(sel,Q)]==[float(r[role+"_quad_fvg_bound"])]
        for t1,t2 in zip(hist,hist[1:]):
            assert abs(abs(float(t1["pH"])-float(t2["pH"]))-float(t2["delta_pH_prev_nmax"]))<1e-14
print("package checks passed; clipped zero tails",sum(float(t["eps_"+state+"_exact"])==0 for t in T for state in ("ent","sep")),flush=True)

def cov(N,lam,s,a,r,phase,m):
    # Generalized X log-Mellin GL integral. Keep all low-frequency nodes in order.
    y,w=gl(np.linspace(0,np.log((N+15)/lam),13),44*m)
    l=lam*np.exp(y)
    g=(N+l)*np.exp(-.25*(l-N)**2)
    norm=w@g**2
    g/=sqrt(norm)
    top=96*m
    t0=lam/a
    edges=np.r_[t0,.025,.05,.1,.2,.4,.7,1,np.arange(2,top+1,2)]
    t,v=gl(np.unique(edges[edges>=t0]),16*m)
    C=v/(-2*np.pi*np.expm1(-2*np.pi*t))
    q=np.exp(-np.pi*t)
    f=w*g*np.exp(-1j*l/a)
    B=[];A=[]
    for z in np.array_split(t,max(1,len(t)//128)):
        M=np.exp(1j*np.outer(z,y))
        B.extend(M@f);A.extend((M@f.conj()).conj())
    A,B=np.array(A),np.array(B)
    tail=((N+lam)*np.exp(-.25*(lam-N)**2))**2/(2*np.pi*top*norm)
    I=C@abs(A)**2+tail; J=C@abs(B)**2+tail
    K=(C*q)@np.conj(A*B)
    U=(C*q*q/(1-q*q))@(r*r*abs(A)**2+abs(B)**2)
    d=sqrt(r*r*I+J)
    c=r*np.exp(-1j*phase)
    def block(z,v):
        return np.array([[(z+v).real,-(z-v).imag],[(z+v).imag,(z-v).real]])
    P,L=block(c*I/d,c*K/d),block(J/d,K/d)
    S=(1+2*U/d**2)*np.eye(2)+2*np.sinh(s)**2*(P@P.T+L@L.T)
    D=np.sinh(2*s)*P@np.diag([1.,-1.])@L.T
    return S-D-D.T,S,U/d**2

def balance(E,S):
    nu=sqrt(np.linalg.det(S))
    v=nu*eigvalsh(E,S)
    w=np.maximum(v,nu)
    scale=sqrt(w.prod())/w
    return v*scale,nu*scale

def rows_of_rho(x,y,n):
    # Strip recurrence for lower-triangle rows. Only the two most recent rows survive.
    den=(1+x)*(1+y)
    A=(x-y)/den
    B=(x*y-1)/den
    roots=np.sqrt(np.arange(n+1))
    v=np.array([2/sqrt(den)])
    yield v
    u=np.array([B*v[0]])
    yield u
    for k in range(2,n):
        j=k//2
        w=np.empty(j+1)
        w[:j]=A*roots[k-1]*v
        h=k%2
        w[1-h:j]+=B*roots[2-h:k:2]*u[:j-1+h]
        w[:j]/=roots[k]
        w[j]=A*roots[k-1]/roots[k]*w[j-1]+B*u[-1]
        yield w
        v,u=u,w

def test(E,S,levels):
    e,s=balance(E,S)
    n=max(levels)
    M=[np.empty((n//2,n//2),dtype=float) for _ in range(2)]
    for k,(a,b) in enumerate(zip(rows_of_rho(*e,n),rows_of_rho(*s,n))):
        M[k%2][k//2,:1+k//2]=a-b
    res=[]
    for h in levels:
        length=h//2
        # The lower triangle is passed as the upper triangle of the transpose.
        D=sum(abs(eigvalsh(X[:length,:length].T,lower=False,check_finite=False,overwrite_a=h==n,driver="evd")).sum() for X in M)/2
        err=.5*sum(sqrt(missing(np.diag(a),h)) for a in (e,s))
        res.append(((1-D)/2,err))
    return res
def run():
    for row in R:
        config=row["config_id"]
        N,lam,s=map(float,(row["N"],row["Lambda"],row["s"]))
        levels={2:[400,800],3:[1600,2600],4:[7200,10000]}[s]
        P={}
        for role in ("src","best"):
            a=float(row[role+"_aL"])
            r,phase=(1,0) if role=="src" else (float(row["best_mag"]),float(row["best_phase"]))
            args=N,lam,s,a,r,phase
            E,S,U=cov(*args,2)
            E1,S1,_=cov(*args,1)
            F,q,_=metrics(E,S)
            dF=F-float(row[role+"_F"])
            dFgrid=F-metrics(E1,S1)[0]
            print(config,role,"U %.9g F %.10g dF_G %+.3g dF_grid %+.3g Qhalf %.10g"%(U,F,dF,dFgrid,q),flush=True)
            out=[]
            for tag,V in (("13",E),("5",2*S-E)):
                p0,p=test(V,S,levels)
                out.append(p[0])
                print(config,role,tag,"levels %d %d p %.12f shift %+.3g allowance %.3g"%(levels[0],levels[1],p[0],p[0]-p0[0],p[1]),flush=True)
            P[role]=np.array(out)
            print("  p(13) minus G %+.4g"%(out[0]-float(row[role+"_pH"])),flush=True)
        print(config,"reduction in percent (13), (5), (5) with single-sector pi shift on candidate",*(round(x,7) for x in [*list(100*(1-P["best"]/P["src"])),100*(1-P["best"][0]/P["src"][1])]),flush=True)
if __name__=="__main__":
    run()
