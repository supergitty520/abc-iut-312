"""Exact elementary divisors for power spans over unramified integers.

Run python3 -B witt_indices.py --check or python3 -B witt_indices.py 3 2 10
All computations are in O/(p^N) for a precision increased until every
elementary divisor is detected. No external packages or input files.
"""
from itertools import product
from math import isqrt
import argparse


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def polynomial(p, d):
    """Monic polynomial irreducible modulo p, by exhaustive trial division."""
    if d == 1:
        return [0, 1]
    tests = [list(c) + [1] for n in range(1, d // 2 + 1)
             for c in product(range(p), repeat=n) if c[0]]

    def divides(g, f):
        r = f.copy()
        for j in range(d - len(g) + 1, -1, -1):
            a = r[j+len(g)-1] % p
            if a:
                for i, b in enumerate(g):
                    r[j+i] -= a*b
        return all(x % p == 0 for x in r)

    for c in product(range(p), repeat=d):
        if c[0]:
            f = list(c) + [1]
            if not any(divides(g, f) for g in tests):
                return f
    raise ArithmeticError("no irreducible polynomial found")


class Unramified:
    def __init__(self, p, d, N):
        self.p, self.d, self.N = p, d, N
        self.q, self.mod = p**d, p**N
        self.f = polynomial(p, d)
        self.red = [(i, -v) for i, v in enumerate(self.f[:-1]) if v]
        self.zero = (0,)*d
        self.one = self.num(1)
        self.two = self.num(2)

    def num(self, n):
        return (n % self.mod,) + (0,)*(self.d-1)

    def add(self, x, y):
        return tuple((a+b) % self.mod for a, b in zip(x, y))

    def sub(self, x, y):
        return tuple((a-b) % self.mod for a, b in zip(x, y))

    def scale(self, n, x):
        return tuple(a*n % self.mod for a in x)

    def div(self, x, n):
        assert all(a % n == 0 for a in x)
        return tuple(a//n for a in x)

    def mul(self, x, y):
        if x == self.zero or y == self.zero:
            return self.zero
        if self.d == 1:
            return (x[0]*y[0] % self.mod,)
        d = self.d
        w = [0]*(2*d - 1)
        for i, a in enumerate(x):
            if a:
                for j, b in enumerate(y):
                    w[i+j] += a*b
        for j in range(d-2, -1, -1):
            if w[d+j]:
                for i, c in self.red:
                    w[j+i] += w[d+j]*c
        return tuple(a % self.mod for a in w[:d])

    def power(self, x, n):
        y = self.one
        while n:
            if n % 2:
                y = self.mul(y, x)
            n //= 2
            if n:
                x = self.mul(x, x)
        return y

    def inv(self, x):
        if self.d == 1:
            return (pow(x[0], -1, self.mod),)
        z, k = self.power(x, self.q - 2), 1
        while k < self.N:
            z = self.mul(z, self.sub(self.two, self.mul(x, z)))
            k *= 2
        assert self.mul(z, x) == self.one
        return z

    def order(self, x):
        v = self.N
        p = self.p
        for a in x:
            if a:
                if p == 2:
                    k = (a & -a).bit_length()-1
                else:
                    k = 0
                    while a % p == 0:
                        k += 1
                        a //= p
                v = min(v, k)
                if not v:
                    break
        return v

    def teich(self, x):
        for _ in range(1 + (self.N-1)//self.d):
            y = self.power(x, self.q)
            if y == x:
                return y
            x = y
        assert self.power(x, self.q) == x
        return x

    def reduce(self, cols):
        """Smith pivots with column operations. Retain ambient coordinates."""
        cols = [list(c) for c in cols]
        rows = list(range(len(cols[0])))
        bases, vals = [], []
        while rows and cols:
            best = self.N
            for i, c in enumerate(cols):
                for j in rows:
                    n = self.order(c[j])
                    if n < best:
                        best, a, b = n, i, j
                    if not best:
                        break
                if not best:
                    break
            if best == self.N:
                break
            t = self.p**best
            c = cols.pop(a)
            u = self.inv(self.div(c[b], t))
            c = [self.mul(z, u) for z in c]
            assert c[b] == self.num(t)
            vals.append(best)
            bases.append(c)
            for v in cols:
                if v[b] != self.zero:
                    k = self.div(v[b], t)
                    for j in rows:
                        v[j] = self.sub(v[j], self.mul(c[j], k))
            rows.remove(b)
        return vals, bases


def generators(p, d, s, cap):
    # Extra digits are required when forming the normalized differences.
    big = Unramified(p, d, cap + s)
    small = Unramified(p, d, cap)
    ops = []

    def add_operator(C):
        z = [C[0]] + [big.div(big.sub(C[i-1], C[i]), p**i) for i in range(1, s)]
        ops.append(([small.scale(1, a) for a in C], [small.scale(1, a) for a in z]))

    add_operator([big.num(pow(p, p**i, big.mod)) for i in range(s)])
    for k in range(d):
        teich = big.teich(tuple(int(j == k) for j in range(d)))
        conj = [big.power(teich, p**j) for j in range(d)]
        for t in ([2, 4] if p == 2 else [p]):
            C = [big.power(big.add(big.one, big.scale(t, conj[(-j) % d])), p**j)
                 for j in range(s)]
            add_operator(C)
    return small, ops


def run(p, d, s, cap):
    ring, ops = generators(p, d, s, cap)
    mul, add, sub = ring.mul, ring.add, ring.sub

    def times(op, v):
        C, z = op
        last = v[0]
        w = [mul(C[0], last)]
        for j in range(1, s):
            w.append(add(mul(C[j], v[j]), mul(z[j], last)))
            last = sub(last, ring.scale(p**j, v[j]))
        return w

    vals = [0]
    basis = [[ring.one] + [ring.zero]*(s-1)]
    for _ in range(s-1):
        newvals, basis = ring.reduce(basis + [times(op, v) for op in ops for v in basis])
        if vals == newvals:  # finite module, same cardinality and inclusion
            break
        vals = newvals
    return vals


def invariants(p, d, s):
    assert prime(p) and d > 0 and s > 0
    cap = max(6, s*s//(2*d))
    while True:
        vals = run(p, d, s, cap)
        if len(vals) == s:
            return tuple(vals)
        cap = 2*cap + 1


def check():
    count = 0
    for p in (2, 3, 5, 7):
        for d in range(1, 5):
            for s in range(1, 2*d + 6):
                vals = invariants(p, d, s)
                assert sum(t > 0 for t in vals) == max(0, s-d-2), (p, d, s, vals)
                if s == d + 3:
                    assert vals[-1] == (1 if p == 2 else 2), (p, d, s, vals)
                if s <= 2*d + 2 + int(p == 2):
                    expected = list(range(2, s-d))
                    if p == 2 and expected:
                        expected[0] = 1
                    assert list(filter(bool, vals)) == expected, (p, d, s, vals, expected)
                if p != 2 and 3 <= s <= 1+(p-1)*d:
                    u = sum(divmod(j-1, d)[0]*((j-1) % d + 1)
                            + d*((j-1)//d)*(((j-1)//d)-1)//2 for j in range(1, s))
                    u -= (s-2)//d + max(0, 2*(1+(s-3)//d)-p-1)
                    assert sum(vals) == u, (p, d, s, vals, u)
                if s in (d+3, 2*d+3):
                    assert tuple(run(p, d, s, 2*max(vals)+12)) == vals
                count += 1
    print(count, "unramified cases passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("params", nargs="*", type=int)
    args = parser.parse_args()
    if args.check:
        check()
    elif len(args.params) == 3:
        p, d, s = args.params
        vals = invariants(p, d, s)
        print("p, d, s =", p, d, s)
        print("O-module exponents:", vals)
        print("log_q index =", sum(vals))
    else:
        parser.error("use --check or give p d s")
