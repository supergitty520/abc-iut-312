"""Use rational 3-isogeny preimages to require a rational 2-division root
on the target j curve. The search only selects candidates. Verify each
proposed preimage by substitution, without any rank or sieve hypothesis.
"""
from mordell import *
from flint import fmpz_poly


def split_constraints(S):
    B=S.B
    rows=[]
    for p in range(7,500):
        if p%3!=1 or not g.is_prime(p):continue
        z=next((i for i in range(1,p) if (i*i-B)%p==0),None)
        if not z:continue
        w=next(i for i in range(2,p) if (i*i+i+1)%p==0)
        if any(x%p==0 for x,y in S.P):continue
        classes=[1,w,w*w%p]
        row=[classes.index(pow((int(y)-z)%p,(p-1)//3,p)) for x,y in S.P]
        rows.append(row)
    return rows


def prebasis(S):
    n=S.n
    U=np.eye(n,dtype='int64')
    for row in split_constraints(S):
        vals=(U@np.array(row,dtype='int64'))%3
        if not np.any(vals):continue
        pivot=int(np.argmax(vals))
        for j in range(n):
            if j!=pivot and vals[j]:
                U[j]+=U[pivot]*(1 if vals[j]!=vals[pivot] else -1)
        U[pivot]*=3
        Z=fmpz_mat((U.astype(object)@S.I).tolist())
        _,T=Z.lll(transform=True)
        U=np.array(T.tolist(),dtype='int64')@U
    return U


def affine(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P
    u,v=Q
    if u==x and y+v==0:return None
    s=3*x*x/(2*y) if x==u else (y-v)/(x-u)
    r=s*s-x-u
    return r,s*(x-r)-y


def sum_affine(P,v):
    t=None
    for (x,y),a in zip(P,v):
        for _ in range(abs(a)):
            t=affine(t,(x,y if a>0 else -y))
    return t


def isog_preimage(P,B):
    x,y=P
    d=B//27
    # X^3 - x X^2 - 4d = 0 for E_{-d} -> E_{27d}
    f=fmpz_poly([-4*d*x.denominator,0,-x.numerator,x.denominator])
    for h,e in f.factor()[1]:
        if h.degree()!=1:continue
        t=Q(-int(h[0]),int(h[1]))
        w=y*t**3/(t**3+8*d)
        assert t**3-d==w*w
        assert (t**3-4*d)/t**2==x
        r=2*w/t
        assert r**3-3*x*r-2*y==0
        return t,w
    raise ValueError("no isogeny preimage")


if __name__=='__main__':
    S=Source("17")
    U=prebasis(S)
    print(fmpz_mat(U.tolist()).det(),U)
    for row in U:
        x,y=isog_preimage(sum_affine(S.P,row),S.B)
        print(x,y)
