"""Finite checks for the ICARM 5355 examples.

jacobian() returns a p-adic primitive triple (x,y,z), known modulo p^k.
Pass projective inputs (including non-unit z) to the addition formulas.
"""
from raw_data import *
from cert_local import jacobian


def ordp(x,p):
    assert x!=0
    d=0
    while x%p==0:
        d+=1
        x//=p
    return d


def local(name,p):
    v,orders,L=VALUES[name]
    x,y,z,k=jacobian(v,p,BASE,B,True)
    x,y,z=map(int,(x,y,z))
    u=x**3+4*B*z**6
    a,b,c,d=[ordp(h,p) for h in (x,y,z,u)]
    assert max(a,b,c,d)<k
    vt=a-2*c
    vw=b-3*c
    vj=ordp(64,p)+3*(d-6*c)-ordp(B,p)-6*vt
    if p==5:
        w=y*pow(z,-3,25)%25
        lifts=sorted((1+w*pow(h,-1,25))*13%25 for h in range(1,25) if (h*h-B)%25==0)
        assert len(lifts)==2
        if name=="B":assert lifts==[2,24]
        print("lambda mod 25",lifts)
    print(p,vt,vw,vj,"precision",k)
    return vt,vw,vj


def frobenius(name):
    v,orders,L=VALUES[name]
    for p in (19,11,13,17,23,29,31,37,41,43,47,53,59):
        x,y,z,k=map(int,jacobian(v,p,BASE,B,True))
        assert (B*x*z)%p
        w=y*pow(z,-3,p)%p
        # E0: Y^2=(B X^2-1)(B X-w)
        assert (B-w*w)%p
        size=1+sum(int((y*y-(B*x*x-1)*(B*x-w))%p==0)
                   for x in range(p) for y in range(p))
        a=1+p-size
        if pow(a*a-4*p,(ELL-1)//2,ELL)==ELL-1:
            print("irreducible",p,"t",x*pow(z,-2,p)%p,"w",w,"count",size,"trace",a)
            return
    raise ArithmeticError("no witness")


def check(name):
    initial()
    print(name,"v(t),v(w),v(J)")
    v,orders,L=VALUES[name]
    vt,vw,vj=local(name,2)
    assert (vt,vw)==(2,2) and vj>=14
    vt,vw,vj=local(name,3)
    assert (vt,vw)==(1,2) and vj>=6
    assert local(name,5)[2]==0
    vt,vw,vj=local(name,7)
    assert vt==1 and vw>=2 and vj==0
    for p,e in zip((P,R),orders):
        assert local(name,p)==(-2*e,-3*e,-6*e-1)
    frobenius(name)


if __name__=="__main__":
    for name in VALUES:check(name)
