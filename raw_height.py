"""Exact height interval for the rational source point (t,w).

Use gmpy2 for fast integer operations. No point search code required.
"""
from raw_data import *
from cert_data import affine
from cert_height import canonical, log_bounds
from itertools import combinations


def bound(name,steps=7):
    initial()
    assert log_bounds(144*B**3)[1]<300 and 144*B**3>8*B+1
    v,orders,cap=VALUES[name]
    total=sum(v)
    terms=[(a*(2*a-total),x) for a,(x,y) in zip(v,AFFINE)]
    for i,j in combinations(range(17),2):
        x,_=affine(AFFINE[i],AFFINE[j])
        terms.append((v[i]*v[j],x))
    lo=hi=0
    for k,x in terms:
        a,b=canonical(x,steps,B,300)
        lo+=min(k*a,k*b)
        hi+=max(k*a,k*b)
    upper=3*hi+150
    print(name,"canonical height interval",lo.numerator//lo.denominator,
          -(-hi.numerator//hi.denominator),"log |u z| upper",-(-upper.numerator//upper.denominator),
          flush=True)
    assert lo>0 and upper<cap
    return upper


if __name__=="__main__":
    for name in VALUES:bound(name)
