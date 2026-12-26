"""Arithmetic checks for GALOIS.md. Run with python3 -B galois_check.py."""
from fractions import Fraction as Frac
from math import lcm


def capped_orders(number, cap):
    """Remove all factors r with r**cap <= remaining number."""
    rest, r, small = number, 2, {}
    while r ** cap <= rest:
        while rest % r == 0:
            small[r] = small.get(r, 0) + 1
            rest //= r
        r += 1
    assert all(0 < exponent < cap for exponent in small.values())
    assert r ** cap > rest
    return small, rest, r


def local_bounds(n):
    p, ell = 17, 11
    assert n % 15 == 0 and n % ell != 0
    assert p > ell + 1
    assert [pow(p, i, 5) for i in range(1, 5)] == [2, 4, 3, 1]
    coeffs = [Frac(n * j * j, ell) for j in range(1, 6)]
    floors = [a // 1 for a in coeffs]
    ceils = [-((-a) // 1) for a in coeffs]
    assert all(u == v + 1 for u, v in zip(ceils, floors))
    term = Frac(40, 11)
    first = term - Frac(sum(ceils), 5)
    second = term - Frac(sum(floors), 5)
    coarse = 1 + term - Frac(sum(coeffs), 5)
    q = -Frac(n, 11)
    assert first < second < coarse < q
    assert q - second == Frac(10*n - 40, 11) - Frac(2, 5)
    return first, second, coarse, q


def main():
    t = 17**45
    assert all(t*(t-1) % p for p in [3, 5, 11])
    small, rest, cutoff = capped_orders(t-1, 11)
    pt = 1 + sum((y*y - x*(x-1)*(x-t)) % 3 == 0 for x in range(3) for y in range(3))
    assert pt == 4 and all((i*i+3) % 11 for i in range(11))
    assert (2*48*480) % 11
    assert 660 % lcm(15, 11, 2, 4, 10) == 0
    assert local_bounds(45) == tuple(Frac(x, 55) for x in (-2308, -2253, -2220, -225))
    for i in range(101):
        local_bounds(45+660*i)
    print("small factors:", small, "remaining digits:", len(str(rest)), "cutoff:", cutoff)
    print("bounds:", local_bounds(45))
    print("arithmetic checks passed, including 101 family exponents")


if __name__ == "__main__":
    main()
