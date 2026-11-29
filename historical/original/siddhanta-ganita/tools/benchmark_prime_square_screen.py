"""Like-for-like exact factor output; sieve used only for validation."""
import json,sys,platform
from time import perf_counter
from math import isqrt
from src.prime_square_screen import *
from src.prime_factor_constructions import tree_factor
from tools.benchmark_prime_constructions import sieve

def run(N):
    ref=sieve(N);t=perf_counter(); prep=build_square_screen(N,4);setup=perf_counter()-t
    tree,squares,inv,span=prep
    counts=dict(small=0,square=0,difference=0,remaining_composite=0,remaining_prime=0,mod120_possible=0)
    for n in range(2,N+1):
        if ref[n]:counts['remaining_prime']+=1;continue
        if SMALL[n%30]:counts['small']+=1;continue
        if n%120 in (1,49):counts['mod120_possible']+=1
        if n in inv:counts['square']+=1;continue
        a=bisect_left(squares,n);end=a+span
        a+=int(a%2!=(1 if n%4==1 else 0))
        for x in range(a,end,2):
            b=inv.get(x*x-n)
            if b is not None and 1<x-b<n:counts['difference']+=1;break
        else:counts['remaining_composite']+=1
    modes=('baseline','wheel','square','residue_square','difference');results={}
    for mode in modes:
        start=perf_counter();pr=co=0
        for n in range(2,N+1):
            f=tree_factor(n,tree) if mode=='baseline' else screened_factor(n,prep,mode)
            assert (f is None)==bool(ref[n]),(n,mode,f)
            if f is None:pr+=1
            else:assert 1<f<n and n%f==0;co+=1
        results[mode]=dict(seconds=perf_counter()-start,primes=pr,proper_factors=co,errors=0)
        print(N,mode,results[mode],flush=True)
    out=dict(limit=N,setup_seconds=setup,counts=counts,results=results,python=platform.python_version(),note='One sequential pass per mode; includes independent validation. Shared setup outside times. Four consecutive a positions before parity selection. No prime list in tested algorithms.')
    print(counts,flush=True);return out
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 1000000
    with open(f'data/prime_square_screen_{N}.json','w') as f:json.dump(run(N),f,indent=2)
