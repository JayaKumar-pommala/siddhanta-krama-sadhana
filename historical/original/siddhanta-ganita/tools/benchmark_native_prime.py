"""Cycle 19: same-process classification-only comparison; no factor search.
Build: make -C native. Run from repository root:
python -m tools.benchmark_native_prime [standalone|range|all]
"""
import ctypes as C
import json
from pathlib import Path
import platform
import statistics
import subprocess
import sys
import time
from src.prime_native_backend import NativePrimeBackend
from src.prime_classification import is_prime_bounded, shared_is_prime, odd_prime_flags


def main():
    mode=sys.argv[1] if len(sys.argv)>1 else 'all'
    backend=NativePrimeBackend()
    f=backend.derived_is_prime; mr=backend.modern_is_prime
    p=Path('data/prime_native_backend_benchmark.json')
    result=json.loads(p.read_text()) if p.exists() else {}
    gmp=C.CDLL('libgmp.so');version=C.c_char_p.in_dll(gmp,'__gmp_version').value.decode()
    result.update(scope='classification only; no factor recovery; decimal conversion, FFI, preparation included; standalone median of 3 batches; range 1 pass with sieve validation',environment={'python':platform.python_version(),'platform':platform.platform(),'gcc':subprocess.check_output(['gcc','--version'],text=True).splitlines()[0],'gmp':version},derived_exclusive_limit=str(2**64),modern_exclusive_limit='3317044064679887385961981')
    if mode in ('all','standalone'):
        inputs=[9999999967,999999999989,99999999999973,9999999999999937,999999999999999989,18446744073709551557,341550071728321,100001880003211,1000006000009,999999999999999999]
        funcs={'cycle14_python':shared_is_prime,'cycle14_c_gmp':f,'bounded_mr_python':is_prime_bounded,'bounded_mr_c_gmp':mr}
        rows=[]
        for n in inputs:
            expected=is_prime_bounded(n); timing={}
            for name,fn in funcs.items():
                if name=='cycle14_python' and n==18446744073709551557:continue
                # Equal batch count; amortize small-call overhead. No factor extraction.
                reps=1000 if 'mr' in name else (1000 if n%3==0 or n==1000006000009 else 1)
                samples=[]
                for _ in range(3):
                    t=time.perf_counter_ns()
                    for __ in range(reps):r=fn(n)
                    samples.append((time.perf_counter_ns()-t)/reps/1000)
                    assert r==expected
                timing[name]={'median_us':statistics.median(samples),'samples_us':samples,'calls_per_batch':reps}
            row={'n':str(n),'prime':expected,'timings':timing};rows.append(row)
            print(n,expected,{k:round(v['median_us'],3) for k,v in timing.items()},flush=True)
        result['standalone']=rows
        p.write_text(json.dumps(result,indent=2)+'\n')
    if mode in ('all','range'):
        limit=1_000_000;flags=odd_prime_flags(limit);range_rows={}
        for name,fn in [('cycle14_c_gmp',f),('bounded_mr_c_gmp',mr)]:
            count=0;errors=0;t=time.perf_counter()
            for n in range(2,limit+1):
                v=fn(n);expected=n==2 or (n%2==1 and bool(flags[n//2]));count+=v;errors+=v!=expected
            elapsed=time.perf_counter()-t
            assert errors==0 and count==78498
            range_rows[name]={'elapsed_s_including_validation':elapsed,'primes':count,'composites':limit-1-count,'errors':errors}
            print(name,range_rows[name],flush=True)
        result.update(range_limit=limit,range_results=range_rows)
        p.write_text(json.dumps(result,indent=2)+'\n')
    print('saved',p,flush=True)

if __name__=='__main__':main()
