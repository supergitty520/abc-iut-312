"""Uniform arithmetic check for FAMILY.md. Python 3.10+, no dependencies.

Relies on both support certificates and the stronger, four-doubling
height certificate listed in RAW.md. --sieve independently counts primes.
"""
from fractions import Fraction as Q
from math import gcd,isqrt
from sys import argv
from cert_support import count_primes
from cert_margin import ln,fmt
from raw_data import P,R,ELL,VALUES,BASE,B,initial
from cert_local import jacobian

INTERVALS = [
    ("B",3800000000,Q(501,1000)),
    ("B",4000000000,Q(501,1000)),
    ("A",5200000000,Q(501,1000)),
    ("B",5300000000,Q(1)),
    ("B",5500000000,Q(1)),
    ("B",5600000000,Q(1)),
]
WITNESSES = {
    "A":[(11,8,-2),(13,7,-2),(17,7,0),(19,0,0),(23,16,0),(29,14,-6)],
    "B":[(11,9,-6),(13,12,2),(17,5,-2),(19,12,6),(23,8,-4)]
}


def image_test(name):
    x = 0
    for p,w,a in WITNESSES[name]:
        assert all(p % t for t in range(2,isqrt(p)+1))
        u,v,z,k = map(int,jacobian(VALUES[name][0],p,BASE,B,True))
        assert k >= 1 and (B*u*z*(B-w*w)) % p
        assert v*pow(z,-3,p) % p == w
        assert 1+sum((y*y-(B*t*t-1)*(B*t-w)) % p == 0
                     for y in range(p) for t in range(p)) == p+1-a
        h,t = 2,a
        for _ in range(2,241):
            h,t = t,a*t-p*h
        x = gcd(x,p**240+1-t)
    print(name, "gcd of point counts",x)
    assert x == 2794176000 < 3800000000


def window(name,lo,hi,f):
    # Upper interval estimates; signs of coefficients are fixed.
    # 1 - beta, (V0-1), (T0-1), W and A'^(-1) decrease with ell.
    assert 3800000000 <= lo <= hi <= ELL and f in (1,Q(501,1000))
    _,(a,b),_ = VALUES[name]
    H = {"A":4405000000, "B":10991000000}[name]
    assert H < 15*lo and 10*hi+1 < P and 60*hi+1 < P
    X = Q(4,lo+1)
    W = 1+X
    beta = 1-Q(12,lo*(lo+1))
    T = W+f*X
    V = W+X
    lower_T = 1+Q(4,hi+1)*(1+f)
    bad = (T-beta)*H + ln(P,V-beta/6-a*lower_T) + ln(R,V-beta/6-b*lower_T)
    c5 = 2 if name == "B" else Q(43,12)
    good = sum(ln(p,W*c+X) for p,c in ((2,Q(91,12)),(3,Q(25,6)),(5,c5),
                                         (7,Q(1,2)),(hi,3+Q(3,lo-2))))
    good += ln(355,W)+ln(113,-W)+ln(2,Q(1,2))
    return bad+good


def bound(name,lower,f):
    # One subinterval for each 25 million integers.
    step = 25000000
    return max(window(name,z,min(z+step-1,ELL),f)
               for z in range(lower,ELL+1,step))


def count_sieve(lo,hi):
    # Inclusive odd sieve, never holds the full interval in memory.
    start = lo | 1
    k = isqrt(hi)
    mask = bytearray([1])*(k+1)
    primes = []
    for p in range(2,k+1):
        if not mask[p]:
            continue
        if p != 2:
            primes.append(p)
        if p*p <= k:
            mask[p*p::p] = bytes((k-p*p)//p+1)
    total = 0
    for l in range(start,hi+1,4000000):
        last = min(hi,l+3999998)
        n = (last-l)//2+1
        mark = bytearray([1])*n
        for p in primes:
            root = (-l) % p
            if root % 2:
                root += p
            i = root//2
            if i < n:
                mark[i::p] = bytes((n-1-i)//p+1)
        total += mark.count(1)
    return total


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    initial()
    assert ELL == 6000000001 and ln(ELL,Q(1)) < 23
    assert 12*1000 < isqrt(3800000000)-1
    for name in "AB":
        image_test(name)
    last = count_primes(ELL)
    counts = {}
    for name,l,f in INTERVALS:
        total = bound(name,l,f)
        counts[l] = last-count_primes(l-1)
        print(name,l,f,counts[l],fmt(total),flush=True)
        assert total < 0
    if "--sieve" in argv:
        n = 0
        t = ELL
        for l in sorted(counts,reverse=True):
            n += count_sieve(l,t)
            assert n == counts[l]
            print("direct sieve",l,n,flush=True)
            t = l-1
