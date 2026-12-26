"""Independent rational-point verification for the proposed comparison test.

Uses only integer arithmetic. Run with gmpy2, no FLINT or search program.
Data from N.D. Elkies, ANTS XVI (2024) section 4.2, equation 43.
"""
import gmpy2 as g
import sys

P1=2195745961
P2=413891567044514092637683
D=P1*P2
B=27*D
ELL=24000001
XS=[-110315760690,-218829008658,194693247690,-12083686365,179588218407,
    660796972800,481938369495,532637728899,891937317975,1556910033324,
    1369152212199,-249954149276,527526224524,2095375244992,3020920353232,
    45908680009155,209109621212430]
COEFFS=(527,541,-827,-572,710,36,1005,-998,1865,-280,228,-1030,1764,-1000,1674,-621,-904)
ALT=(736,609,-279,-585,-97,-298,144,-429,1041,358,-383,263,-366,-231,-123,-96,537)
ALT2=(-125,-47,-863,97,-564,1273,204,-309,665,-185,794,-1168,502,-136,364,-442,48)


def point(x):
    x=g.mpz(x)
    y=g.isqrt(x**3+B)
    assert y*y==x**3+B
    return x,y,g.mpz(1)


def reduce(x,y,z):
    assert z!=0
    # z is the denominator before reducing. Square gcd since y^2=x^3+B.
    h=g.gcd(x,z*z)
    d=g.isqrt(h)
    assert d*d==h and g.is_divisible(z,d) and g.is_divisible(y,d*h)
    if z<0:
        z,y=-z,-y
    return g.divexact(x,h),g.divexact(y,h*d),g.divexact(z,d)


def twice(P):
    x,y,z=P
    a=3*x*x
    t=y*y
    b=4*x*t
    r=a*a-2*b
    return reduce(r,a*(b-r)-8*t*t,2*y*z)


def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y,z=P
    u,v,w=Q
    a=x*w*w
    b=y*w**3
    h=u*z*z-a
    r=v*z**3-b
    xx=r*r-h*h*(h+2*a)
    return reduce(xx,r*(a*h*h-xx)-b*h**3,h*z*w)


def linear(v):
    basis=[point(x) for x in XS]
    P=None
    for level in reversed(range(max(abs(n).bit_length() for n in v))):
        Q=None
        for (x,y,z),n in zip(basis,v):
            if (abs(n)>>level)&1:
                Q=add(Q,(x,y if n>0 else -y,z))
        P=add(twice(P) if P else None,Q)
        print('bit',level,'denominator bits',P[2].bit_length(),flush=True)
    return P


def verify(v=COEFFS,cap=5*ELL+1):
    a,b,c=linear(v)
    assert c>0 and g.gcd(a,c)==g.gcd(b,c)==1
    assert b*b==a**3+B*c**6
    print("equation verified, bits",a.bit_length(),b.bit_length(),c.bit_length(),flush=True)
    # n has at most k bits implies log(n) < 0.694 k
    assert 694*c.bit_length()<20000000000 if v!=ALT2 else 694*c.bit_length()<22000000000
    assert c%4==2 and a*c%3 and a*b%2
    for p,m in ((P1,3),(P2,1)):
        assert g.is_divisible(c,p**m) and not g.is_divisible(c,p**(m+1))
        print("valuation",p,m,flush=True)
    for p in (5,7,17,29):
        inv=g.invert(c,p)
        print("reduced",p,int(a*inv**2%p),int(b*inv**3%p),flush=True)
    assert cap>=ELL+1
    print("testing support through",cap,flush=True)
    assert g.gcd(c,g.primorial(cap))==2
    print("support verified",flush=True)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit('assertions must be enabled')
    if len(sys.argv)>1 and sys.argv[1]=="alt":
        verify(ALT,ELL+1)
    else:
        verify()
