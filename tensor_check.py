"""Finite tests for the unit-generated subspace and the splitting in TENSOR.md.
The verification computes ranks of multiplication maps, not tensor powers.
"""
from ramified_check import Algebra
from equivariance import colength,rank,exponent


class UnitAlgebra(Algebra):
    def generators(self):
        units=super().generators()
        assert next(units)==self.pi
        yield from units


def beta(p,d,e,s):
    n=s-1
    q=p**d
    for a in range(e+1):
        m=n-(a+1)*d
        if m<0: return a
        T=1+q*(q**a-1)//(q-1)
        if e*(p**(m+1)-1) <= T*(p-1)*p**m:return a
    raise AssertionError


def test(p,d,e,s,c0=1,c1=0):
    A=UnitAlgebra(p,d,e,s,1,c0,c1)
    N,basis=A.compute(return_basis=True)
    b=beta(p,d,e,s)
    r=exponent(p,d,e,s)
    assert b>=r and N==b+colength(p,d,e,s,e),(p,d,e,s,c0,c1,b,r,N)
    # Free columns start after the first row because C maps onto A/p.
    free=[i for i in range(A.size) if i not in basis]
    assert all(i>=d*e for i in free)
    def reduce(w):
        w=list(w)
        for j in range(A.size):
            if w[j] and j in basis:
                assert basis[j][j]==1
                w[j:]=[(x-w[j]*y)%p for x,y in zip(w[j:],basis[j][j:])]
        return [w[i] for i in free]
    act=[]
    for i,w in enumerate(A.matrix(A.pi)):
        if not i:delta=reduce(w)
        if i in free:act.append(reduce(w))
    def mat(v):return [sum(x*y for x,y in zip(v,c))%p for c in zip(*act)]
    X=[[int(i==j) for j in range(len(free))] for i in range(len(free))]
    for t in range(b+1):
        assert any(delta)==(t<b)
        assert len(free)-rank(X,p)==d*(min(b,t)+colength(p,d,e,s,t)),(p,d,e,s,c0,c1,t)
        delta=mat(delta)
        X=list(map(mat,X))
    return r,b,N


if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    n=0
    for p,d,end,cap in [(2,1,15,8),(2,2,11,8),(3,1,12,7),(3,2,8,7),
                        (5,1,7,6),(7,1,4,6), (2,3,5,8)]:
        for e in range(1,end+1):
            for s in range(1,cap+1):
                for c0,c1 in ([(1,0),(-1,1)] if e>1 else [(1,0)]):
                    test(p,d,e,s,c0,c1)
                    n+=1
        print('finished',p,d,n,flush=True)
    print('passed',n)
