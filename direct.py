"""Direct III test for the explicitly delimited set in DIRECT.md.
No IUT IV volume bound used. Python standard library + project inputs.
"""
from fractions import Fraction as Q
from raw_data import ELL, P, R, initial, VALUES
from cert_margin import ln,fmt


def small():
    for p,es,target,count in (
            (2,(1,2,3,4,6,12),Q(27,4),11),
            (3,(12,),Q(23,6),7),
            (5,(4,8,12,16,20,24),Q(13,4),5)):
        h=1+(p==2)
        for e in es:
            a=Q(e//(p-1)+1,e)
            b=max(i-Q(p**i,e) for i in range(10))
            assert (p-1)*p**9>e
            m=e
            v=0
            while m%p==0:
                v+=1
                m//=p
            assert 1+v+a+b<=target
            assert (-(-(2*(b+h))//1))+1<=count
            print(p,e,'alpha,b,d_bound,degree,cost',a,b,1+v,1+v+a+b,
                  (-(-(2*(b+h))//1))+1)


def test(low,high,sharp=False):
    assert 2794176000 < low <= high <= ELL
    x=Q(4,low+1)
    W=1+x
    beta=1-Q(12,low*(low+1))
    T=1+2*x
    good=ln(355,W)+ln(113,-W)+ln(2,Q(1,2))
    for p,c,extra in [(2,Q(27,4),11),(3,Q(23,6),7),(5,Q(13,4),5),
                      (7,Q(1,2),1),(high,2 if sharp else 3,7)]:
        good+=ln(p,W*c+x*extra)
    print('range',low,high,'elementary torsion bound',sharp,'good',fmt(good))
    for name,(_,(a,b),L) in VALUES.items():
        assert L<24*low and T>beta
        V=T if low==high else 1
        bad=(T-beta)*L+ln(P,V*(1-a)-beta/6)+ln(R,V*(1-b)-beta/6)
        print(' ',name,'bad and total',fmt(bad),fmt(bad+good))
        assert bad+good<0


if __name__=='__main__':
    if not __debug__:raise SystemExit("enable assertions")
    initial()
    small()
    test(ELL,ELL)
    test(ELL,ELL,True)
    test(2800000000,ELL,True)
    for name,(_,_,L) in VALUES.items():
        loss=(1+Q(4,ELL+1))*(Q(L,5*ELL)+ln(P,Q(1,ELL))+ln(R,Q(1,ELL)))
        print("extra per slot and 60 times",name,fmt(loss),fmt(60*loss))
        assert loss<Q(374,1000) and 60*loss < Q(2241,100)
        for h,z in ([(70000,10),(30000,17),(500000,10),(70000,17)] if name=="A" else [(70000,10),(140000,10),(420000,1)]):
            D=h*(h+1)//2
            delta=loss*(z*(z+1)//2-1+Q(D-1,Q(ELL+1,4)+1))
            margin=Q(228135456 if name=="A" else 228405856,10**7)
            print("diagonal",name,h,z,fmt(delta),fmt(delta-margin))
            assert delta<margin
    if '--sieve' in __import__('sys').argv:
        from family import count_primes,count_sieve
        total=count_primes(ELL)-count_primes(2799999999)
        assert total==144275111==count_sieve(2800000000,ELL)
        print("counts agree",total)
