"""Integer checks for the quadratic-residue estimate in EXCESS.md."""


def pair_bound(ell):
    m = (ell - 1)//2
    twice_bonus = sum(max(0, min(ell - 2*i, 2*(4*i % ell) - ell))
                      for i in range(1, m+1))
    assert 21 * twice_bonus >= 2 * m * ell
    return twice_bonus


def verify(limit):
    from math import isqrt
    primes = [r for r in range(5, limit+1) if all(r % k for k in range(2, isqrt(r)+1))]
    equality = []
    for ell in primes:
        b = pair_bound(ell)
        m = (ell-1)//2
        qr = {j*j % ell for j in range(1, m+1)}
        assert len(qr) == m
        for values in (qr, set(range(1, ell))-qr):
            a = 2 * sum(values) - m * (m+1)
            assert a >= b
            if 21 * a == 2 * m * ell:
                equality.append((ell, sorted(values)))
    assert equality == [(7, [1, 2, 4])]
    print(f"{len(primes)} primes through {limit} passed. Equality cases {equality}")


if __name__ == "__main__":
    verify(104)
    verify(5000)


def improved():
    from math import isqrt
    small=[]
    double=[]
    for ell in range(5,10000):
        if any(ell%j==0 for j in range(2,isqrt(ell)+1)):
            continue
        m=(ell-1)//2
        a=sum(j*j%ell for j in range(1,m+1))
        v=min(a,m*ell-a)
        if 20*v < (7*ell+5)*m:
            small.append(ell)
        if 20*v < (9*ell+5)*m:
            double.append(ell)
            for t in range(1,2*ell,2):
                if t!=ell:
                    b=sum(t*j*j%(2*ell) for j in range(1,m+1))
                    assert 20*b >= (9*ell+5)*m
    print("exceptional modulus",small,"doubled tests",double)
    assert small==[7]
    assert double==[7,11,19,23,31,47,59,71,79,103,167,191,239,263,311,359,479]


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("assertions must be enabled")
    improved()
