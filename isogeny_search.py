"""Additional Mordell method using the 3-isogeny in the other direction.

Public point coordinates from the ICARM elliptic rank database.
This file uses only exact points and approximate heights for selection.
"""
from mordell import *

CSET={
 5353:(-372125032759793292504206216035176846,1,
  (3305847422693,1312719545984323365517),
  '719348197212 723514296612 792140821962 934602961026 943972015182 1087446943128 3824507353986 11546020344516 15440806419396 29371635052032 48370098074922/49 90736057278612/121 1703218483406692/81 643705634935524/289 19093489091644758/361 6997913529722698/7569 4791447068166626182/4124961'),
 5355:(10047375884514418897613567832949774835,1,
  (3305847422693,1312719545984323365517),
  '757573329793 -2116705797555 -769203050657 2783979928513 2922536900145 3388626073785 -1851211719105 -246871020695/4 184903737432015 635766945574845 69692757769369/9 -31027514938215/16 49022929756479/25 -31778006424891/25 558760636828569/100 124844700337874265/64 7757407459613095/41209'),
 9141:(-250463632028803091400316436,0,
  (1955082839,32027240359404931),
  '644034110 1035267758 815091398 630392910 3085452710 732858845 2989577046 335767884630/361 918729246 9353772950 930489758 25367665173 1471990638 80713173173 11920950045 1612746150')
}


def source(k):
    b,a,ps,txt=CSET[k]
    h=16*(4*b+1) if a else b
    assert h%math.prod(ps)==0
    DATA[str(k)]=(ps,h//math.prod(ps),[(4 if a else 1)*Q(s) for s in txt.split()])
    S=Source(str(k))
    # phi(x,y) = ((x^3+4B)/x^2,y(x^3-8B)/x^3)
    S.images=[((x**3+4*h)/(x*x),y*(x**3-8*h)/x**3) for x,y in S.P]
    assert all(y*y==x**3-27*S.B for x,y in S.images)
    return S


if __name__=='__main__':
    for k in CSET:
        S=source(k)
        print(k,S.logconst,math.log(S.det))
        for q in ([(4,1)] if k==9141 else [(0,3),(5,0),(2,2),(4,1),(6,0)]):
            S.test(q)



def projective(P):
    out=[]
    for x,y in P:
        t=math.isqrt(x.denominator)
        assert t*t==x.denominator and t**3==y.denominator
        out.append((x.numerator,y.numerator,t))
    return out


def trial(S,pts,start,end,program=".work/isogeny_sieve"):
    import subprocess
    if not pts:return []
    base=projective(S.P)
    lines=[f"{len(pts)} {start} {end} 1"]
    if len(base)==16:base.append(base[-1])
    for x,y,z in base:lines.append(f"{x} {y} {z}")
    for h,v in pts:lines.append(" ".join(map(str,(*v,*([0]*(17-len(v)))))))
    sub=subprocess.run([program],input="\n".join(lines)+"\n",stdout=subprocess.PIPE,
                         text=True,check=True)
    kept=[]
    assert len(sub.stdout.splitlines())==len(pts)
    for i,row in enumerate(sub.stdout.splitlines()):
        r,*qs=map(int,row.split())
        assert r==i
        if not qs:kept.append(pts[i])
    return kept


def vp(a,p):
    if a==0:return 10**4
    t=0
    while a%p==0:
        t+=1
        a//=p
    return t


def check_local(S,v,p):
    from cert_local import jacobian
    x,y,z,k=jacobian(v,p,projective(S.P),S.B,True)
    u=x**3+4*S.B*z**6
    a=vp(u,p)
    b=2*(vp(x,p)+vp(z,p))
    assert min(a,b)<k and b<k
    j=vp(64,p)+3*(a-b)-vp(S.B,p)
    return j,vp(x,p),vp(y,p),vp(z,p)


def screen(k,orders,limit,tag=""):
    S=source(k)
    q=choices(S,orders,limit)
    print(k,orders,len(q),flush=True)
    q=trial(S,q,11,5000)
    out=[]
    for h,v in q:
        if k!=9141 and check_local(S,v,7)[0]<0:continue
        if k==9141 and check_local(S,v,7)[0]<0:continue
        if check_local(S,v,2)[0]<0 or check_local(S,v,3)[0]<0 or check_local(S,v,5)[0]<0:continue
        out.append((h,v))
    print('local',len(out),flush=True)
    out=trial(S,out,5001,100000)
    print('100k',len(out),out[:1],flush=True)
    path=Path('.work/z'+str(k)+'_'+str(orders[0])+str(orders[1])+tag)
    path.write_text(''.join(' '.join(map(str,(x,*v)))+'\n' for x,v in out))
    return out
