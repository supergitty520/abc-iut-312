"""Rational logarithm enclosures in RATIONAL.md, using no floating point."""
from fractions import Fraction as Q
from legendre_check import primes_through, log_interval, SCALE


def interval(terms):
    lo, hi = Q(0),Q(0)
    for n,c in terms:
        l,u = log_interval(n)
        lo += min(l*c,u*c)
        hi += max(l*c,u*c)
    return lo,hi


def weight(ell):
    alpha = 1 + Q(4,ell+1)
    beta = 1 - Q(8,ell*(ell+1))
    gamma = Q(4,42*(ell+1))
    g = 1 - Q(1 if ell<=11 else 2,ell-1)
    loss = 1+gamma-beta/6
    return interval([(3,Q(1,2)),(2,-Q(1,3)),(ell,alpha*g-loss-Q(1,32)),
                     (2,-loss),(3,-loss+alpha/2)])


def check_weights():
    low = [(weight(ell),ell) for ell in primes_through(255) if ell>=5]
    lo,hi = min(low)[0]
    print("small primes",len(low),"least at",min(low)[1],"times",SCALE,lo//1,hi//1+1)
    assert lo*100000 > SCALE*36 and min(low)[1]==13
    assert all(interval_l > hi for (interval_l,_),ell in low if ell!=13)
    loss = 1+Q(1,1000)-Q(99,600)
    lo,hi = interval([(3,Q(1,2)),(2,-Q(1,3)),(2,8*(1-loss-Q(1,32))),
                      (2,-loss),(3,-loss+Q(1,2))])
    print("large-prime lower bound times",SCALE,lo//1)
    assert lo>0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without Python -O")
    check_weights()


def split_small(n, k, cap):
    """Extract all valuation remainders modulo k. The leftover must be a k-th power."""
    from rational_cases import iroot
    result = {}
    for p in primes_through(cap):
        if n % p == 0:
            a = 0
            while n%p == 0:
                a += 1
                n //= p
            if a % k:
                result[p] = a%k
        if n==1:
            break
    assert iroot(n,k)**k == n
    return result


def unpack(r,s,t):
    from math import gcd
    from rational_cases import iroot
    assert r>0 and s>0 and t>0 and gcd(r,t)==1 and (s==r+t or s==abs(r-t))
    b = t
    while b%2 == 0:
        b //= 2
    n3=0
    while b%3 == 0:
        n3 += 1
        b //= 3
    w = {3:3 if n3 <=3 else 9-n3}
    den = {3:n3-3} if n3>3 else {}
    # t gives an unconditional upper bound for the support away from 2,3.
    for p in primes_through(iroot(t//135,6)):
        if p>=5 and b%p==0:
            n=0
            while b%p==0:
                n+=1
                b//=p
            den[p]=n
            w[p]=6-n
    assert b==1
    weight=prod_powers(w)
    assert 5*weight<=1
    a=split_small(r,3,max(3,iroot(1//(5*weight),4)))
    w.update({p:4 for p in a if p>=5})
    weight=prod_powers(w)
    assert 5*weight<=1
    b=split_small(s,2,max(3,iroot(1//(5*weight),3)))
    w.update({p:3 for p in b if p>=5})
    weight=prod_powers(w)
    assert 5*weight<=1
    return w,den,weight


def prod_powers(w):
    result=Q(1)
    for p,n in w.items():
        result*=Q(p)**n
    return result


def aux_needed(w,weight):
    from rational_cases import iroot
    for p,i in w.items():
        if p>=5 and weight*p**(6-i) <= 1:
            yield p
    for p in primes_through(iroot(1//weight,6)):
        if p>=5 and p not in w:
            yield p


def inspect_table(rows):
    seen=set()
    entries=[]
    for row in rows:
        r,s,t=map(int,row.split())
        assert (r,s,t) not in seen
        seen.add((r,s,t))
        w,den,v=unpack(r,s,t)
        for ell in aux_needed(w,v):
            entries.append((r,s,t,ell,w,den,v))
    print("rows",len(seen),"triples left",len({p[:3] for p in entries}),
          "pairs",len(entries))
    return entries


def sharpen(ell,w,den,cost=1):
    """Refine the necessary condition without choosing the actual bad places."""
    from math import gcd
    alpha=1+Q(4,ell+1)
    beta=1-Q(8,ell*(ell+1))
    beta1=1-Q(12,ell*(ell+1))
    gl=1-Q(1 if ell%12!=1 else 2,ell-1)
    terms=[(ell,alpha*gl)]
    for p,i in w.items():
        if p==ell:
            continue
        if p not in den:
            terms.append((p,alpha*i/6))
            continue
        n=den[p]
        if n%ell==0:
            # If 6 does not divide n, E has a factor 2 or 3.
            if p==3 or n%6!=0:
                terms.append((p,alpha/2))
            continue
        T=ell*(6//gcd(n,6) if p>=5 else 2)
        v,j,g=p,1,Q(0)
        while v<T:
            g=max(g,1+j-Q(cost*v,T))
            v*=p
            j+=1
        terms.append((p,max(1-beta*n/6,g-beta1*n/6)))
    return interval(terms)


def check(rows,num,cost=1):
    rows=list(rows)
    if len(rows)!=num:
        raise ValueError(f"expected {num} input triples")
    entries=inspect_table(rows)
    results=sorted((*sharpen(ell,w,den,cost),r,s,t,ell,w,den) for r,s,t,ell,w,den,v in entries)
    if results:
        print("largest ell",max(v[5] for v in results))
        lo,hi,*data=results[0]
        print("least on remaining candidates, r,s,t,ell,weights,poles",*data)
        print("bounds times",SCALE,lo//1,hi//1+1)
        for a,b,*d in results:
            if a<=0:
                print("unresolved",a//1,b//1+1,*d)
        assert lo>0
    return results


if __name__ == "__main__":
    import sys
    if len(sys.argv)==2:
        check(sys.stdin,int(sys.argv[1]))
