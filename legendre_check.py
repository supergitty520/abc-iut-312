"""Verify the rational-cross-ratio inequality in LEGENDRE.md for a local list.

Usage: .work/abc_enumerate 100000000 | python3 -B legendre_check.py
The list consists of rows c a, a <= c-a. The identities and log bounds
use integer or rational arithmetic only. The summary reports the smallest
interval only among the candidates left by the two symbolic inequalities.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, isqrt, prod
import sys


def primes_through(limit):
    composite = bytearray(limit+1)
    for k in range(2, limit+1):
        if not composite[k]:
            yield k
            for j in range(k*k,limit+1,k):
                composite[j] = 1


PRIMES = list(primes_through(15000))
SCALE = 10**12


def factors(n):
    assert 0 < n < 200000001
    out = {}
    for p in PRIMES:
        if p*p > n:
            break
        if n % p == 0:
            power = 0
            while n % p == 0:
                power += 1
                n //= p
            out[p] = power
    if n > 1:
        out[n] = 1
    return out


def log_small(y):
    assert 1 <= y <= 2
    z = (y - 1) / (y + 1)
    m = 14
    lo = 2 * sum(z**k/k for k in range(1, 2*m, 2))
    return lo, lo + 2*z**(2*m+1) / ((2*m+1)*(1-z*z))


TWO = log_small(Q(2))


@lru_cache(None)
def log_interval(n):
    k = n.bit_length()-1
    a, b = log_small(Q(n,2**k))
    return int((a+k*TWO[0])*SCALE), int((b+k*TWO[1])*SCALE)+1


def bound(f, ell):
    beta = 1-Q(8,ell*(ell+1))
    beta1 = 1-Q(12,ell*(ell+1))
    lo, hi = log_interval(ell)
    for p, n in f.items():
        if p == ell or n % ell == 0:
            continue
        t = ell*min(3//gcd(3,n),p-1)
        k, power, g = 1, p, 0
        while power < t:
            g = max(g, 1+k-Q(2*power,t))
            k += 1
            power *= p
        coeff = max(1-beta*n/3, g-beta1*n/3)
        l, u = log_interval(p)
        lo += min(l*coeff, u*coeff)
        hi += max(l*coeff, u*coeff)
    return lo, hi


def auxiliaries(f):
    odd = prod(p**n for p,n in f.items())
    cube = prod(f)**3
    if odd <= cube:
        return
    for p,n in f.items():
        if p >= 5 and cube*p**n < odd:
            yield p
    # Every prime in the second group is <= floor((odd / cube)^(1/3)).
    # Stop at the first integer k with k^3*cube >= odd, using no floats.
    stop = 5
    while stop**3*cube < odd:
        stop += 1
    for ell in primes_through(stop-1):
        if ell >= 5 and ell not in f:
            yield ell


def check(rows):
    last = (0,0)
    count = 0
    candidates = []
    for row in rows:
        c,a = map(int,row.split())
        b = c-a
        assert 1 <= a <= b and gcd(a,b) == 1 and last < (c,a)
        last = (c,a)
        f = factors(a) | factors(b) | factors(c)
        assert prod(p**n for p,n in f.items()) == a*b*c
        assert prod(f) < c
        del f[2]
        count += 1
        for ell in auxiliaries(f):
            lo, hi = bound(f,ell)
            candidates.append((lo,hi,ell,a,b,c))
    assert count > 0, "expected a nonempty ABC triple table"
    if len(sys.argv) == 2:
        expected = int(sys.argv[1])
        if count != expected:
            raise ValueError(f"expected {expected} rows, got {count}")
    print("ABC triples",count,"candidates",len(candidates))
    if not candidates:
        return
    candidates.sort()
    print("distinct triples",len({z[3:] for z in candidates}),"largest ell",max(z[2] for z in candidates))
    failures = [v[2:] for v in candidates if v[0] <= 0]
    if failures:
        print("inconclusive candidates", len(failures), failures[:20])
        raise ArithmeticError("a local lower bound was not positive")
    lo,hi,*data = candidates[0]
    print("minimum on remaining candidates, ell,a,b,c",data)
    print("scaled by",SCALE,"outward rounded lower and upper bounds",lo//1,hi//1+1)
    if len(candidates)>1:
        print("runner-up lower bound",candidates[1][0]//1)
        assert candidates[1][0] > hi


if __name__ == "__main__":
    if sys.flags.optimize:
        raise SystemExit('run with assertions enabled')
    check(sys.stdin)
