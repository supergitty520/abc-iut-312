"""Check local power spans by direct polynomial multiplication.
Use python3 -B polynomial_check.py. All coefficient rings are finite.
The small exhaustive cases use multivariate finite differences. For the other
cases only explicit spanning columns are tested, not a lower-bound proof.
"""
from itertools import product
from random import Random
from witt_indices import Unramified


def points(k, bound, cost, start=0):
    """Weak compositions of weighted sum <= bound, as lists of indices."""
    yield ()
    for i in range(start, k):
        if cost[i] > bound:
            return
        for rest in points(k, bound-cost[i], cost, i):
            yield (i,) + rest


def check(p, d, n, prec, compressed=False, exhaustive=False):
    # The two charts use twists sigma^{-j} to obtain ordinary scalar action.
    # (1) All z_j modulo t^{b p^j} (valid also past the first two breaks mod p).
    # (2) The constant slots and the two short blocks in POLYNOMIAL section 7.
    big = Unramified(p, d, prec+n)
    ring = Unramified(p, d, prec)
    b = max(1, (n-1)//d)
    if compressed:
        assert d < n <= 2*d
        r = n-d
        lengths = [0]+[p**j if j <= r else (p**(j-d) if j > d else 1)
                       for j in range(1, n+1)]
    else:
        lengths = [0] + [b*p**j for j in range(1, n+1)]
    width = sum(lengths)
    top = max(lengths)
    # A Teichmuller basis, with all its Frobenius conjugates.
    basis = [big.teich(tuple(int(i == j) for i in range(d))) for j in range(d)]
    conj = [[big.power(x, p**j) for x in basis] for j in range(d)]
    def sigma_on_coeffs(v, j):
        y = big.zero
        for a, u in zip(v, conj[j % d]):
            if a:
                y = big.add(y, big.scale(a, u))
        return y

    def times(f, g):
        h = [big.zero]*min(top, len(f)+len(g)-1)
        for i, a in enumerate(f):
            if a != big.zero:
                for k, c in enumerate(g[:len(h)-i]):
                    if c != big.zero:
                        h[i+k] = big.add(h[i+k], big.mul(a, c))
        return h

    def column(v):
        # v coefficients in the Teichmuller basis, in increasing degree.
        pol = [[sigma_on_coeffs(v[i:i+d], -j) for i in range(0, len(v), d)]
               for j in range(d)]
        prev = pol[0]
        out = []
        for j in range(1, n+1):
            for a in range(d):
                x = pol[a]
                y = x
                for _ in range(p-1):
                    y = times(y, x)
                pol[a] = y
            curr = pol[j % d]
            for i in range(lengths[j]):
                source = prev[i//p] if i % p == 0 and i//p < len(prev) else big.zero
                target = curr[i] if i < len(curr) else big.zero
                x = big.div(big.sub(source, target), p**j)
                out.append(ring.scale(1, x))
            prev = curr
        return out

    def inputs():
        if exhaustive:
            # Each entry is a polynomial of total degree at most p^n in
            # the Z_p coordinates. The sum of the positive input degrees
            # with multiplicities is < top. Newton interpolation therefore
            # needs only this finite downward closed set of integer points.
            costs = [i//d for i in range(d, d*top)]
            for a in points(d*(top-1), top-1, costs):
                for c in points(d, p**n-len(a), [1]*d):
                    v = [0]*(d*(2+a[-1]//d if a else 1))
                    for i in c:
                        v[i] += 1
                    for i in a:
                        v[i+d] += 1
                    yield v
        else:
            # Deterministic sample, including nonunits and long polynomials.
            rng = Random(100000*p+1000*d+n)
            if compressed:
                # In larger residue fields, inputs divisible by t modulo p
                # are too rare for a small uniform sample.
                for _ in range(2*top+8):
                    v = [rng.randrange(p**(prec+1)) for _ in range(d*top)]
                    v[:d] = [w-(w % p) for w in v[:d]]
                    yield v
            for _ in range(2*width+24):
                v = [rng.randrange(p**(prec+1)) for _ in range(d*top)]
                yield v

    cols = []
    count = 0
    for v in inputs():
        cols.append(column(v))
        count += 1
        if len(cols) >= 2*width+16:
            _, cols = ring.reduce(cols)
    vals, _ = ring.reduce(cols)
    vals += [prec]*(width-len(vals))
    coranks = [sum(t >= i for t in vals) for i in range(1, prec+1)]
    expected = sum(p**i-1 for i in range(1, n+1)
                   for j in range(i+1, n+1) if (j-i) % d == 0)
    assert coranks[0] == expected, (p, d, n, coranks, expected)
    if n == d+1:
        assert coranks == ([p-1, int(p > 2)] + [0]*prec)[:prec]
    if n == d+2 and d >= 2:
        more = [4, 2, 2] if p == 2 else [p*p+p-2, p+1, 2]
        assert coranks == (more + [0]*prec)[:prec], (p, d, n, coranks)
    if n == d+3 and d >= 3:
        more = [p**3+p*p+p-3, p*p+p+1-int(p == 2), p+2, 2]
        assert coranks == (more + [0]*prec)[:prec], (p, d, n, coranks)
    print("(p,d,n)", (p, d, n), "short" if compressed else "full",
          "exhaustive" if exhaustive else "sample", count, "columns   ", coranks,
          flush=True)


if __name__ == "__main__":
    for p, d, n in ((2, 1, 2), (3, 1, 2), (2, 2, 3)):
        check(p, d, n, 4, exhaustive=True)
    for p, d, n in ((2, 2, 3), (2, 2, 4), (3, 2, 3), (2, 3, 4)):
        check(p, d, n, 4, compressed=True, exhaustive=True)
    for p, d, n in ((2, 2, 4), (3, 2, 3), (5, 1, 2), (2, 3, 4)):
        check(p, d, n, 4)
    for p, d, n in ((2, 3, 5), (3, 2, 4), (5, 2, 4), (7, 2, 3)):
        check(p, d, n, 4, compressed=True)
    for p, d, n in ((2, 1, 3), (2, 2, 5), (3, 1, 3)):
        check(p, d, n, 1)
    for p in (2, 3):
        check(p, 3, 6, 5, compressed=True)
