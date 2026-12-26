"""Checks for arXiv:2503.14510v2, Proposition 1.10 and (1.7).

Run python3 -B zhou_check.py, AND python3 -B cert_support.py gen41
after compiling cert_support.cpp, as explained in ZHOU.md.
The last rows use the much larger supporting computations from RAW.md.
"""
from fractions import Fraction as Q
import cert_data as data
import cert_height
import cert_local
from cert_margin import ln,fmt


def good_torsion(p,weight):
    # Only e<=p^2-1 and the elementary different bound are used.
    return ln(p,weight*(2+Q(1,p*p-1)))+ln(p+1,weight)


def bad_bound(ell,L,P,R,a,b,half=False):
    x=Q(4,ell+1)
    beta=1-Q(12,ell*(ell+1))
    U=1+2*x
    T=1+x+(x/2 if half else x)
    assert T>beta
    return (T-beta)*L+ln(P,U-beta/6-a*T)+ln(R,U-beta/6-b*T)


def show(name,bad,good,target):
    print(name,*map(fmt,(bad,good,bad+good)),flush=True)
    assert bad+good<target<0


def gen41():
    case=data.GEN41
    data.initial(case)
    ell,v,_,orders,_,cap=case
    P,R=data.P1,data.P2
    assert orders==(4,1) and 6*ell+1<P<R and cap==ell+1
    assert ell==170000009
    for p,u in zip((2,3,P,R),(1,0,4,1)):
        e,t,w,k=cert_local.jacobian(v,p)
        assert e==u
        if p==3: assert t*w%3
    e,t,w,k=cert_local.jacobian(v,7)
    assert (e,t,w)==(0,6,3) and cert_local.trace(t,w,7)==-4
    assert pow(-12,(ell-1)//2,ell)==ell-1
    # Four doublings are sufficient, with a looser bound on log c.
    L=245000000
    cert_height.height_bound((*case[:4],L,cap),4)
    assert L<15*ell
    bad=bad_bound(ell,L,P,R,*orders)
    W=1+Q(4,ell+1)
    good=ln(355,W)+ln(113,-W)+ln(2,W*Q(5,2))
    good+=good_torsion(3,W)+good_torsion(ell,W)
    show("GEN41 (4 doubles)",bad,good,-2)
    # Conditional on the seven-doubling height check in CERTIFICATE.md.
    show("GEN41 (7 doubles)",bad_bound(ell,case[4],P,R,*orders),good,-4)


def raw():
    import raw_data as r
    r.initial()
    ell=r.ELL
    assert ell%4==1
    W=1+Q(4,ell+1)
    core=ln(355,W)+ln(113,-W)+good_torsion(ell,W)
    for p,e,d in ((2,12,Q(5,3)),(3,12,Q(5,4)),(7,2,Q(1,2))):
        coef=d
        if e>=p-1:coef+=Q(1,p-1)+1-Q(p-1,e)
        core+=ln(p,W*coef)
        if e>p*(p-1):core+=ln(e,W)+ln(p-1,-W)
    for name in ("A","B"):
        _,orders,L=r.VALUES[name]
        bad=bad_bound(ell,L,r.P,r.R,*orders,True)
        good=core+good_torsion(5,W)
        show(name+" half",bad,good,-1 if name=="A" else -3)
        if name=="B":
            bad=bad_bound(ell,L,r.P,r.R,*orders)
            show(name+" all 1, e5=4",bad,core+ln(5,W),-3)


if __name__=="__main__":
    if not __debug__:raise SystemExit("enable assertions")
    gen41()
    raw()
