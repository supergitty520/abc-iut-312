"""Second complete check of the interval above 100000."""
from raw_data import *
from cert_support import count_primes
import subprocess,sys


def data(v,lower,upper):
    lines=[f"{lower} {upper}"]
    for x,y,z in BASE:
        lines.append(f"{x} {y} {z}")
    lines.append(" ".join(map(str,v)))
    return "\n".join(lines)+"\n"


def check(name,lower=100001,upper=CAP):
    initial()
    v,orders,L=VALUES[name]
    print("begin",name,lower,upper,flush=True)
    z=subprocess.run([".work/independent_support"],input=data(v,lower,upper),
                     text=True,stdout=subprocess.PIPE)
    print(name,z.stdout.strip(),flush=True)
    z.check_returncode()
    status,lo,hi,num=z.stdout.split()
    assert status=="OK" and (int(lo),int(hi))==(lower,upper)
    assert int(num)==count_primes(upper)-count_primes(lower-1)


if __name__=="__main__":
    for name in sys.argv[1:] or ["A"]:
        check(name)
