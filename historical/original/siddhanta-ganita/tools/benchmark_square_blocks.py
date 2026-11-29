"""Same-run exact-factor comparison for fixed candidate and square blocks."""
from time import perf_counter
from math import isqrt
from statistics import median
import json,sys
from src.prime_factor_constructions import build_candidate_tree,tree_factor
from src.prime_square_screen import build_square_block_tree,square_block_factor,build_square_screen,screened_factor
from tools.benchmark_prime_constructions import sieve

def bench(N,repeats=3):
    ref=sieve(N);records={};tables={}
    for name,make in [('candidate',build_candidate_tree),('blocks',build_square_block_tree),('wheel',build_square_screen)]:
        times=[]
        for _ in range(5):
            t=perf_counter();v=make(N);times.append(perf_counter()-t)
        tables[name]=v;tree=v[0] if name=='wheel' else v
        records[name]=dict(setup_median_seconds=median(times),tree_payload_bytes=sum((x.bit_length()+7)//8 for row in tree.levels for x in row),padded_leaves=len(tree.levels[0]),times=[])
    fns={'candidate':lambda n:tree_factor(n,tables['candidate']),'blocks':lambda n:square_block_factor(n,tables['blocks']),'wheel':lambda n:screened_factor(n,tables['wheel'],'wheel')}
    for r in range(repeats):
        for name in (list(fns) if r%2==0 else list(reversed(fns))):
            fn=fns[name];start=perf_counter();p=c=0
            for n in range(2,N+1):
                f=fn(n);assert (f is None)==bool(ref[n])
                if f is None:p+=1
                else:assert 1<f<n and n%f==0;c+=1
            elapsed=perf_counter()-start;records[name]['times'].append(elapsed);records[name].update(primes=p,proper_factors=c,errors=0)
            print(N,name,elapsed,flush=True)
    for item in records.values():item['median_seconds']=median(item['times'])
    return records
if __name__=='__main__':
    N=int(sys.argv[1]);reps=int(sys.argv[2]);out=bench(N,reps)
    with open(f'data/prime_square_blocks_{N}.json','w') as f:json.dump(out,f,indent=2)
