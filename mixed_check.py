"""Rational arithmetic checks for MIXED.md, without numerical rounding."""
from math import isqrt, lcm
from fractions import Fraction as F


def coeff(m, t):
    return sum(j*j*t**j for j in range(1, m+1))/m


def verify():
    n = 10011
    p = n*n-2
    assert p == 100220119
    assert all(p%i for i in range(2, isqrt(p)+1))
    assert p > 4096*27*5*2*7
    step = lcm(32, 2*(p-1), 15, 7)
    print("p =", p, "step =", step)
    assert step % 15 == step % 7 == step % 32 == step % (2*(p-1)) == 0
    for m in (120, 120+step):
        t = 4*pow(2*n, m//2, p) % p
        assert t == 72361936 and (1-4*t) % p == 11212614
        assert t not in (0, 1)
        assert m % 15 == 0 and m % 7
        assert 6*6 % 17 == 2
        t17 = 4*pow(n+6, m//2, 17) % 17
        assert t17 == 4 and (1-4*t17) % 17 == 6**2 % 17
    lam = (1+6)*pow(2, -1, 17) % 17
    assert lam == 12
    pts = [(x, y) for x in range(17) for y in range(17)
           if (y*y-x*(x-1)*(x-lam)) % 17 == 0]
    tr = 17-len(pts)
    assert 1+len(pts) == 12 and tr == 6
    assert (tr*tr-4*17) % 7 not in {i*i % 7 for i in range(7)}
    print("points =", 1+len(pts), "trace =", tr)
    assert coeff(3, F(1, 2)) == F(7, 8)
    assert coeff(5, F(1, 2)) == F(141, 160)
    eps = F(1, 10**10)
    lo = 5204100118*eps
    hi = lo+eps
    assert F(13, 25) < lo < hi < F(521, 1000)
    assert coeff(5, lo) < 1 < coeff(5, hi)
    assert max(coeff(m, hi) for m in (2, 3)) < 1
    assert 36*hi**6 < 1 and F(7, 6)**2*hi < 1
    print("density threshold bracket =", float(lo), float(hi))
    D, a = F(6, 7), F(120, 14)
    for j in (1, 2, 3):
        u = 1 + (j+1)*D/2 - j*j*a/2
        b = -j*j*a/2**(j+1)
        assert u < b
        print("j =", j, "averaged upper =", u, "literal lower =", b, "gap =", b-u)


if __name__ == "__main__":
    verify()
