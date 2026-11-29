"""Cycle 15 exact factor benchmarks and separate modern classification control.
No modern prime oracle enters src. 64-bit deterministic MR uses published
witness set: https://cp-algorithms.com/algebra/primality_tests.html .
Standalone times include construction, exclude validation; batch times
include verifying each returned factor against an independent sieve.
"""
import json,sys,platform
from pathlib import Path
from time import perf_counter
from statistics import median
from src.prime_combined_resultant import aggregate_shared_factor,resultant_factor
from src.prime_multipoint_products import shared_factor
from tools.benchmark_prime_constructions import sieve
OUT=Path('data/prime_combined_resultant_benchmark.json')
METHODS={'cycle14_shared':shared_factor,'cycle15_aggregate':aggregate_shared_factor,'cycle15_resultant':resultant_factor}
def mr64(n):
    """Modern comparison only: exact classification for 2 <= n < 2**64."""
    if not 2<=n<2**64:raise ValueError('outside 64-bit comparison range')
    if n%2==0:return n==2
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        a%=n
        if a==0:continue
        x=pow(a,d,n)
        if x==1 or x==n-1:continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True

def load():
    return json.loads(OUT.read_text()) if OUT.exists() else {'python':platform.python_version(),'notes':'Standalone medians of three fresh calls include construction, exclude verification. Modern MR64 classifies only, not factor recovery. Batch loop timings include independent sieve classification and divisor verification.'}
def save(d):OUT.write_text(json.dumps(d,indent=2)+'\n')
def check(n,f,p):
    assert (f is None)==p,(n,f,p)
    if f is not None:assert 1<f<n and n%f==0,(n,f)
def batch(limit,names):
    data=load();ref=sieve(limit)
    if limit==100000:assert all(mr64(n)==bool(ref[n]) for n in range(2,limit+1))
    for name in names:
        p=c=0;t=perf_counter();fn=METHODS[name]
        for n in range(2,limit+1):
            f=fn(n);check(n,f,bool(ref[n]));p+=f is None;c+=f is not None
        row={'seconds':perf_counter()-t,'primes':p,'proper_factors':c,'errors':0}
        data.setdefault('batch',{}).setdefault(str(limit),{})[name]=row;save(data);print(limit,name,row,flush=True)
def standalone(inputs,names):
    data=load()
    for n in inputs:
        p=mr64(n);times={name:[] for name in names};factors={};mr=[]
        for i in range(3):
            for name in names[i%len(names):]+names[:i%len(names)]:
                t=perf_counter();f=METHODS[name](n);elapsed=perf_counter()-t;check(n,f,p);times[name].append(elapsed);factors[name]=f
            t=perf_counter()
            for _ in range(1000):res=mr64(n)
            mr.append((perf_counter()-t)/1000);assert res==p
        row={'n':n,'prime':p,'methods':{name:{'seconds':times[name],'median_seconds':median(times[name]),'factor':factors[name]} for name in names},'modern_mr64_classification_only':{'seconds_per_call':mr,'median_seconds':median(mr)}}
        rows=data.setdefault('standalone',[]);rows[:]=[r for r in rows if r['n']!=n];rows.append(row);save(data)
        print(n,p,{k:round(v['median_seconds'],7) for k,v in row['methods'].items()},'MR64',round(median(mr),8),flush=True)
if __name__=='__main__':
    if sys.argv[1]=='batch':batch(int(sys.argv[2]),sys.argv[3:] or list(METHODS))
    elif sys.argv[1]=='standalone':standalone([999983,9999999967,999999999989,99999999999973,9999999999999937,1000003*1000033,7*14285714285719],list(METHODS))
    elif sys.argv[1]=='large':
        n=10**18-1
        while not mr64(n):n-=2
        standalone([n],['cycle14_shared','cycle15_aggregate'])
