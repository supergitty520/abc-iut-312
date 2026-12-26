"""Check pi nilpotency via Witt multiplication. Python 3.10+, stdlib."""
from ramified_check import Algebra
from sys import argv


def nonzero(p,d,e,s,a):
    # Test (1) in EQUIVARIANCE.md with integers only.
    q=p**d
    m=s-(a+1)*d-2
    if m<0: return False
    T=1+p*q*(q**a-1)//(q-1)
    return e*(p**(m+1)-1) > T*(p-1)*p**m


def exponent(p,d,e,s):
    a=0
    while nonzero(p,d,e,s,a):
        a+=1
    assert a<=e
    return a


def colength(p,d,e,s,a):
    n=s-1
    length=0
    for i in range(1,n+1):
        den=p**(n-i)
        num=e*(den*p-1)//(p-1)
        delta=sum(p**(i-1-d*h) for h in range(1,min(a,(i-1)//d)+1))
        for alpha in range(1,p):
            H=(num-alpha*den+den*p-1)//(den*p)
            length+=min(max(0,H),delta)
    return length


def rank(V,p):
    basis={}
    for v in V:
        v=v.copy()
        for i,x in enumerate(v):
            if x:
                if i not in basis:
                    basis[i]=[x*pow(v[i],-1,p)%p for x in v]
                    break
                v[:]=[(c-x*b)%p for c,b in zip(v,basis[i])]
    return len(basis)


def check(p,d,e,s,c0=1,c1=0):
    A=Algebra(p,d,e,s,1,c0,c1)
    size,basis=A.compute(return_basis=True)
    def reduce(w):
        w=list(w)
        for j in range(A.size):
            if w[j] and j in basis:
                assert basis[j][j]==1
                w[j:]=[(x-w[j]*y)%p for x,y in zip(w[j:],basis[j][j:])]
        return w
    free=[i for i in range(A.size) if i not in basis]
    assert len(free)==d*size
    def linear(w):
        u=reduce(w)
        return [u[i] for i in free]
    M=[linear(w) for i,w in enumerate(A.matrix(A.pi)) if i in free]
    r=0
    V=[[int(i==j) for j in range(len(M))] for i in range(len(M))]
    while any(any(v) for v in V):
        assert len(free)-rank(V,p)==d*colength(p,d,e,s,r),(p,d,e,s,r)
        r+=1
        assert r<=e
        V=[[sum(x*y for x,y in zip(v,row))%p for row in zip(*M)] for v in V]
    assert r==exponent(p,d,e,s),(p,d,e,s,c0,c1,r)
    assert size==colength(p,d,e,s,r),(p,d,e,s,size,r)
    return size,r


def batch():
    n=0
    for p,d,end,cap in [(2,1,15,8),(2,2,11,8),(3,1,12,7),(3,2,8,7),
                        (5,1,7,6),(7,1,4,6)]:
        for e in range(1,end+1):
            for s in range(d+1,cap+1):
                for c0,c1 in ([(1,0),(-1,1)] if e>1 else [(1,0)]):
                    check(p,d,e,s,c0,c1)
                    n+=1
        print('finished',p,d,n,flush=True)
    for e in (21,22,26,27):
        for s in (4,5):
            check(5,1,e,s)
            n+=1
        print('finished e',e,n,flush=True)
    print('passed',n)


if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    if len(argv)>1:
        print(check(*map(int,argv[1:])))
    else:batch()
