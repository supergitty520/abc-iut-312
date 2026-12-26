"""Exact rational upper bounds for the normalized signed difference (B-Q)/A'.

The word 'raw' means using IV Prop. 1.2's b as printed, without a sharper
logarithm bound. The evaluation is performed after passing to a normalized
fractional ideal, never on the unexpanded tensor lattice's Haar volume.
"""
from cert_data import *
from legendre_check import log_interval,SCALE


def ln(n,k):
    k=Q(k)  # Also keep exact division for integer coefficients.
    a,b=log_interval(n)
    return max(a*k,b*k)/SCALE


def fmt(x):
    # Round the upper bound upwards, not to nearest.
    z=-((-x.numerator*10**7)//x.denominator)
    return ("-" if z<0 else "")+str(abs(z)//10**7)+"."+str(abs(z)%10**7).zfill(7)


def bound(data,mult,small,raw_ell=False,spare=True,half=True):
    initial(data)
    ell,v,t,(a,b),L,cap=data
    assert cap>=mult*ell+1 and P1>=6*mult*ell+2 or (
        data==LEG41 and mult==10 and P1>=12*ell+2 and P2>=60*ell+2) or (
        data==GEN41FULL and mult==5 and (6*a+1)%5==0 and P1>=6*ell+2 and P2>=30*ell+2)
    A0=Q(ell+1,4)
    R=1+1/A0
    beta=1-Q(12,ell*(ell+1))
    T=R*(1-Q(1,mult*ell))+(Q(1,2) if half else 1)/A0
    U=R+1/A0
    assert T>beta
    bad=(T-beta)*L+ln(P1,U-beta/6-a*T)+ln(P2,U-beta/6-b*T)
    co=Q(3 if raw_ell else 2)+Q(3,ell-2)
    good=sum(ln(p,R*x+1/A0) for p,x in small.items())
    good+=ln(ell,R*co+1/A0)
    # pi < 355/113. Use upper bounds on the two signed log terms.
    good+=ln(355,R)+ln(113,-R)+(ln(2,Q(1,2)) if spare else 0)
    return bad,good,bad+good


# For LEG41, even elementary bounds for d at 2 and b_* at 3,5 suffice.
COARSE={2:5,3:Q(7,2),5:Q(17,6)}
# For the refinements, use the exact d at 2 and 3 and the universal bound at 5.
FINE={2:Q(9,2),3:1,5:Q(51,20)}
# At 5, e=4,8,12,16,20,24 suffices for a-1/e<=1/3.
SMALL_RAW={2:Q(25,4),3:2,5:Q(5,4)+2+Q(1,3)}
TESTS=[
    ("LEG41 coarse",LEG41,10,COARSE,False,True,True),
    ("LEG41 fine",LEG41,10,FINE,False,True,True),
    ("LEG41 sharpen ell only",LEG41,10,SMALL_RAW,False,True,True),
    ("LEG41 raw comparison",LEG41,10,SMALL_RAW,True,True,True),
    ("GEN31 crude floors",GEN31,1,{2:Q(9,2),3:2},False,True,False),
    ("GEN31 full 30",GEN31,5,{2:Q(9,2),3:2,5:SMALL_RAW[5]},False,True,True),
    ("GEN41 raw",GEN41,1,{2:Q(9,2),3:2},True,True,True),
    ("GEN41 full 30",GEN41FULL,5,{2:Q(9,2),3:2,5:SMALL_RAW[5]},True,True,True)
]


if __name__=="__main__":
    for name,*args in TESTS:
        ans=bound(*args)
        print(name,*map(fmt,ans))
        if name!="LEG41 raw comparison":assert ans[-1]<0
