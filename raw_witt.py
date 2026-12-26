"""Exact residue degrees and summary of RAMIFIED.md for RAW's P and R."""
from raw_data import P, R, ELL, VALUES, initial
from math import gcd


def check():
    initial()
    m=(ELL-1)//2
    for p,d,prime_set in [(P,2000000000,(2,5)),(R,6000000000,(2,3,5))]:
        k=d
        assert pow(p,d,(p-1)*60*ELL)==1
        for a in prime_set:
            assert d%a==0 and pow(p,d//a,ELL)!=1
            while k%a==0:k//=a
        assert k==1
        for name in ("A","B"):
            v,orders,L=VALUES[name]
            q=6*orders[int(p==R)]+1
            e=4*ELL*(15//gcd(15,q))
            assert p>e+2 and p>10*ELL
            assert (m+d-1)//d<=2
            t=max(0,m-d)
            assert t in (0,10**9)
            print(name,p,"d",d,"e",e,"O-length",e*t*(t+1)//2,
                  "max exponent",t+1 if t else 0)


if __name__=="__main__":check()
