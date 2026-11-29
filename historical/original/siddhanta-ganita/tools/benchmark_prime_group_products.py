"""Exact factor validation; preparation separate from query time. Sieve validation only."""
import json,sys,platform
from statistics import median
from time import perf_counter
from src.prime_group_products import *
from src.prime_square_screen import build_square_block_tree,square_block_factor
from tools.benchmark_prime_constructions import sieve

def payload(tree):return sum((v.bit_length()+7)//8 for row in tree.levels for v in row)

def query_benchmark(N,reps,groups):
    ref=sieve(N); records={}; methods={}; trees={}
    for name,fn in [('cycle11',lambda:build_square_block_tree(N))]+[(f'group_{m}',lambda m=m:build_group_product_tree(N,m)) for m in groups]:
        t=[]
        for _ in range(5):
            start=perf_counter();tree=fn();t.append(perf_counter()-start)
        trees[name]=tree;methods[name]=square_block_factor if name=='cycle11' else grouped_factor
        records[name]={'setup_median_seconds':median(t),'padded_leaves':len(tree.levels[0]),'stored_integer_payload_bytes':payload(tree),'times':[]}
    assert len({t.levels[-1][0] for t in trees.values()})==1
    for rep in range(reps):
        names=list(trees);names=names if rep%2==0 else names[::-1]
        for name in names:
            tr=trees[name];fn=methods[name];t=perf_counter();p=c=0
            for n in range(2,N+1):
                f=fn(n,tr)
                assert (f is None)==bool(ref[n]),(name,n,f)
                if f is None:p+=1
                else:assert 1<f<n and n%f==0;c+=1
            elapsed=perf_counter()-t;records[name]['times'].append(elapsed);records[name].update(primes=p,proper_factors=c,errors=0)
            print(N,name,round(elapsed,6),p,c,flush=True)
    for rec in records.values():rec['median_seconds']=median(rec['times'])
    return records

def preparation_benchmark(maximum=10**12,reps=3):
    t=[];ref=None
    for _ in range(reps):
        start=perf_counter();tree=build_square_block_tree(maximum);t.append(perf_counter()-start)
        if ref is None:ref=tree.levels[-1][0]
        else:assert ref==tree.levels[-1][0]
    records={'cycle11':dict(times=t,median_seconds=median(t),padded_leaves=len(tree.levels[0]),stored_integer_payload_bytes=payload(tree))}
    print('preparation',maximum,'cycle11',records['cycle11'],flush=True)
    for m in (1,2,4,8,16):
        for method in ('paired','horner','differences'):
            ts=[]
            for _ in range(reps):
                start=perf_counter();tr=build_group_product_tree(maximum,m,method);ts.append(perf_counter()-start);assert tr.levels[-1][0]==ref
            name=f'{m}_{method}';records[name]=dict(times=ts,median_seconds=median(ts),padded_leaves=len(tr.levels[0]),stored_integer_payload_bytes=payload(tr))
            print('preparation',maximum,name,records[name],flush=True)
    return {'maximum':maximum,'bound':tree.bound,'root_bits':ref.bit_length(),'records':records}

if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 10**6; reps=int(sys.argv[2]) if len(sys.argv)>2 else 3
    groups=tuple(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else (1,2,4,8,16)
    out={'limit':N,'repetitions':reps,'python':platform.python_version(),'note':'Validation included in query times; setup outside; preparation payload excludes Python overhead. Group size 1 is a control with identical leaf layout but changed leaf search.','query':query_benchmark(N,reps,groups)}
    with open(f'data/prime_group_products_{N}.json','w') as f:json.dump(out,f,indent=2)
    if '--prepare' in sys.argv:
        out['preparation']=preparation_benchmark(10**12)
        with open(f'data/prime_group_products_{N}.json','w') as f:json.dump(out,f,indent=2)
