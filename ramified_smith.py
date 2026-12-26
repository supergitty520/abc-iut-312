"""Compare the formula in RAMIFIED.md with direct ramified Witt arithmetic."""
from ramified_check import lengths
from math import ceil


def smith(p,d,e,s):
    n=s-1
    R=(n+d-1)//d
    assert 2<=e<=p-2 and d>=1 and n>=1
    assert R<=p-2 and p*p>=e*(2*R+1)+R
    out=[]
    for i in range(1,e+1):
        def gamma(t):
            return (t+e-1-i)//e

        def C(t):
            return max(0,t-1+gamma(t)-gamma(p)) if t else 0

        last=-1
        for j in range(1,n+1):
            t=(j-1)//d+1
            v=(t-1)*j-d*t*(t-1)//2+gamma(t)
            if (j-1)%d==0:
                v-=C(t)-C(t-1)
            if i==e:assert last<=v
            last=v
            assert v>=0
            if v and (i!=e or j!=n):out.append(v)
    assert len(out)==max(e*(n-d)-1,0)
    return sorted(out)


def check():
    total=0
    for p in (5,7,11,13,17,19):
        for d in (1,2,3):
            for e in sorted(set([2,3,(p-1)//2,p-2])):
                if e*d>24:continue
                for n in (d+1,2*d+1,3*d+1,4*d+1):
                    R=(n+d-1)//d
                    if R>p-2 or p*p<e*(2*R+1)+R:continue
                    if n*e*d>100:continue
                    vals=smith(p,d,e,n+1)
                    target=[sum(x>=t for x in vals) for t in range(1,max(vals)+2)]
                    for c0,c1 in ((1,0),(-1,1)):
                        ranks=lengths(p,d,e,n+1,len(target),c0,c1)
                        assert ranks==target,(p,d,e,n,c0,c1,ranks,target)
                        total+=1
        print(p,"cumulative",total,flush=True)
    print("passed",total)


if __name__=="__main__":
    check()
