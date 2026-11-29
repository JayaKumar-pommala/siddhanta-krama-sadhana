"""Cycle 12 cached products versus Cycle 13 streaming residues.
Sieve/trial division validation only. Batch timings include verification;
standalone timings include fresh preparation but exclude validation.
"""
import json,sys,platform,tracemalloc
from math import isqrt
from statistics import median
from time import perf_counter
from pathlib import Path
from src.prime_modular_products import streaming_factor, modular_group_row, modular_group_row_differences, _offsets
from src.prime_group_products import build_group_product_tree, grouped_factor
from tools.benchmark_prime_constructions import sieve
from src.prime_research import exact_wheel


def batch(N):
    ref=sieve(N);t=perf_counter();tree=build_group_product_tree(N,8);setup=perf_counter()-t
    methods={'cycle12_cached':lambda n:grouped_factor(n,tree), 'stream_8x1':lambda n:streaming_factor(n,8,1),'stream_8x8':lambda n:streaming_factor(n,8,8)}
    out={}
    for name,fn in methods.items():
        t=perf_counter();p=c=0
        for n in range(2,N+1):
            f=fn(n);assert (f is None)==bool(ref[n]),(name,n,f)
            if f is None:p+=1
            else:assert 1<f<n and n%f==0;c+=1
        out[name]={'seconds':perf_counter()-t,'primes':p,'proper_factors':c,'errors':0,'setup_seconds':setup if name=='cycle12_cached' else 0}
        print(name,out[name],flush=True)
    return out


def trial_factor(n):
    if n%2==0:return 2
    for d in range(3,isqrt(n)+1,2):
        if n%d==0:return d
    return None


def standalone(indices=None, on_result=None):
    inputs=[999983,1000003*1000033,9999999967,999999999989,1000003**2,7*100000000003,101*9999999967,99991*1000003]
    def cached(n):return grouped_factor(n,build_group_product_tree(n,8))
    methods={'cycle12_build_and_query':cached,'cycle09_direct_wheel':lambda n:exact_wheel(n).factor,'stream_8x1':lambda n:streaming_factor(n,8,1),'stream_8x8':lambda n:streaming_factor(n,8,8),'stream_32x8':lambda n:streaming_factor(n,32,8)}
    rows=[]
    for n in (inputs if indices is None else [inputs[i] for i in indices]):
        expected=trial_factor(n);row={'n':n,'reference_least_factor':expected,'methods':{}}
        for name,fn in methods.items():
            times=[]
            for _ in range(3):
                _offsets.cache_clear();t=perf_counter();f=fn(n);times.append(perf_counter()-t)
                assert (f is None)==(expected is None) and (f is None or (1<f<n and n%f==0)),(n,name,f)
            _offsets.cache_clear();tracemalloc.start();f=fn(n);_,peak=tracemalloc.get_traced_memory();tracemalloc.stop()
            row['methods'][name]={'median_seconds':median(times),'times':times,'factor':f,'peak_traced_bytes':peak}
        rows.append(row)
        if on_result is not None:on_result(row)
        print('standalone',n,'reference',expected,{k:(round(v['median_seconds'],5),v['peak_traced_bytes']) for k,v in row['methods'].items()},flush=True)
    return rows


def rows_benchmark():
    results=[]
    for m in (1,4,8,16):
        N=999999999989;count=1000;expected=list(modular_group_row(0,m,count,N));r={'blocks':m,'count':count,'modulus':N}
        for name,fn in [('paired',modular_group_row),('differences',modular_group_row_differences)]:
            t=[]
            for _ in range(3):
                start=perf_counter();v=list(fn(0,m,count,N));t.append(perf_counter()-start);assert v==expected
            r[name+'_median_seconds']=median(t)
        results.append(r);print('rows',r,flush=True)
    return results

if __name__=='__main__':
    p=Path('data/prime_modular_products_benchmark.json');N=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 10**6
    out={'limit':N,'python':platform.python_version(),'note':'One validated full batch pass per method, cached setup separately. Standalone medians of three fresh calls include setup; memory separate tracemalloc runs; no runtime claim based on traced runs.'}
    if p.exists():out.update(json.loads(p.read_text()))
    if '--standalone' in sys.argv:
        indices=tuple(map(int,sys.argv[sys.argv.index('--standalone')+1].split(','))) if len(sys.argv)>sys.argv.index('--standalone')+1 else None
        def save(row):
            rows=out.setdefault('standalone',[]);rows[:]=[r for r in rows if r['n']!=row['n']];rows.append(row);p.write_text(json.dumps(out,indent=2)+'\n')
        standalone(indices,save)
    elif '--rows' in sys.argv:out['modular_rows']=rows_benchmark()
    else:out['batch']=batch(N)
    p.write_text(json.dumps(out,indent=2)+'\n')
