"""Invoke cert_support.cpp and check the count against independent prime counting."""
import math,subprocess,sys
from cert_data import *


def count_primes(n):
    # Dynamic programming over all distinct floor(n/i) and integers <= sqrt(n).
    h=isqrt(n)
    vals=[n//i for i in range(1,h+1)]
    vals+=list(range(vals[-1]-1,0,-1))
    count={v:v-1 for v in vals}
    for p in range(2,h+1):
        a=count[p-1]
        if count[p]==a:continue
        for v in vals:
            if v<p*p:break
            count[v]-=count[v//p]-a
    return count[n]


def run(data):
    initial(data)
    ell,v,t,orders,limit,cap=data
    lines=[f"5 {cap}",str(B)]
    lines.extend(f"{x} {y}" for x,y in BASIS)
    lines.append(" ".join(map(str,v)))
    sub=subprocess.run([".work/cert_support"],input="\n".join(lines)+"\n",
                       stdout=subprocess.PIPE,text=True,check=True)
    k=int(sub.stdout)
    assert k==count_primes(cap)-2
    print(ell,"verified",k,"primes in [5,",cap,"]",flush=True)


if __name__=="__main__":
    assert __debug__
    options={"leg41":LEG41,"leg31":LEG31,"gen41":GEN41,"gen41full":GEN41FULL,"gen31":GEN31}
    for name in sys.argv[1:] or ["leg41"]:
        run(options[name])
