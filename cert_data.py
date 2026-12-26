"""Exact point and field parameters. Uses only Python's standard library."""
from fractions import Fraction as Q
from math import gcd,isqrt
from functools import lru_cache

P1=2195745961
P2=413891567044514092637683
D=P1*P2
B=27*D
XS=(-110315760690,-218829008658,194693247690,-12083686365,179588218407,
    660796972800,481938369495,532637728899,891937317975,1556910033324,
    1369152212199,-249954149276,527526224524,2095375244992,3020920353232,
    45908680009155,209109621212430)
BASIS=tuple((x,isqrt(x**3+B)) for x in XS)

# Proposed examples: prime ell, relation, t-coordinate of an isogeny preimage
# of the combination with coefficients reduced modulo 3 to {-1,0,1},
# exponent of P1 and P2, upper bound on log(c), trial division limit.
LEG41=(182900009,
       (-1286,-6218,8,2316,-4136,2917,4460,6124,-5133,-835,7185,-1510,-2266,5083,410,2197,797),
       Q(5129195266198249729343399104788739410432724401531257,
         21209149531807732908321140284863990366784), (4,1), 778000000, 1829000091)
LEG31=(36594001,
       (766,1578,2421,-1460,-920,-368,-1070,1129,-866,490,-180,2020,-1740,695,389,1049,1585),
       Q(2959970221390593639982048256019002885573910138537089,
         3466303990376822505411879267361180900), (3,1), 79000000, 365940011)
GEN31=(24000001,
       (527,541,-827,-572,710,36,1005,-998,1865,-280,228,-1030,1764,-1000,1674,-621,-904),
       None,(3,1),20000000,120000006)

GEN41=(170000009,
       (-2275,729,511,-133,2106,-1867,142,-461,-1623,-711,-971,44,3933,-2458,451,27,-3004),
       None,(4,1),200000000,170000010)

# Same combination with a larger support check for the full 30-torsion field.
GEN41FULL=(*GEN41[:4],194510350,5*GEN41[0]+1)

# Distinct prime divisors of p-1 for p>10^6. Checked recursively, including
# product coverage. No probabilistic primality tests.
FACTORS={
    2195745961:[2,3,5,18297883],
    18297883:[2,3,17,59797],
    413891567044514092637683:[2,3,73,26076647,36237707847437],
    26076647:[2,61,211,1013],
    36237707847437:[2,19,11519,41393519],
    41393519:[2,41,504799],
    182900009:[2,17,239,331],
    24000001:[2,3,5],
    36594001:[2,3,5,19,107],
    170000009:[2,21250001],
    21250001:[2,5,17]
}


@lru_cache(None)
def certify_prime(p):
    assert p>=2
    if p<=10**6:
        assert all(p%d!=0 for d in range(2,isqrt(p)+1))
        return
    k=p-1
    for q in FACTORS[p]:
        assert q<p and k%q==0
        certify_prime(q)
        while k%q==0:
            k//=q
    assert k==1
    assert any(pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1
               for q in FACTORS[p]) for a in range(2,10000))


def affine(P,R):
    if P is None:return R
    if R is None:return P
    x,y=P
    u,v=R
    if x==u and y+v==0:return None
    s=Q(3*x*x,2*y) if x==u else Q(v-y,u-x)
    z=s*s-x-u
    return z,s*(x-z)-y


def check_preimage(data):
    ell,v,t,orders,limit,cap=data
    if t is None:return
    P=None
    for (x,y),a in zip(BASIS,v):
        a=(a+1)%3-1
        if a:P=affine(P,(x,a*y))
    x,y=P
    assert t**3-4*D==x*t*t
    w=y*t**3/(t**3+8*D)
    assert w*w==t**3-D
    assert (2*w/t)**3-3*x*(2*w/t)-2*y==0


def initial(data):
    if not __debug__: raise SystemExit("enable assertions")
    ell,v,t,orders,limit,cap=data
    assert len(v)==len(XS)==17
    assert all(y>0 and y*y==x**3+B for x,y in BASIS)
    for p in (ell,P1,P2):
        certify_prime(p)
    assert P1<P2 and cap<P1 and D%8==3 and D%9==1
    assert ell%4==1 and 5<ell<=cap
    assert limit<ell*15 and cap>10**7 # ln(10^7)>15
    assert all(ell>6*a+1 for a in orders)
    if t is not None:
        assert cap>=10*ell+1
        assert all(p>=60*ell//gcd(5,6*a+1)+2 for p,a in zip((P1,P2),orders))
    if data==LEG41:assert pow(-7,(ell-1)//2,ell)==ell-1
    check_preimage(data)


if __name__=="__main__":
    for z in (LEG41,LEG31,GEN31,GEN41):
        initial(z)
        print(z[0],"input checks passed")
