"""Independent small-prime arithmetic and tests designed to trigger each sieve.

Uses ordinary projective coordinates in the form of affine field elements
plus the neutral element. Scalar multiplications are performed separately.
The reference implementation uses trial division to certify each prime.
"""
import subprocess
from raw_data import *
from independent_support import data


def prime_trial(n):
    if n<2:return False
    if n%2==0:return n==2
    return all(n%j for j in range(3,isqrt(n)+1,2))


def point(v,p):
    # Computing with the homogeneous plane addition law via a secant.
    def chord(a,b):
        if a is None:return b
        if b is None:return a
        x,y=a
        s,t=b
        if x==s:
            if y!=t or y==0:return None
            w,k=3*x*x,2*y
        else:
            w,k=t-y,s-x
        m=w*pow(k,-1,p)%p
        x3=(m*m-x-s)%p
        return x3,(m*(s-x3)-t)%p

    def mult(P,m):
        if m==0:return None
        if m<0:return mult((P[0],-P[1]%p),-m)
        if m==1:return P
        a=mult(P,m//2)
        c=chord(a,a)
        return chord(c,P) if m%2 else c

    result=None
    for (x,y,z),a in reversed(tuple(zip(BASE,v))):
        if z%p==0:
            assert x%p and y%p
            continue
        r=pow(z,-1,p)
        s=x*r*r%p,y*r*r*r%p
        assert (s[1]**2-s[0]**3-B)%p==0
        result=chord(result,mult(s,a))
    if result is not None:
        assert (result[1]**2-result[0]**3-B)%p==0
    return result


def negative(v,p,kind):
    assert prime_trial(p) and B%p
    P0=point(v,p)
    if kind=="pole":assert P0 is None
    else:assert kind=="zero" and P0 is not None and P0[0]==0
    VALUES["_control"]=(v,(),0)
    wide=wide_input("_control",p-1,p)
    del VALUES["_control"]
    second=data(v,p-1,p)
    for binary,inp,status,output in (
        ("wide_support",wide,1,["HIT",str(p),"1",("z" if kind=="pole" else "x")]),
        ("independent_support",second,10,["FOUND",str(p),kind,"1"])):
        proc=subprocess.run([".work/"+binary],input=inp,text=True,capture_output=True)
        assert proc.returncode==status and proc.stdout.split()==output,(binary,proc)
    print("both detectors found",p,kind,flush=True)


def checks():
    initial()
    # Known rejected full vector from the preliminary search.
    v=(-1436,-6041,-3034,7793,14772,-3854,2132,-5398,-4317,-4564,
       -8446,6298,-4955,3224,-1408,-5447,-1817)
    negative(v,11162713,"pole")
    # A single base point, then two doublings with primes above 2^32.
    for i,k,p,kind in ((0,1,63774167,"zero"),(11,2,33498635089,"pole"),
                       (16,2,40775658349,"zero")):
        v=tuple(k if j==i else 0 for j in range(len(BASE)))
        negative(v,p,kind)
    primes=[i for i in range(11,100001,2) if prime_trial(i)]
    assert len(primes)==9588
    for name in ("A","B"):
        v=VALUES[name][0]
        for p in primes:
            assert B%p
            P0=point(v,p)
            assert P0 is not None and P0[0],(name,p)
        print(name,"checked",len(primes),"small primes independently",flush=True)


if __name__=="__main__":
    checks()
