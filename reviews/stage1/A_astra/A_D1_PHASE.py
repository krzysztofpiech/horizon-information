"""D1 phase check from frozen X overlaps. Run with path to X_O2B3_BLIND.json."""
import json, sys, hashlib
from pathlib import Path
from math import sinh, sqrt

data = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data).hexdigest() == "513583b0f5838fd72d4a745fc2b19f2d1530643fd151e54390be5824a54ec449"
X = json.loads(data)
def block(t,u):
    # quadratures of t a + u a†, in vacuum covariance I units
    return (( (t+u).real, -(t-u).imag), ((t+u).imag, (t-u).real))
def entry(A,B,i,j,sgn=1):
    return A[i][0]*B[j][0] + sgn*A[i][1]*B[j][1]
def flat(V):
    return (V[0][0],V[0][1],V[1][1])
def det(V):
    x,y,z=V
    return x*z-y*y
def dist(V,W):
    return max(abs(v-w) for v,w in zip(V,W))
def build(a,ap,b,bp,n):
    A,B=block(a,ap),block(b,bp)
    pairs=((0,0),(0,1),(1,1))
    S=tuple((1+2*n)*(i==j)+2*sinh(3)**2*(entry(A,A,i,j)+entry(B,B,i,j)) for i,j in pairs)
    D=tuple(sinh(6)*(entry(A,B,i,j,-1)+entry(B,A,i,j,-1)) for i,j in pairs)
    return S,tuple(x+y for x,y in zip(S,D)),tuple(x-y for x,y in zip(S,D))
for name in ("SRC","L1"):
    for grid in ("fine","coarse"):
        rec=X[name] if grid=="fine" else X[name]["coarse"]
        a,ap,b,bp=[complex(*rec["overlaps_re_im"][k]) for k in ("alpha","alpha_prime","beta","beta_prime")]
        S,E0,Epi=build(a,ap,b,bp,rec["nU"])
        Sf,E0f,Epif=build(a,ap,-b,-bp,rec["nU"])
        residual=max(dist(S,flat(rec["S"])),dist(Epi,flat(rec["E"])),dist(Sf,S),dist(E0f,Epi),dist(Epif,E0))
        assert residual < 1e-11
        assert min(det(E0),det(Epi),det(S)) > 1
        assert abs(det(E0)-det(Epi))>1
        print(name,grid,"det E(13), det E(5), residual: %.10f %.10f %.3g"%(det(Epi),det(E0),residual))
