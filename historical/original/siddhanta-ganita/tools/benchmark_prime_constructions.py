"""Cycle 10 reproducible benchmark. Sieve/isqrt are validation only."""
import json,platform,argparse
from pathlib import Path
from math import isqrt,prod
from time import perf_counter
from src.prime_factor_constructions import *
from src.prime_research import prime_product_index,prime_product_factor_at_bound

def sieve(N):
    flags=bytearray(b'\1')*(N+1);flags[:2]=b'\0\0'
    for p in range(2,isqrt(N)+1):
        if flags[p]:flags[p*p::p]=b'\0'*((N-p*p)//p+1)
    return flags

def compare(N,ref,modes):
    results={}
    for mode in modes:
        start=perf_counter();B=isqrt(N)
        if mode=='prime_prefix':p=prime_product_index(N)
        elif mode=='reduced_prefix':
            p=[1,1];v=1
            for k in range(2,B+1):
                if k in (2,3,5) or (k%2 and k%3 and k%5):v*=k
                p.append(v)
            p=tuple(p)
        else:tree=build_candidate_tree(N)
        setup=perf_counter()-start
        if mode.endswith('prefix'):payload=sum((x.bit_length()+7)//8 for x in set(p))
        else:payload=sum((x.bit_length()+7)//8 for row in tree.levels for x in row)
        t=perf_counter();pr=fc=0;k=1
        for n in range(2,N+1):
            if mode.endswith('prefix'):
                if (k+1)**2<=n:k+=1
                f=prime_product_factor_at_bound(n,p,k)
            else:f=tree_factor(n,tree,least=mode.endswith('least'))
            assert (f is None)==bool(ref[n]),(mode,n,f)
            if f is None:pr+=1
            else:
                assert 1<f<n and n%f==0,(mode,n,f)
                if mode.endswith('least'):assert ref[f],(n,f)
                fc+=1
        results[mode]=dict(seconds=perf_counter()-t,setup_seconds=setup,integer_payload_bytes=payload,primes=pr,proper_factors=fc,errors=0)
        print(N,mode,results[mode],flush=True)
    return results

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--large',type=int,default=10_000_000);args=parser.parse_args()
    N=args.large;assert N>=1000000;ref=sieve(N);out={'python':platform.python_version(),'platform':platform.platform(),'timing_note':'One sequential pass per mode, includes independent validation; setup separate; integer payload proxy not total memory. Prior benchmark timing not reused.'}
    out['range_1000000']=compare(1000000,ref,('prime_prefix','reduced_prefix','candidate_tree','candidate_tree_least'))
    if N>1000000:out[f'range_{N}']=compare(N,ref,('prime_prefix','candidate_tree'))
    t=perf_counter();tree=build_candidate_tree(100000);count=0
    for n in range(2,100001):
        fs=tree_factorization(n,tree);assert prod(fs)==n and all(ref[p] for p in fs);count+=1
    out['complete_factorizations']=dict(limit=100000,inputs=count,seconds=perf_counter()-t,errors=0)
    t=perf_counter();tree=build_candidate_tree(10000);hits=pr=0
    for n in range(2,10001):
        c=1;expected=None
        for k in range(1,isqrt(n)+1):
            c=c*(n-k+1)//k
            if c%n:expected=(k,c%n);break
        assert selection_failure(n,tree)==expected
        if expected:hits+=1
        else:pr+=1
    out['selection']=dict(limit=10000,first_failure_matches=hits,prime_matches=pr,seconds=perf_counter()-t,errors=0)
    R64={i*i%64 for i in range(64)}
    for span in (8,64):
        t=perf_counter();hits=miss=old_roots=new_roots=checks=0
        for n in range(3,100001,2):
            if ref[n]:continue
            a=isqrt(n)+(isqrt(n)**2!=n);old=None
            for x in range(a,a+span):
                d=x*x-n
                if d%64 not in R64:continue
                old_roots+=1;b=isqrt(d)
                if b*b==d:old=x-b if x-b>1 else None;break
            f,c,r=near_square_factor(n,span);checks+=c;new_roots+=r
            assert f==old and (f is None or n%f==0),(n,f,old)
            if f:hits+=1
            else:miss+=1
        out[f'square_span_{span}']=dict(odd_composites=hits+miss,proper_factor_hits=hits,inconclusive=miss,prior_mod64_root_checks=old_roots,new_root_checks=new_roots,parity_candidate_checks=checks,validation_seconds=perf_counter()-t)
    t=perf_counter();total=final=state=union=extra=failed=neg=neghit=prime=primefail=0;max_bits=0;examples=[]
    for n in range(3,10001,2):
        if isqrt(n)**2==n:continue
        isprime=bool(ref[n]);prime+=isprime;total+=not isprime
        try:f,g,steps,bits,minus=cyclic_factor_evidence(n)
        except (RuntimeError,ArithmeticError,ValueError):
            if isprime:primefail+=1
            else:failed+=1
            continue
        max_bits=max(max_bits,bits)
        if minus and not isprime:neg+=1;neghit+=g is not None;assert f is None
        for d in (f,g):
            if d:assert not isprime and 1<d<n and n%d==0
        if isprime:continue
        final+=f is not None;state+=g is not None;union+=bool(f or g)
        if g and not f:
            extra+=1
            if len(examples)<12:examples.append({'n':n,'state_factor':g,'negative_one_composed':minus,'state_count':steps,'final_x_bits':bits})
    out['chakravala']=dict(limit=10000,odd_nonsquare_composites=total,final_factor_hits=final,intermediate_factor_hits=state,union_hits=union,new_hits=extra,inconclusive=total-union,solver_failures=failed,negative_one_compositions=neg,negative_one_state_hits=neghit,prime_inputs=prime,prime_solver_failures=primefail,max_final_x_bits=max_bits,seconds=perf_counter()-t,new_examples=examples)
    print('auxiliary',{k:v for k,v in out.items() if not k.startswith('range')},flush=True)
    Path('data/prime_constructions_benchmark.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
