"""Optional exact rational arithmetic for the GEN41 certificate.

Uses gmpy2. Significant memory and time. No integer coordinates are stored on
disk. All checks are deterministic. cert_height.py and the faster finite
field test in cert_support.py are sufficient without this direct check.
"""
import gmpy2 as g
from time import monotonic
from cert_point import linear
from cert_data import GEN41FULL, B, initial, P1, P2
from cert_margin import ln,fmt
from fractions import Fraction as Q


def verify():
    if not __debug__:raise SystemExit("enable assertions")
    start=monotonic()
    initial(GEN41FULL)
    ell,v,_,orders,upper,cap=GEN41FULL
    a,b,c=linear(v)
    print("bits",a.bit_length(),b.bit_length(),c.bit_length(),flush=True)
    assert c>0 and b*b==a**3+B*c**6
    assert c%4==2 and a*c%3 and a*b%2
    for p,m in zip((P1,P2),orders):
        assert g.is_divisible(c,p**m) and not g.is_divisible(c,p**(m+1))
    inv=g.invert(c,7)
    assert (a*inv**2%7,b*inv**3%7)==(6,3)
    log_upper=ln(2,Q(c.bit_length()))
    assert log_upper<upper
    print("equation and local tests passed, log c <",fmt(log_upper),flush=True)
    # Primitivity of a implies primitivity of b by the checked equation.
    del b
    assert g.gcd(a,c)==1
    del a
    print("reduced in",round(monotonic()-start,1),"seconds",flush=True)
    assert cap==5*ell+1
    assert g.gcd(c,g.primorial(cap))==2
    print("gcd=2, limit",cap,"seconds",round(monotonic()-start,1),flush=True)


if __name__=="__main__":verify()
