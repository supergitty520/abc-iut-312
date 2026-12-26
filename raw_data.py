"""Rational data for the ICARM 5355 comparison tests. No external modules.

Point coordinates from https://elliptic-rank.icarm.cloud/curve/5355
(ICARM, NSF Grant DMS 2425401). We choose the positive square roots.
"""
from fractions import Fraction as Q
from math import isqrt,gcd,lcm
from cert_data import FACTORS,certify_prime

if not __debug__:raise SystemExit("enable assertions")

P=3305847422693
R=1312719545984323365517
D=7**3*P*R
B=432*D
ELL=6000000001
CAP=10*ELL+1
X_ICARM=(
  "757573329793 -2116705797555 -769203050657 2783979928513 2922536900145 "
  "3388626073785 -1851211719105 -246871020695/4 184903737432015 635766945574845 "
  "69692757769369/9 -31027514938215/16 49022929756479/25 -31778006424891/25 "
  "558760636828569/100 124844700337874265/64 7757407459613095/41209").split()


def projective(x):
    a=x.numerator
    z=isqrt(x.denominator)
    assert z*z==x.denominator
    b=isqrt(a**3+B*z**6)
    assert b>0 and b*b==a**3+B*z**6
    return a,b,z


BASE=tuple(projective(4*Q(x)) for x in X_ICARM)
AFFINE=tuple((Q(x,z*z),Q(y,z**3)) for x,y,z in BASE)
VALUES={
 "A":((5357,9325,8028,-5187,-2322,2618,-11248,-1605,-3181,-1381,4529,-2849,-8378,3108,-3980,-5335,3904),(2,2),4450000000),
 "B":((-5285,-8953,-5861,846,-17306,1345,11958,12479,3068,1632,12293,-19200,25819,861,-1520,16039,-5694),(4,1),11200000000),
}
FACTORS.update({
 P:[2,617,34147,39227],
 R:[2,3,163,4991843,134444234777],
 4991843:[2,431,5791],
 134444234777:[2,23,1201,608389],
 ELL:[2,3,5]
})


def initial():
    for p in (P,R,ELL):certify_prime(p)
    assert P<R and P>60*ELL+1
    assert ELL%4==1 and CAP==60000000011
    assert B==16*(4*10047375884514418897613567832949774835+1)
    assert (B//16)%8==5 and (B//27)%9==2
    assert B%25==6
    assert all(len(v)==len(BASE)==17 and L<ELL*24 and
               all(6*e+1<ELL for e in orders) for v,orders,L in VALUES.values())
    assert CAP>3*10**10 # log CAP>24


def wide_input(name,lower,upper):
    v,orders,L=VALUES[name]
    Z=lcm(*(z for x,y,z in BASE))
    assert Z==12180 and lower>Z
    data=[f'{lower} {upper}']
    for x,y in AFFINE:
        a,b=x*Z**2,y*Z**3
        assert a.denominator==b.denominator==1
        assert a**3+B*Z**6==b*b
        assert max(len(str(a)),len(str(b)))<=38
        data.append(f"{a} {b}")
    data.append(" ".join(map(str,v)))
    return "\n".join(data)+"\n"


if __name__=="__main__":
    initial()
    for name in VALUES:
        print(name,wide_input(name,100001,CAP).splitlines()[-1])
