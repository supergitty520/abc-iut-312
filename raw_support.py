"""Check primes 11 through 10*ell+1. Small primes by affine arithmetic,
larger primes by the C++ program wide_support, counted independently.
"""
from raw_data import *
from cert_support import count_primes
import subprocess,sys


def primes(limit):
    composite=bytearray(limit+1)
    for p in range(2,limit+1):
        if not composite[p]:
            yield p
            for j in range(p*p,limit+1,p):composite[j]=1


def small(name,stop=100000):
    initial()
    v,orders,limit=VALUES[name]

    def add(A,C,p):
        if A is None:return C
        if C is None:return A
        x,y=A
        u,w=C
        if x==u:
            if (y+w)%p==0:return None
            assert y==w
            h=3*x*x*pow(2*y,-1,p)%p
        else:
            h=(w-y)*pow(u-x,-1,p)%p
        z=(h*h-u-x)%p
        return z,(h*(x-z)-y)%p

    total=0
    for p in primes(stop):
        if p<11:continue
        assert B%p
        total+=1
        basis=[]
        for (x,y,z),a in zip(BASE,v):
            if z%p:
                basis.append((x*pow(z,-2,p)%p,(y if a>0 else -y)*pow(z,-3,p)%p))
            else:basis.append(None)
        t=None
        for i in reversed(range(max(abs(a).bit_length() for a in v))):
            t=add(t,t,p)
            for b,a in zip(basis,v):
                if (abs(a)>>i)&1:t=add(t,b,p)
        assert t is not None and t[0]%p!=0,(p,t)
        assert (t[1]**2-t[0]**3-B)%p==0
    assert total==count_primes(stop)-4
    print(name,"checked",total,"primes in [11,",stop,"]",flush=True)


def wide(name,start,stop):
    initial()
    text=wide_input(name,start,stop)
    process=subprocess.run([".work/wide_support"],input=text,text=True,
                           stdout=subprocess.PIPE)
    print(name,process.stdout.strip(),flush=True)
    process.check_returncode()
    status,lo,hi,count=process.stdout.split()
    assert status=="PASS" and int(lo)==start and int(hi)==stop
    assert int(count)==count_primes(stop)-count_primes(start-1)


if __name__=="__main__":
    for name in sys.argv[1:] or ["A","B"]:
        small(name)
        wide(name,100001,CAP)
