"""Search rational points on Mordell curves with two prescribed denominator orders.

Only for the numerical part of the IUT bound tests. Trial height values guide
the search. No conclusion relies on their floating point precision.
Elkies, ANTS XVI (2024), sections 1 and 4.2.
"""
import math
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from flint import fmpz_mat
import gmpy2 as g
import numpy as np

X17=[-110315760690,-218829008658,194693247690,-12083686365,179588218407,
   660796972800,481938369495,532637728899,891937317975,1556910033324,
   1369152212199,-249954149276,527526224524,2095375244992,3020920353232,
   45908680009155,209109621212430]
X16=[4247328612,-8278327284,9292339236,9750905532,12388901676,30479832756,
 53975762532,60980382276,6376192377,71379296676,Q(23793378964,9),
 Q(29087277244,9),Q(-44945437196,9),Q(124561098268,9),Q(-26120241831,4),
 Q(-4743570924,25)]
# Eq (9) x-coordinates in the minimal model (8), scaled to the short model.
X16b=[4*v for v in [7902580710,9243066342,9384872862,10588813590,11276039694,
    14415958344,14600918460,38242987644,Q(31840756833,4),Q(32498192145,4),
    7916896660,8045520694,8702884360,12861701800,22606480144,Q(202406423745,4)]]

D16=(41,1768630113508483622913422573)
D17=(2195745961,413891567044514092637683)
DATA={"17": (D17,27,X17), "16":(D16,16,X16), "16b":(D16,-432,X16b)}


def makepoint(x,B):
    x=Q(x)
    q=x**3+B
    y=Q(math.isqrt(q.numerator),math.isqrt(q.denominator))
    assert y*y==q and y>0, (x,B)
    return x,y


def height(x,B,steps):
    a,b=g.mpz(x.numerator),g.mpz(x.denominator)
    for i in range(steps):
        a,b=a*(a**3-8*B*b**3),4*b*(a**3+B*b**3)
        t=g.gcd(a,b)
        a//=t
        b//=t
    return float(g.log(max(abs(a),abs(b))))/(2*4**steps)


def gram(P,B,steps=4):
    L=len(P)
    out=np.diag([height(pt[0],B,steps) for pt in P])
    for i,j in combinations(range(L),2):
        a,b=P[i]
        x,y=P[j]
        s=((y-b)/(x-a))**2-x-a
        out[i,j]=out[j,i]=(height(s,B,steps)-out[i,i]-out[j,j])/2
    return out


def formal(pt,B,p,a):
    # Integral of the invariant differential with t = -x/y.
    # All requested p are > 6*a+1, v_p(B)=1.
    x,y=pt
    assert B%p==0 and B%(p*p)!=0 and p>6*a+1
    z=-x/y
    u=p**a
    t=z.numerator*pow(z.denominator,-1,u)%u
    return sum(math.comb(3*j,j)*pow(B,j,u)*pow(t,6*j+1,u)*pow(6*j+1,-1,u)
               for j in range(a))%u


class Source:
    def __init__(self,key,steps=4):
        self.key=key
        self.ps,f,X=DATA[key]
        self.B=B=f*math.prod(self.ps)
        self.P=[makepoint(x,B) for x in X]
        self.n=n=len(X)
        self.G=gram(self.P,B,steps)
        self.F=np.linalg.cholesky(self.G)
        scale=10**7
        self.I=np.rint(self.F*scale).astype('int64').astype(object)
        self.det=np.linalg.det(self.F)
        self.logconst=n/2*math.log(math.pi)-math.lgamma(1+n/2)-math.log(self.det)

    def basis(self,orders):
        # Apply standard integer row reduction to enumerate the prescribed coset.
        n=self.n
        out=getattr(self,'premat',np.eye(n,dtype='int64')).astype(object)
        mult=abs(fmpz_mat(out.tolist()).det())
        for p,a in zip(self.ps,orders):
            if a==0: continue
            vals=np.array([formal(z,self.B,p,a) for z in self.P],dtype=object)
            m=p**a
            W=(out@vals)%m
            j=next(i for i,t in enumerate(W) if t%p)
            inv=pow(W[j],-1,m)
            for i in range(n):
                if i!=j:
                    out[i]-=((W[i]*inv)%m)*out[j]
            out[j]*=m
            Z=fmpz_mat((out@self.I).tolist())
            _,T=Z.lll(transform=True)
            out=np.array(T.tolist(),dtype=object)@out
            out=np.array([[int(v) for v in row] for row in out],dtype=object)
            assert all((out@vals)%m==0)
        assert abs(fmpz_mat(out.tolist()).det())==mult*math.prod(p**a for p,a in zip(self.ps,orders))
        return np.array(out,dtype='int64')

    def test(self,orders):
        U=self.basis(orders)
        v=sum(a*math.log(p) for a,p in zip(orders,self.ps))
        h=min(np.diag(U@self.G@U.T))
        expected=math.exp((v-self.logconst)*2/self.n)
        print(self.key,orders,"weight",round(v,2),"L",round(h),
              "expected",round(expected),"log L",round(math.log(h),3),flush=True)

if __name__=='__main__':
    for key in DATA:
        S=Source(key)
        print("source",key,"n",S.n,"volume constant",S.logconst,flush=True)
        for orders in ([(5,0),(0,2),(3,1),(6,0),(1,2),(4,1),(7,0)] if S.n==17 else [(0,2),(2,2)]):
            S.test(orders)



def choices(S,orders,limit):
    U=S.basis(orders)
    gram_new=U@S.G@U.T
    R=np.linalg.cholesky(gram_new).T
    n=S.n
    v=np.zeros(n,dtype='int64')
    points=[]
    def visit(i,r,initial):
        if i<0:
            if not initial:
                row=v@U
                points.append((int(np.rint(row@S.G@row)),tuple(map(int,row))))
            return
        x=R[i,i+1:]@v[i+1:]
        y=R[i,i]
        lo=math.ceil((-math.sqrt(r)-x)/y)
        hi=math.floor((math.sqrt(r)-x)/y)
        if initial: lo=max(lo,0)
        for s in range(lo,hi+1):
            v[i]=s
            rr=r-(x+y*s)**2
            if rr>=0:visit(i-1,rr,initial and s==0)
    visit(n-1,limit,True)
    points.sort()
    return points


def sieve(S,points,lo,hi,cap=1):
    import subprocess
    if not points:return []
    assert S.key=="17"
    data=[f"{len(points)} {lo} {hi} {cap}"]
    for x,y in S.P:
        assert x.denominator==y.denominator==1
        data.append(f"{x} {y}")
    for _,v in points:
        data.append(" ".join(map(str,v)))
    z=subprocess.run([".work/point_sieve"],input="\n".join(data)+"\n",
                     stdout=subprocess.PIPE,check=True,text=True)
    ret=[]
    for i,row in enumerate(z.stdout.splitlines()):
        idx,*a=map(int,row.split())
        assert idx==i
        ret.append(a)
    assert len(ret)==len(points)
    return ret



def local_sum(pts,nums,p,prec=150):
    """Jacobian addition modulo p^prec with certified losses of precision."""
    def val(n):
        if n==0:return prec
        r=0
        while n%p==0:
            r+=1
            n//=p
        return r

    def reduce(X,Y,Z,k):
        m=p**k
        X%=m
        Y%=m
        Z%=m
        j=min(val(X)//2,val(Y)//3,val(Z))
        k-=3*j
        assert k>=6
        return X//p**(2*j),Y//p**(3*j),Z//p**j,k

    def dbl(t):
        X,Y,Z,k=t
        m=p**k
        a=3*X**2%m
        b=4*X*Y**2%m
        x=(a*a-2*b)%m
        return reduce(x,a*(b-x)-8*Y**4,2*Y*Z,k)

    def add(t,z):
        if t is None:return z
        if z is None:return t
        A,B,C,k=t
        D,E,F,l=z
        k=min(k,l)
        m=p**k
        a=A*F**2%m
        b=B*F**3%m
        h=(D*C**2-a)%m
        r=(E*C**3-b)%m
        x=(r*r-h**3-2*a*h*h)%m
        return reduce(x,r*(a*h*h-x)-b*h**3,h*C*F,k)

    def mul(t,n):
        if not n:return None
        if n==1:return t
        d=dbl(mul(t,n//2))
        return add(d,t) if n%2 else d

    t=None
    for (x,y),n in zip(pts,nums):
        if n:
            assert x.denominator==y.denominator==1
            t=add(t,mul((int(x),int(y)*(1 if n>0 else -1),1,prec),abs(int(n))))
    a,b,c,k=t
    assert val(c)<k and min(val(a)//2,val(b)//3,val(c))==0
    return val(c),min(val(a),k),min(val(b),k),k


def read_rows(path):
    rows=[]
    for line in Path(path).read_text().splitlines():
        h,*v=map(int,line.split())
        assert len(v)==17
        rows.append((h,tuple(v)))
    return rows
