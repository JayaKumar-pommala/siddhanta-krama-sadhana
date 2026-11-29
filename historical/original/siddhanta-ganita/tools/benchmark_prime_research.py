"""Consecutive full-range validation and local timing; sieve is reference only.
Run from repository root: python tools/benchmark_prime_research.py
Timing includes validation/counters, not a microbenchmark. Precomputed table
baselines use advancing square bounds or prime-list division, as documented.
"""
import sys,time,json,platform
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.prime_research import exact_wheel,exact_hybrid,residue_evidence,prime_product_index,prime_product_factor_at_bound
from src.kuttaka import mutual_divisor
from src.roots import square_root
LIMIT=int(sys.argv[1]) if len(sys.argv)>1 else 1_000_000
assert LIMIT>=2
ref=bytearray(b'\1')*(LIMIT+1);ref[:2]=b'\0\0'
for d in range(2,square_root(LIMIT).root+1):
    if ref[d]:ref[d*d::d]=b'\0'*((LIMIT-d*d)//d+1)
root=square_root(LIMIT).root
start=time.perf_counter();primes=[p for p in range(2,root+1) if exact_wheel(p).prime]
products=[1]*(root+1);v=1;idx=0
for k in range(2,root+1):
    if idx<len(primes) and primes[idx]==k:v*=k;idx+=1
    products[k]=v
prep=time.perf_counter()-start
out={'limit':LIMIT,'inputs':LIMIT-1,'oracle_primes':sum(ref),'oracle_composites':LIMIT-1-sum(ref),'python':platform.python_version(),'platform':platform.platform(),'prime_table_entries':len(primes),'table_preparation_seconds':prep,'methods':{}}
for label,fn in [('wheel',exact_wheel),('hybrid_classification',exact_hybrid),('hybrid_full_factor',lambda n:exact_hybrid(n,recover_factor=True))]:
    st=time.perf_counter();methods=Counter();pc=cc=fc=div=mul=0;err=0
    for n in range(2,LIMIT+1):
        a=fn(n);err+=a.prime!=bool(ref[n]);pc+=a.prime;cc+=not a.prime
        if a.factor is not None:
            assert not a.prime and 1<a.factor<n and n%a.factor==0,(n,a)
            fc+=1
        div+=a.trial_divisions;mul+=a.modular_multiplications;methods[a.method]+=1
    assert err==0
    out['methods'][label]=dict(seconds=time.perf_counter()-st,primes=pc,composites=cc,errors=err,composites_with_factors=fc,trial_divisions=div,modular_multiplications=mul,paths=dict(methods));print(label,out['methods'][label],flush=True)
st=time.perf_counter();div=fc=pc=0
for n in range(2,LIMIT+1):
    factor=None
    for p in primes:
        if p*p>n:break
        div+=1
        if n%p==0:factor=p;break
    assert (factor is None)==bool(ref[n]);pc+=factor is None;fc+=factor is not None
out['methods']['prime_list_division']=dict(seconds=time.perf_counter()-st,primes=pc,composites=fc,errors=0,composites_with_factors=fc,trial_divisions=div);print('prime_list_division',out['methods']['prime_list_division'],flush=True)
st=time.perf_counter();pc=fc=whole=0;k=1
for n in range(2,LIMIT+1):
    if (k+1)**2<=n:k+=1
    g=mutual_divisor(n,products[k]);isprime=g==1
    assert isprime==bool(ref[n]);pc+=isprime
    if not isprime:
        assert 1<g<=n and n%g==0
        if g<n:fc+=1
        else:whole+=1
out['methods']['prime_product_common_divisor']=dict(seconds=time.perf_counter()-st,primes=pc,composites=fc+whole,errors=0,composites_with_factors=fc,whole_number_gcd=whole,common_divisor_calls=LIMIT-1,uses_consecutive_bound=True);print('prime_product_common_divisor',out['methods']['prime_product_common_divisor'],flush=True)
st=time.perf_counter();index=prime_product_index(LIMIT);prep2=time.perf_counter()-st
assert index==tuple(products)
st=time.perf_counter();pc=fc=0;k=1
for n in range(2,LIMIT+1):
    if (k+1)**2<=n:k+=1
    f=prime_product_factor_at_bound(n,index,k)
    assert (f is None)==bool(ref[n]);pc+=f is None
    if f is not None:
        assert 1<f<n and n%f==0;fc+=1
out['methods']['prime_product_split_factor']=dict(seconds=time.perf_counter()-st,preparation_seconds=prep2,primes=pc,composites=fc,errors=0,composites_with_factors=fc,uses_consecutive_bound=True);print('prime_product_split_factor',out['methods']['prime_product_split_factor'],flush=True)
st=time.perf_counter();counts=Counter();survivors=[]
for n in range(3,LIMIT+1,2):
    ev=residue_evidence(n);counts['odd_inputs']+=1
    if ev.status=='COMPOSITE':
        assert not ref[n];counts['composite_witnesses']+=1
        if ev.factor is not None:assert 1<ev.factor<n and n%ev.factor==0;counts['factors']+=1
        if ev.reason=='nontrivial square root of unity':counts['nontrivial_roots']+=1
    elif not ref[n]:survivors.append(n)
    else:counts['primes_inconclusive']+=1
out['raw_base2']={**counts,'composite_survivors':len(survivors),'first_survivors':survivors[:20],'all_survivors':survivors,'seconds':time.perf_counter()-st};print('raw_base2',out['raw_base2'],flush=True)
path=Path(__file__).resolve().parents[1]/'data/prime_research_benchmark.json';path.write_text(json.dumps(out,indent=2)+'\n');print('saved',path,flush=True)
