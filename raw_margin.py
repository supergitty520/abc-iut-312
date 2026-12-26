"""IV numerical test without any change to the printed b_i.

All log intervals and coefficients are rational. Bounds apply only after
verification of the point identities, the sieve, and the stated premises.
"""
from raw_data import *
from cert_margin import ln,fmt


def bound(name,half=True,tame5=False,spare=True):
    initial()
    v,(a,b),L=VALUES[name]
    A=Q(ELL+1,4)
    weight=1+1/A
    beta=1-Q(12,ELL*(ELL+1))
    T=weight+(Q(1,2) if half else 1)/A
    U=weight+1/A
    assert T>beta
    bad=(T-beta)*L+ln(P,U-beta/6-a*T)+ln(R,U-beta/6-b*T)
    c5=2 if tame5 else Q(43,12)
    terms={2:Q(91,12),3:Q(25,6),5:c5,7:Q(1,2),ELL:3+Q(3,ELL-2)}
    good=sum(ln(p,weight*c+1/A) for p,c in terms.items())
    good+=ln(355,weight)+ln(113,-weight)
    if spare:good+=ln(2,Q(1,2))
    return bad,good,bad+good


if __name__=="__main__":
    for name in VALUES:
        for half in (True,False):
            for tame5 in ((False,True) if name=="B" else (False,)):
                b,g,total=bound(name,half,tame5)
                print(name,"half",half,"tame5",tame5,*map(fmt,(b,g,total)))
                if half or tame5:
                    assert total<0
                    if name=="B":
                        extra=ln(7,(1+Q(4,ELL+1))/4)
                        print("  rational model and compositum",*map(fmt,(b,g+extra,total+extra)))
                        assert total+extra<-Q(9,10)
