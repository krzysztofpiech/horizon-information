"""Cross-check projected traces for a centered one-mode Gaussian with vacuum I."""
from decimal import Decimal as D, localcontext
def tail(V,levels):
    with localcontext() as ctx:
        ctx.prec=80
        a,b,c=[D(str(v)) for v in (V[0][0],V[0][1],V[1][1])]
        # G(z) = 2/sqrt(det[(1+z)I+(1-z)V]); 2 H G' + H' G = 0.
        h0=(1+a)*(1+c)-b*b
        h1=2*(1-a*c+b*b)
        h2=(1-a)*(1-c)-b*b
        prev,p=D(0),2/h0.sqrt()
        rest=D(1)
        for n in range(levels):
            rest-=p
            prev,p=p,-((2*n+1)*h1*p+2*n*h2*prev)/(2*(n+1)*h0)
        return rest
if __name__=='__main__':
    assert abs(tail([[3,0],[0,3]],10)-D(2)**-10)<D('1e-70')
    assert tail([[1,0],[0,1]],1000)==0
