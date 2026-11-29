"""Alternating-order timing control and cold-query checks for Cycle 10.
Run after benchmark_prime_constructions.py. Reference sieve and isqrt
are validation only. Known-prime tree is a comparator, not the proposal.
"""
from tools.benchmark_prime_constructions import sieve
from src.prime_factor_constructions import CandidateTree, build_candidate_tree, tree_factor
from src.prime_research import exact_wheel, prime_product_index, prime_product_factor_at_bound
from pathlib import Path
from statistics import median
from time import perf_counter
from math import isqrt
import json

def main():
    N=1000000; ref=sieve(N); tree=build_candidate_tree(N); B=tree.bound
    t=perf_counter();vals=[k for k in range(7,B+1) if exact_wheel(k).prime];nleaf=len(vals);size=1
    while size<len(vals):size*=2
    vals += [1]*(size-len(vals));levels=[tuple(vals)]
    while len(vals)>1:
        vals=[vals[i]*vals[i+1] for i in range(0,len(vals),2)];levels.append(tuple(vals))
    pt=CandidateTree(N,B,tuple(levels));prime_setup=perf_counter()-t
    p=prime_product_index(N);times={x:[] for x in ('prime_prefix','candidate_tree','prime_tree_control')}
    for rep in range(3):
        for mode in (('prime_prefix','candidate_tree','prime_tree_control') if rep%2==0 else ('prime_tree_control','candidate_tree','prime_prefix')):
            t=perf_counter();k=1;pr=fc=0
            for n in range(2,N+1):
                if mode=='prime_prefix':
                    if (k+1)**2<=n:k+=1
                    f=prime_product_factor_at_bound(n,p,k)
                else:f=tree_factor(n,tree if mode=='candidate_tree' else pt)
                assert (f is None)==bool(ref[n]);pr+=f is None
                if f is not None:assert 1<f<n and n%f==0;fc+=1
            times[mode].append(perf_counter()-t)
    d={'repeated_million_factor_recovery':{k:{'seconds':v,'median_seconds':median(v)} for k,v in times.items()},'prime_tree_setup_seconds':prime_setup,'prime_tree_integer_payload_bytes':sum((v.bit_length()+7)//8 for row in pt.levels for v in row),'prime_tree_leaves':nleaf,'note':'Three sequential validated runs with alternating order. Known-prime tree is a control; loop environment differs from single-pass runner.'}
    rows=[]
    for N in (1000000,100000000,10000000000):
        a=N-17;t=perf_counter();tr=build_candidate_tree(N);setup=perf_counter()-t;t=perf_counter();f=tree_factor(a,tr);qt=perf_counter()-t
        check=next((k for k in range(2,isqrt(a)+1) if a%k==0),None);assert (f is None)==(check is None) and (f is None or 1<f<a and a%f==0)
        rows.append({'n':a,'bound':tr.bound,'cold_setup_seconds':setup,'query_seconds':qt,'factor':f,'payload_bytes':sum((x.bit_length()+7)//8 for row in tr.levels for x in row)})
    d['cold_queries']=rows
    p=Path('data/prime_constructions_benchmark.json');j=json.loads(p.read_text());j['controls']=d;p.write_text(json.dumps(j,indent=2)+'\n');print(d)
if __name__=='__main__':main()
