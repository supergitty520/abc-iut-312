"""Independent four-doubling height bounds for A and B in RAW.md.

Run with python3 -B raw_height_alt.py. Only the project input data and
the Python standard library are needed. See HEIGHT_ALT.md for the proof.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd

from raw_data import AFFINE, B, P, R, VALUES, initial


STEPS = 4
SCALE = 10**15
TERMS = 16
TOP_BITS = 60


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def log_unit(x):
    """Enclose SCALE * log(x) by integers for rational 1 <= x <= 2."""
    assert isinstance(x, Fraction) and 1 <= x <= 2
    z = (x - 1) / (x + 1)
    z2 = z * z
    total = Fraction(0)
    power = z
    for j in range(TERMS):
        total += 2 * power / (2 * j + 1)
        power *= z2
    tail = 2 * power / ((2 * TERMS + 1) * (1 - z2))
    return floor(SCALE * total), ceil(SCALE * (total + tail))


LOG_TWO = log_unit(Fraction(2))


def log_int(n):
    """Enclose SCALE * log(n) without taking powers of a huge rational."""
    assert isinstance(n, int) and n > 0
    exponent = n.bit_length() - 1
    shift = max(0, exponent + 1 - TOP_BITS)
    top = n >> shift
    denominator = 1 << (exponent - shift)
    low = log_unit(Fraction(top, denominator))[0]
    high = log_unit(Fraction(top + int(shift > 0), denominator))[1]
    return low + exponent * LOG_TWO[0], high + exponent * LOG_TWO[1]


def sum_x(first, second):
    x, y = first
    u, v = second
    assert x != u
    slope = (v - y) / (u - x)
    a = slope**2 - x - u
    b = slope * (x - a) - y
    assert b**2 == a**3 + B
    return a


def reduced_double(x):
    num, den = x.numerator, x.denominator
    w = num**3 + B * den**3
    assert w != 0
    return Fraction(num * (w - 9 * B * den**3), 4 * den * w)


def stable_gcd(x, z):
    """Check the invariant congruences for all subsequent doublings."""
    assert z > 0 and gcd(x, z) == 1 and gcd(x, 7 * P * R) == 1
    g = 1
    if x % 2 == 0:
        assert x % 4 == 0 and z % 2 != 0
        g *= 64
    if x % 3 == 0:
        assert (x // 3 - z) % 3 == 0 and z % 3 != 0
        g *= 81
    return g


def canonical_bounds(t):
    for _ in range(STEPS):
        t = reduced_double(t)
    x, z = t.numerator, t.denominator
    g = stable_gcd(x, z)
    m = max(abs(x)**3, B * z**3)
    # log(7m / (8g)) and log(9m / g), divided by 6 * 4^STEPS.
    lo = log_int(7 * m)[0] - log_int(8 * g)[1]
    hi = log_int(9 * m)[1] - log_int(g)[0]
    den = SCALE * 6 * 4**STEPS
    return Fraction(lo, den), Fraction(hi, den)


def check():
    if not __debug__:
        raise SystemExit("enable assertions")
    initial()
    assert B == 2**4 * 3**3 * 7**3 * P * R and B < 2**129
    assert (B // 27) % 9 == 2
    assert len(AFFINE) == 17
    assert all(isinstance(x, Fraction) and isinstance(y, Fraction)
               and y**2 == x**3 + B for x, y in AFFINE)
    singles = [canonical_bounds(x) for x, _ in AFFINE]
    pairs = {(i, j): canonical_bounds(sum_x(AFFINE[i], AFFINE[j]))
             for i, j in combinations(range(17), 2)}
    assert len(pairs) == 136

    for name in ("A", "B"):
        v, _, limit = VALUES[name]
        s = sum(v)
        terms = [(k * (2 * k - s), bounds) for k, bounds in zip(v, singles)]
        terms.extend((v[i] * v[j], bounds) for (i, j), bounds in pairs.items())
        lo = hi = Fraction(0)
        for k, (a, b) in terms:
            lo += k * (a if k >= 0 else b)
            hi += k * (b if k >= 0 else a)
        upper = 3 * hi + 150
        assert 0 < lo <= hi and upper < limit
        # Strict outward endpoints, including the case of integral bounds.
        print(name, "canonical height interval", ceil(lo) - 1, floor(hi) + 1,
              "log |u z| upper", floor(upper) + 1, "limit", limit)


if __name__ == "__main__":
    check()
