from src.siddhanta_cakra.mula import Mula
from src.siddhanta_cakra.determination import basis_primes
from sympy import factorint
from collections import defaultdict
from math import gcd
m=Mula();ps=[p for p in basis_primes(250000) if p>61];pr=m.lib.sc27_trace_probe
for t in range(4,17,2):
    split=[];non=defaultdict(list)
    for p in ps:
        chi=pow(t*t-4,(p-1)//2,p)
        if chi==0:continue
        b=p-1 if chi==1 else p+1
        order=b
        for d in factorint(b):
            while order%d==0 and pr(p,t,order//d,1)==2:order//=d
        if chi==1:split.append((p,order))
        else:non[order].append(p)
    from sympy import divisors
    found=[]
    for p,o in split:
        for d in divisors(p-1):
            for q in non.get(d,()):
                n=p*q
                if n<=100000000 or (q+1)%o:continue
                if m.run([n],'trace_audit')[0]==2 and m.run([n],'power_audit')[0]==0:
                    found.append((n,p,q,t));print(found[-1],flush=True)
                    if len(found)>=3:break
            if len(found)>=3:break
        if len(found)>=3:break
    if found:break
print('done',flush=True)
