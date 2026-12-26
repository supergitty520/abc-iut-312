"""Prove upper bounds on log(c) without computing the full rational point.

Run with gmpy2 for speed (a standard-library fallback is available but slow).
Heights here use one half of the logarithmic height of the x coordinate.
"""
from cert_data import *
from itertools import combinations
from legendre_check import log_interval,SCALE
try:
    import gmpy2
    Z,gcd_fast=gmpy2.mpz,gmpy2.gcd
except ImportError:
    Z,gcd_fast=int,gcd


def log_bounds(n):
    # Using just the top 50 bits is sufficient.
    assert n>0
    d=max(0,n.bit_length()-50)
    a=int(n>>d)
    lo=log_interval(a)[0]+d*log_interval(2)[0]
    hi=log_interval(a+(1 if d else 0))[1]+d*log_interval(2)[1]
    return Q(lo,SCALE),Q(hi,SCALE)


@lru_cache(None)
def canonical(x,steps,constant=B,err=250):
    a,b=Z(x.numerator),Z(x.denominator)
    for _ in range(steps):
        u,w=a**3,constant*b**3
        a,b=a*(u-8*w),4*b*(u+w)
        k=gcd_fast(a,b)
        a//=k
        b//=k
    lo,hi=log_bounds(max(abs(a),abs(b)))
    tail=Q(err,6)
    return (lo/2-tail)/4**steps,(hi/2+tail)/4**steps


def height_bound(data,steps):
    initial(data)
    assert log_bounds(144*B**3)[1]<250 and 144*B**3>8*B+1
    ell,v,t,orders,limit,cap=data
    total=sum(v)
    terms=[(a*(2*a-total),Q(x)) for a,(x,y) in zip(v,BASIS)]
    for i,j in combinations(range(len(v)),2):
        x,_=affine(BASIS[i],BASIS[j])
        terms.append((v[i]*v[j],x))
    lo=hi=0
    for k,x in terms:
        a,b=canonical(x,steps)
        lo+=min(k*a,k*b)
        hi+=max(k*a,k*b)
    upper=hi+Q(250,6)
    print(ell,"canonical height interval",lo.numerator//lo.denominator,
          -(-hi.numerator//hi.denominator),"log c upper",-(-upper.numerator//upper.denominator),
          flush=True)
    assert 0<lo and upper<limit
    return upper


if __name__=="__main__":
    for z in (LEG41,LEG31,GEN41):
        height_bound(z,7)
