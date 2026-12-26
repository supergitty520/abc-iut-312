"""Large example, keep IV p.28's loose bound except on specified sets.
Multiplications and all log bounds use rational arithmetic.
"""
from fractions import Fraction as Q
from cert_margin import ln,fmt
from raw_data import initial,P,R,ELL,VALUES
L0={"A":4405000000,"B":10991000000}


def costs(name,ell,fast5=False):
    _,(a,b),_=VALUES[name]
    L=L0[name]
    X=Q(4,ell+1)
    W=1+X
    beta=1-Q(12,ell*(ell+1))
    T=1+2*X
    bad=(T-beta)*L + ln(P,T*(1-a)-beta/6)+ln(R,T*(1-b)-beta/6)
    fixed=bad+ln(355,W)+ln(113,-W)+ln(2,Q(1,2))+ln(7,W/2+X)
    def loose(p,d,e):
        return ln(p,W*d+X)+W*3+ln(e,W)
    def direct(p,c):
        return ln(p,W*c+X)
    C={2:loose(2,Q(5,3),12),3:loose(3,Q(5,4),12),
       5:loose(5,Q(3,4),4) if fast5 else loose(5,Q(5,4),24),
       ell:loose(ell,1+Q(1,ell-1),ell**2-1)}
    tight={2:direct(2,Q(5,3)+Q(13,12)+Q(8,3)),3:direct(3,Q(37,12)),
           5:direct(5,1 if fast5 else Q(5,4)+Q(1,2)+Q(23,24)),
           ell:direct(ell,2+Q(3,ell-2))}
    return fixed,C,tight


def run():
    initial()
    for name in ("A","B"):
        for fast in ([False,True] if name=="B" else [False]):
            ell=ELL
            x,C,D=costs(name,ell,fast)
            print(name,fast,'all loose',fmt(x+sum(C.values())))
            for subset in ((ell,),(2,3),(2,5),(3,5),(2,3,5),(2,3,5,ell)):
                y=x+sum(val for p,val in C.items() if p not in subset)
                z=y+sum(D[p] for p in subset)
                print(subset,'others',fmt(y),'all',fmt(z))
                if subset==(ell,):
                    assert z<-14
                    lo=Q(5,2)
                    assert y+ln(ell,lo)<0
                    print('2.5 threshold',fmt(y+ln(ell,lo)))
                if fast and subset==(3,5):assert z<-Q(8,100)
                tests={(ell,):1000000000,(2,3,5):95000000}
                if fast:
                    tests={(ell,):1200000000,(2,3,5):1300000000,(3,5):48000000}
                if name=="B" and subset in tests:
                    t=tests[subset]
                    v=z+sum(ln(p,Q(4*t,ell+1)) for p in subset)
                    print('  extra layers',t,fmt(v))
                    assert v<0
                if fast and subset==(3,5):
                    assert z+ln(3,Q(8*34000000,ell+1))+ln(5,Q(4*34000000,ell+1))<0
    for p,e in [(2,12),(3,12),(5,4)]:
        print(p,e,min(Q(p**h,e)-h for h in range(10)))


def uniform():
    from family import image_test,ELL,count_primes,count_sieve
    lo=3000000000
    hi=ELL
    assert lo>2794176000 and 60000000011 >= 10*hi+1
    x=Q(4,lo+1)
    W=1+x
    beta=1-Q(12,lo*(lo+1))
    g=ln(355,W)+ln(113,-W)+ln(2,Q(1,2))+ln(7,W/2+x)
    for p,d,e in ((2,Q(5,3),12),(3,Q(5,4),12),(5,Q(5,4),24)):
        g+=ln(p,W*d+x)+3*W+ln(e,W)
    g+=ln(hi,W*(2+Q(3,lo-2))+5*x)
    assert ln(60000000011,-Q(1))<-24
    for name in ('A','B'):
        image_test(name)
        _,(a,b),H=VALUES[name]
        assert min(a,b)>=1 and H<lo*24
        t=(1+2*x-beta)*H+ln(P,1-a-beta/6)+ln(R,1-b-beta/6)
        print('all 3-6 billion',name,fmt(t),fmt(g),fmt(t+g))
        assert t+g < -Q(33,100)
    total=count_primes(hi)-count_primes(lo-1)
    print('count',total)
    if '--sieve' in __import__('sys').argv:
        assert total==count_sieve(lo,hi)
        print('sieve matches',total)


def determinant_test():
    for name in ('A','B'):
        ell=ELL
        X=Q(4,ell+1)
        W=1+X
        for fast in (False,True) if name=='B' else (False,):
            x,C,_=costs(name,ell,fast)
            o=x+sum(v for p,v in C.items() if p!=ell)
            for t in (0,400000000 if fast else 250000000):
                ans=o+ln(ell,2*W+(1+Q(1,ell-1))/2+X*(7+t))
                print('determinant',name,fast,t,fmt(o),fmt(ans))
                assert ans < 0


if __name__=='__main__':
    if not __debug__:raise SystemExit("enable assertions")
    run()
    determinant_test()
    uniform()
