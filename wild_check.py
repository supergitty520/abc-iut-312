"""Finite arithmetic checks in WILD.md. Run Python 3.8 or later."""


def small_residues():
    expected = {5: [11, 22], 7: [36, 36, 44], 11: [79, 122, 79, 178, 112],
                13: [158, 222, 119, 158, 261, 222]}
    for ell, target in expected.items():
        m = (ell - 1) // 2
        row = []
        for t in range(1, m + 1):
            residues = [3 * t * j**2 % (6 * ell) for j in range(1, m + 1)]
            assert len({i % ell for i in residues}) == m
            assert 0 not in {i % ell for i in residues}
            total = sum(i - 2 for i in residues if i % ell != 1)
            assert total >= m * (m + 1 - t)
            row.append(total)
        assert row == target and min(row) > m**2
        print("label residues", ell, row)


def is_prime(n):
    from math import isqrt
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def sample():
    p = next(i for i in range(343, 20000, 342) if is_prime(i))
    assert p > 31 and p % 342 == 1
    modulus = 19**2
    root = next(i for i in range(2, modulus, 19) if pow(i, p, modulus) == (p + 1) % modulus)
    a = 1 + 3*p * ((3 * pow(root, -1, modulus) - 1) * pow(3*p, -1, modulus) % modulus)
    assert (a - 1) % (3*p) == 0
    assert a * root % modulus == 3
    assert (4 + 27 * (a * root)**2) % modulus == 13 * 19
    assert pow(2, p, 3) == (p + 1) % 3
    assert sum((y*y - x**3 - x - 2) % 3 == 0 for x in range(3) for y in range(3)) == 3
    assert pow(-12, 5, 11) == 10
    assert (2 * (4-1)*(4-2) * (9-1)*(9-3) * (25-1)*(25-5)) % 11 != 0
    print("wild unselected example", p, a, root)


if __name__ == "__main__":
    small_residues()
    sample()
