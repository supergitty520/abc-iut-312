"""Certify denominator valuations at the two prescribed primes and at 2 and 3.

Only integer arithmetic. The addition laws use Jacobian coordinates.
Each result retains a certified *lower* bound on its remaining precision.
No search code or external packages are used.
"""
from cert_data import *


def jacobian(v,p,basis=BASIS,curve_constant=B,return_xyz=False):
    prec={2:900,3:1300}.get(p,40 if p>100 else 320)
    if return_xyz:
        prec={2:1100,3:650,7:750}.get(p,450 if p<100 else 45)
        try:
            import gmpy2
            p=gmpy2.mpz(p)
        except ImportError:
            pass
    powers=[p**k for k in range(prec+1)]

    def order(x,k):
        if x==0:return k
        j=0
        while j<k and x%p==0:
            x//=p
            j+=1
        return j

    def primitive(x,y,z,k):
        m=powers[k]
        x,y,z=x%m,y%m,z%m
        d=min(order(x,k)//2,order(y,k)//3,order(z,k))
        k-=3*d
        assert k>=8
        x,y,z=x//powers[2*d],y//powers[3*d],z//powers[d]
        assert (y*y-x**3-curve_constant*z**6)%powers[k]==0
        assert min(order(x,k)//2,order(y,k)//3,order(z,k))==0
        return x,y,z,k

    def double(P):
        x,y,z,k=P
        s=3*x*x
        t=4*x*y*y
        a=s*s-2*t
        return primitive(a,s*(t-a)-8*y**4,2*y*z,k)

    def add(P,R):
        if P is None:return R
        if R is None:return P
        x,y,z,k=P
        a,b,c,l=R
        u=x*c*c
        w=y*c**3
        h=a*z*z-u
        t=b*z**3-w
        f=t*t-h*h*(2*u+h)
        return primitive(f,t*(u*h*h-f)-w*h**3,h*z*c,min(k,l))

    P=None
    if return_xyz:
        for (x,y,z),n in zip(basis,v):
            if not n:continue
            q=(x,y if n>0 else -y,z,prec)
            m=abs(n)
            A=None
            while m:
                if m%2:A=add(A,q)
                m//=2
                if m:q=double(q)
            P=add(P,A)
        return P
    for bit in reversed(range(max(abs(n).bit_length() for n in v))):
        if P is not None:P=double(P)
        for pt,n in zip(basis,v):
            x,y=pt[:2]
            z=pt[2] if len(pt)>2 else 1
            if (abs(n)>>bit)&1:
                P=add(P,(x,y if n>0 else -y,z,prec))
    a,b,c,k=P
    e=order(c,k)
    assert e<k
    if e:
        assert (a*b)%p
        return e,None,None,k
    return e,a*pow(c,-2,p)%p,b*pow(c,-3,p)%p,k


def trace(x,y,p):
    assert 4*(-3*x)**3+27*(-2*y)**2!=0
    assert (4*(-3*x)**3+27*(-2*y)**2)%p
    n=1+sum(int((z*z-t**3+3*x*t+2*y)%p==0)
            for z in range(p) for t in range(p))
    return 1+p-n


def check(data):
    initial(data)
    ell,v,t,orders,limit,cap=data
    print("ell",ell)
    for p,r in zip((2,3,P1,P2),(1,0,*orders)):
        w,x,y,k=jacobian(v,p)
        assert w==r
        if p==3:assert x==1 and y
        print(p,"denominator order",w,"precision",k)
    if pow(-7,(ell-1)//2,ell)==ell-1:
        print("trace squared at 2 is 1, discriminant -7 nonsquare")
        return
    for p in (29,5,7,11,13,17,19,23,31,37,41,43,47,53):
        e,x,y,k=jacobian(v,p)
        assert not e
        a=trace(x,y,p)
        if pow(a*a-4*p,(ell-1)//2,ell)==ell-1:
            print("irreducible at",p,"point",x,y,"trace",a,"up to sign")
            return
    raise ValueError("no witness")


if __name__=="__main__":
    for z in (LEG41,LEG31,GEN31,GEN41):check(z)
