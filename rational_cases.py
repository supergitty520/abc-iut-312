"""Emit complete denominator/cubic-coefficient ranges for rational_sieve.cpp."""
import math
import sys
from legendre_check import primes_through


def iroot(n, k):
    if n == 0:
        return 0
    y = 1 << ((n.bit_length()+k-1)//k)
    while True:
        r = ((k-1)*y + n//y**(k-1))//k
        if r >= y:
            assert y**k <= n < (y+1)**k
            return y
        y = r


def denominators(bound):
    primes = list(primes_through(iroot(bound//135,6)))[2:]

    def extend(b, radical, i):
        for a2 in range(bound.bit_length()):
            t = b * 2**a2
            if t > bound:
                break
            n3 = 0
            while t <= bound:
                nu = 3 if n3 <= 3 else 9-n3
                top = b * 3**max(-nu,0)
                bottom = radical**6 * 3**max(nu,0)
                if top >= 5*bottom:
                    yield t, top, bottom
                t *= 3
                n3 += 1
        for j in range(i,len(primes)):
            p = primes[j]
            if (radical*p)**6 * 135 > bound:
                break
            a = b*p
            while a <= bound:
                yield from extend(a,radical*p,j+1)
                a *= p
    yield from extend(1,1,0)


def cubefree(limit):
    primes = list(primes_through(limit))[2:]

    def extend(x, d, i):
        yield x,d
        for j in range(i,len(primes)):
            p = primes[j]
            if p*x > limit:
                break
            for multiplier in (p,p*p):
                yield from extend(p*x, d*multiplier, j+1)
    return sorted(extend(1,1,0))


def ranges(bound):
    ds = list(denominators(bound))
    assert len(ds) == len(set(t for t,_,_ in ds))
    xs = cubefree(max((iroot(u//(5*v),4) for t,u,v in ds),default=0))
    total, count = 0, 0
    print(bound)
    for t,u,v in ds:
        for x,d in xs:
            if 5*x**4*v > u:
                break
            if math.gcd(x,t) > 1:
                continue
            y_limit = iroot(u//(v*5*x**4),3)
            for i in range(3 if t%2 else 1):
                for j in range(3 if t%3 else 1):
                    r0 = d*2**i*3**j
                    z_limit = iroot(bound//r0,3)
                    if z_limit:
                        count += 1
                        total += z_limit
                        print(t,r0,z_limit,y_limit)
    print(0,0,count,total)
    print(f"bound={bound} denominators={len(ds)} ranges={count} z={total}",file=sys.stderr)


if __name__ == '__main__':
    if len(sys.argv)!=2 or not 1 <= int(sys.argv[1]) <= 10**18:
        raise SystemExit("include an upper bound between 1 and 10^18")
    ranges(int(sys.argv[1]))
