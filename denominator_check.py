"""Integer/rational verification of the denominator-only argument (DENOMINATOR.md)."""
from math import gcd
from fractions import Fraction as Q
from rational_check import interval,primes_through,SCALE


def local(p,T):
    if p>=T:
        return Q(0)
    k,v,g=1,p,Q(0)
    while True:
        g=max(g,1+k-Q(v,T))
        if v>=T:
            return g
        k+=1
        v*=p


def parameters(ell):
    alpha=1+Q(4,ell+1)
    beta=1-Q(8,ell*(ell+1))
    beta1=1-Q(12,ell*(ell+1))
    gl=1-Q(1 if ell%12!=1 else 2,ell-1)
    return alpha,beta,beta1,gl


def table(N,upper_l,upper_p,dyadic=False):
    for ell in primes_through(upper_l-1):
        if ell<5:
            continue
        alpha,beta,beta1,gl=parameters(ell)
        base=[(ell,alpha*gl),(2,alpha if dyadic else 0)]
        common=base+[(N,-beta/6)]
        yield ("large p",*interval(common+[(upper_p,1)]),ell,upper_p)
        vs=[]
        for p in primes_through(upper_p-1):
            if p==2 or p==ell:
                continue
            val=max(1,local(p,ell*(2 if p==3 else 1)))
            vs.append((p,val))
            power=p**(4 if p==3 else 1)
            n=1
            while power<=N:
                if n%ell:
                    T=ell*(6//gcd(n,6) if p>=5 else 2)
                    coeff=max(1-beta*n/6,local(p,T)-beta1*n/6)
                    extra=[] if p==3 else [(3,alpha/2)]
                    lo,hi=interval(base+[(p,coeff)]+extra)
                    yield ("single",lo,hi,ell,p,n,power)
                power*=p
                n+=1
        for i,x in enumerate(vs):
            for y in vs[:i]:
                yield ("two",*interval(common+[x,y]),ell,x[0],y[0])


def verify(N=10**18,upper_l=29,upper_p=101,dyadic=False):
    print(f"bound {N} large ell {upper_l} large p {upper_p} dyadic {dyadic}")
    lo,hi=interval([(upper_l,2),(3,Q(1,2)),(N,-Q(1,6)),(2,int(dyadic))])
    print("large ell",lo//1-18*SCALE//100)
    assert lo>Q(18,100)*SCALE
    rows=list(table(N,upper_l,upper_p,dyadic))
    for kind in ("large p","single","two"):
        rr=sorted(r[1:] for r in rows if r[0]==kind)
        lo,hi,*x=rr[0]
        print(kind,len(rr),x,lo//1,hi//1+1)
        assert lo>0
    return rows

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("run with Python assertions enabled")
    verify()
    verify(3**39-1,31,101)
    verify(13**18-1,41,101,True)
