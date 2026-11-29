"""Local comparisons; source-based arithmetic and derived software kept distinct.
All methods return a proper factor or None. Sieve / exact wheel controls verify
results. Batch timings include checks; standalone medians exclude checks but
include polynomial and point-tree preparation and fresh streaming offsets.
"""
import json,sys,platform
from pathlib import Path
from time import perf_counter
from statistics import median
from math import isqrt
from src.prime_multipoint_products import shared_factor,adaptive_shared_factor,balanced_group_blocks
from src.prime_modular_products import streaming_factor,_offsets
from src.prime_group_products import build_group_product_tree,grouped_factor
from src.prime_research import exact_wheel
from tools.benchmark_prime_constructions import sieve

OUT=Path('data/prime_multipoint_benchmark.json')

def fresh():
    return json.loads(OUT.read_text()) if OUT.exists() else {'python':platform.python_version(),'notes':'Local timings, no external primality oracle in production. Exact wheel for standalone validation, sieve for batch validation. Raw timings retained. Polynomial multiplication uses carry-free Python big integers, explicitly derived implementation.'}

def save(out):OUT.write_text(json.dumps(out,indent=2)+'\n')

def check(n,f,prime):
    assert (f is None)==prime,(n,f,prime)
    if f is not None:assert 1<f<n and n%f==0,(n,f)

def batch(limit,which):
    out=fresh();ref=sieve(limit);t=perf_counter();tree=build_group_product_tree(limit,8);setup=perf_counter()-t
    methods={'cycle12_cached':lambda n:grouped_factor(n,tree),'cycle13_stream':streaming_factor,'cycle14_shared':shared_factor,'cycle14_adaptive':adaptive_shared_factor}
    for name,fn in methods.items():
        if which and name not in which:continue
        p=c=0;t=perf_counter()
        for n in range(2,limit+1):
            f=fn(n);check(n,f,bool(ref[n]));p+=f is None;c+=f is not None
        record={'seconds':perf_counter()-t,'primes':p,'proper_factors':c,'errors':0,'setup_seconds':setup if name=='cycle12_cached' else 0}
        out.setdefault('batch',{}).setdefault(str(limit),{})[name]=record;save(out);print(limit,name,record,flush=True)

def standalone(indices):
    out=fresh();inputs=[999983,9999999967,999999999989,99999999999973,9999999999999937,1000003*1000033,7*14285714285719,1000003**2,10000019*10000169]
    methods={'cycle09_wheel':lambda n:exact_wheel(n).factor,'cycle13_stream':streaming_factor,'cycle14_shared':shared_factor,'cycle14_adaptive':adaptive_shared_factor}
    for idx in indices:
        n=inputs[idx];reference=exact_wheel(n).factor;b=isqrt(n);m=balanced_group_blocks(b);full=(b+1)//(30*m)
        row={'n':n,'reference_factor':reference,'bound':b,'blocks':m,'degree':4*m,'full_groups':full,'direct_paired_factors_at_balanced_width':4*m*full,'offsets_plus_centres':4*m+full,'tail_span':b-full*30*m+1,'methods':{}}
        # rotate order across repeats; no traced-allocation timing mixed in.
        names=list(methods);times={name:[] for name in names};fs={}
        for repeat in range(3):
            for name in names[repeat:]+names[:repeat]:
                _offsets.cache_clear();t=perf_counter();f=methods[name](n);elapsed=perf_counter()-t;check(n,f,reference is None);times[name].append(elapsed);fs[name]=f
        for name in names:row['methods'][name]={'median_seconds':median(times[name]),'seconds':times[name],'factor':fs[name]}
        rows=out.setdefault('standalone',[]);rows[:]=[r for r in rows if r['n']!=n];rows.append(row);save(out);print(n,reference,{k:round(v['median_seconds'],6) for k,v in row['methods'].items()},flush=True)

def batch_segment(limit,lo,hi):
    """Checkpointed exhaustive range. Disjoint inclusive intervals, no sampling."""
    if not 2<=lo<=hi<=limit:raise ValueError('invalid interval')
    out=fresh();ref=sieve(limit)
    for name,fn in [('cycle14_shared',shared_factor),('cycle14_adaptive',adaptive_shared_factor)]:
        p=c=0;t=perf_counter()
        for n in range(lo,hi+1):
            f=fn(n);check(n,f,bool(ref[n]));p+=f is None;c+=f is not None
        row={'lo':lo,'hi':hi,'seconds':perf_counter()-t,'primes':p,'proper_factors':c,'errors':0}
        rows=out.setdefault('segments',{}).setdefault(str(limit),{}).setdefault(name,[])
        rows[:]=[r for r in rows if (r['lo'],r['hi'])!=(lo,hi)];rows.append(row);rows.sort(key=lambda r:r['lo'])
        end=1
        for r in rows:
            if r['lo']!=end+1:break
            end=r['hi']
        if end==limit:
            totals={key:sum(r[key] for r in rows) for key in ('seconds','primes','proper_factors','errors')}
            totals.update(setup_seconds=0,segmented=True)
            out.setdefault('batch',{}).setdefault(str(limit),{})[name]=totals
        save(out);print(name,row,flush=True)

if __name__=='__main__':
    if sys.argv[1]=='batch':batch(int(sys.argv[2]),sys.argv[3:])
    elif sys.argv[1]=='standalone':standalone(list(map(int,sys.argv[2:])))
    elif sys.argv[1]=='segment':batch_segment(*map(int,sys.argv[2:5]))
