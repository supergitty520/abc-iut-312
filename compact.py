"""GEN50. Exact integer certificate for COMPACT.md, Python 3.10+ and gmpy2.

Run python3 -B compact.py with assertions enabled. Does not write any files.
No search data, networking or external services. The curve and its 17 integral
points are from N. D. Elkies, ANTS XVI, below equation (43).
"""
from fractions import Fraction as Q
from math import gcd, isqrt
import gmpy2 as g

P = 2195745961
R = 413891567044514092637683
ELL = 10000121
D = P*R
B = 27*D
XS = (-110315760690, -218829008658, 194693247690, -12083686365, 179588218407,
      660796972800, 481938369495, 532637728899, 891937317975, 1556910033324,
      1369152212199, -249954149276, 527526224524, 2095375244992, 3020920353232,
      45908680009155, 209109621212430)
V = (28, -428, 221, 53, -199, 468, 137, -125, -40, 58, 0, -276, -224, 480,
     40, 60, 73)


def prime(p):
    if p < 10**7 or p == ELL:
        assert p >= 2 and all(p % d for d in range(2, isqrt(p)+1))
        return
    factors = {
        P: (2, 3, 5, 18297883),
        18297883: (2, 3, 17, 59797),
        R: (2, 3, 73, 26076647, 36237707847437),
        26076647: (2, 61, 211, 1013),
        36237707847437: (2, 19, 11519, 41393519),
        41393519: (2, 41, 504799)
    }[p]
    k = p-1
    for q in factors:
        assert q < p and k % q == 0
        prime(q)
        while k % q == 0:
            k //= q
    assert k == 1
    assert any(pow(a, p-1, p) == 1 and
               all(gcd(pow(a, (p-1)//q, p)-1, p) == 1 for q in factors)
               for a in range(2, 1000))


def reduce_point(x,y,z):
    assert z
    t = g.gcd(x,z*z)
    d = g.isqrt(t)
    assert d*d == t and z % d == 0 and y % (d*t) == 0
    if z < 0:
        z, y = -z, -y
    return g.divexact(x,t), g.divexact(y,d*t), g.divexact(z,d)


def add(X,Y):
    if X is None:
        return Y
    if Y is None:
        return X
    x,y,z = X
    u,v,w = Y
    if X == Y:
        h = 3*x*x
        t = 4*x*y*y
        a = h*h-2*t
        return reduce_point(a,h*(t-a)-8*y**4,2*y*z)
    r = v*z**3-y*w**3
    x0 = x*w*w
    h = u*z*z-x0
    a = r*r-h*h*(h+2*x0)
    return reduce_point(a,r*(x0*h*h-a)-y*w**3*h**3,h*z*w)


def point():
    assert len(XS) == len(V) == 17
    pts = []
    for x,v in zip(XS,V):
        y = isqrt(x**3+B)
        assert y > 0 and y*y == x**3+B
        pts.append((g.mpz(x),g.mpz(y if v > 0 else -y),g.mpz(1)))
    T = None
    for k in reversed(range(max(map(abs,V)).bit_length())):
        S = None
        for v,pt in zip(V,pts):
            if (abs(v) >> k) & 1:
                S = add(S,pt)
        T = add(add(T,T),S)
    a,b,c = T
    assert c > 0 and g.gcd(a,c) == 1 and g.gcd(b,c) == 1
    assert b*b == a**3 + B*c**6
    bits = tuple(x.bit_length() for x in T)
    assert bits == (12212022,18318035,6105993)
    assert 7*bits[2] < 10*4300000
    assert c % 4 == 2 and (a*b) % 2 and (a*b*c) % 3
    assert a % 8 == 1 and a % 3 == 1
    assert c % P**5 == 0 and c % P**6 != 0 and c % R and a % R
    assert g.gcd(c, g.primorial(ELL+1)) == 2
    print("equation, coprimality, valuations and primorial passed",bits)
    # Check the integral model including c4, c6 and discriminant numerator.
    s = 1 if b % 4 == 3 else -1
    u = int(-s*b*g.invert(a,1728) % 1728)
    assert u % 4 == 1 and (u*u-a) % 1728 == 0
    A4 = (u*u-a)//48
    t = -u**3+72*u*A4-s*b
    assert t % 864 == 0 and -u**3+72*u*A4-864*(t//864) == s*b
    assert a**3-b*b == -1728*D*(c//2)**6
    return a,b,c


def ordinary(T):
    a,b,c = T
    p = ELL
    w = g.invert(c,p)
    x, y = int(a*w*w % p), int(b*w**3 % p)
    assert (x,y) == (4571676,4149846)
    assert (4*(-3*x)**3+27*(-2*y)**2) % p
    n = bytearray(p)
    for i in range(1,(p+1)//2):
        n[i*i % p] = 2
    n[0] = 1
    tr = p-sum(n[((i*i-3*x)*i-2*y) % p] for i in range(p))
    assert tr == -105 and tr % p
    print("short curve trace at ell",tr)


def log_bounds(x):
    # atanh expansion on [1,2], positive tail bounded by a geometric series
    def log_unit(y):
        assert 1 <= y <= 2
        t = (y-1)/(y+1)
        L = sum(2*t**j/j for j in range(1,30,2))
        return L, L+2*t**31/(31*(1-t*t))
    j = x.bit_length()-1
    a,b = log_unit(Q(2))
    c,d = log_unit(Q(x,2**j))
    return j*a+c, j*b+d


def upper(x,coef):
    lo,hi = log_bounds(x)
    return max(coef*lo,coef*hi)


def show(name,x):
    print(name, -((-x.numerator*10**7)//x.denominator), "times 10^-7 (rounded up)")


def margin():
    assert log_bounds(2)[1] < Q(7,10)
    assert upper(355,Q(1))+upper(113,Q(-1))+upper(2,Q(1,2)) < Q(3,2)
    A = Q(ELL+1,4)
    W = 1+1/A
    V0 = W+1/A
    beta = 1-Q(12,ELL*(ELL+1))
    bad = ((V0-beta)*4300000 + upper(P,-4*V0-beta/6)
           + upper(R,V0-beta/6))
    good = (W*Q(3,2) + sum(upper(p,W*z+12/A) for p,z in
                         [(2,3),(3,4),(ELL,Q(2001,1000))]))
    assert bad < -Q(408676062,10**7) and good < Q(402263264,10**7)
    assert bad+good < -Q(6412798,10**7)
    for name,x in [("poles and input",bad),("other places",good),("sum",bad+good)]:
        show(name,x)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for p in (P,R,ELL):
        prime(p)
    assert 6*ELL+2 < P < R and D % 8 == 3
    assert pow(-7,(ELL-1)//2,ELL) == ELL-1
    ordinary(point())
    margin()
