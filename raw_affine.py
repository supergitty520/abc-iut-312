"""A second local certificate using affine balls with absolute p-adic errors.

No Jacobian coordinates. Each ball stores c*p^a + O(p^N), with c either
a p-adic unit or zero (then a=N). Each inversion must have proved nonzero
denominator. Only the raw point coordinates and constants are imported.
"""
from raw_data import AFFINE, B, ELL, P, R, VALUES, initial
from fractions import Fraction


def audit(name,p):
    depth=900 if p<=7 else 70

    class Ball:
        __slots__=("c","a","N")

        def __init__(self,c,a,N):
            self.N=N
            if a>=N or c==0:
                self.c=0
                self.a=N
                return
            c%=p**(N-a)
            if c==0:
                self.c=0
                self.a=N
                return
            while c%p==0:
                c//=p
                a+=1
            self.c=c
            self.a=a

        def order(self):
            assert self.c,(name,p,"inadequate precision",self.N)
            return self.a

        def __neg__(self):
            return Ball(-self.c,self.a,self.N)

        def __sub__(self,y):
            return self+(-y)

        def __add__(self,y):
            h=min(self.a,y.a)
            return Ball(self.c*p**(self.a-h)+y.c*p**(y.a-h),h,min(self.N,y.N))

        def __mul__(self,y):
            return Ball(self.c*y.c,self.a+y.a,min(self.N+y.a,y.N+self.a))

        def __truediv__(self,y):
            a=y.order()
            return self*Ball(pow(y.c,-1,p**(y.N-a)),-a,y.N-2*a)

        def power(self,n):
            ans=self
            for _ in range(n-1):ans=ans*self
            return ans

        def residue(self,k):
            assert self.a>=0 and self.N>=k
            return self.c*p**self.a%p**k

    def lift(x):
        f=Fraction(x)
        return Ball(f.numerator,0,depth)/Ball(f.denominator,0,depth)

    def add(S,T,twice=False):
        if S is None:return T
        if T is None:return S
        x,y=S
        u,v=T
        m=(lift(3)*x*x/(lift(2)*y) if twice else (v-y)/(u-x))
        a=m*m-x-u
        b=m*(u-a)-v
        return a,b

    coeff=VALUES[name][0]
    pts=[(lift(x),lift(y if n>0 else -y)) for (x,y),n in zip(AFFINE,coeff)]
    # Add all terms of a digit in the opposite order to raw_local.py.
    S=None
    for i in range(max(abs(n).bit_length() for n in coeff)-1,-1,-1):
        S=add(S,S,True)
        for n,T in reversed(tuple(zip(coeff,pts))):
            if abs(n)&(1<<i):
                S=add(S,T)
    t,w=S
    assert t.N>=8 and w.N>=8,(name,p,t.N,w.N)
    error=w*w-t.power(3)-lift(B)
    assert not error.c and error.N>=5
    s=t.power(3)/lift(4*B)
    J=lift(256)*(lift(1)+s).power(3)/s.power(2)
    assert J.N>=5
    row=(t.order(),w.order(),J.order())
    print(name,p,row,"precision",min(t.N,w.N,J.N),flush=True)
    expect={
        "A":{2:(2,2,17),3:(1,2,6),5:(0,1,0),7:(1,2,0),P:(-4,-6,-13),R:(-4,-6,-13)},
        "B":{2:(2,2,23),3:(1,2,6),5:(0,0,0),7:(1,2,0),P:(-8,-12,-25),R:(-2,-3,-7)}
    }
    if p in expect[name]:
        assert row==expect[name][p]
    if p==5:
        ratios=[(2*lam-1)**2 for lam in range(25)]
        vals=[lam for lam,r in enumerate(ratios) if (B*r-w.residue(2)**2)%25==0]
        if name=="B":assert vals==[2,24]
    if p==ELL:
        assert t.a==0 and J.a>=0
    witness=19 if name=="A" else 23
    if p==witness:
        x,y=t.residue(1),w.residue(1)
        assert (x,y)==((11,0) if name=="A" else (17,8))
        def chi(a):
            u=pow(a,(p-1)//2,p)
            return -1 if u==p-1 else u
        trace=-sum(chi((B*x*x-1)*(B*x-y)) for x in range(p))
        assert trace*trace-4*p==-76
        assert pow(-76,(ELL-1)//2,ELL)==ELL-1


if __name__=="__main__":
    initial()
    for name in ("A","B"):
        for p in (2,3,5,7,P,R,ELL,(19 if name=="A" else 23)):
            audit(name,p)
