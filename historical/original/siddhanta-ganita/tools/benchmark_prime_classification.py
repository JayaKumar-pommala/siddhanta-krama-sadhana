"""Primality-only benchmark; validation outside timed intervals; no factor checks."""
import json, platform, random, sys, tracemalloc
from dataclasses import asdict
from pathlib import Path
from statistics import median
from time import perf_counter
from math import gcd
from src.prime_classification import *
from src.prime_group_products import build_group_product_tree
from tools.benchmark_prime_combined_resultant import mr64
from tools.benchmark_prime_constructions import sieve
from src.prime_multipoint_products import shared_factor
OUT=Path('data/prime_classification_benchmark.json')
def timed(fn,reps=3):
    times=[];result=None
    for _ in range(reps):
        t=perf_counter();result=fn();times.append(perf_counter()-t)
    return result,dict(times_seconds=times,median_seconds=median(times))

def batch(limit):
    ref=sieve(limit); expected=bytes(ref[2:]); tree,prep=timed(lambda:build_group_product_tree(limit,8)); root=tree.levels[-1][0]
    small=sieve(tree.bound)
    def tree_prime(n):
        if n<=tree.bound:return bool(small[n])
        if n%2==0 or n%3==0 or n%5==0:return False
        return gcd(n,root)==1
    def odd_sieve_full():
        f=odd_prime_flags(limit);a=bytearray(limit+1);a[1::2]=f;a[2]=1;return bytes(a[2:])
    methods={'odd_sieve_classification':odd_sieve_full,'cycle12_root_gcd_classification':lambda:bytes(map(tree_prime,range(2,limit+1))),'bounded_MR_classification':lambda:bytes(map(is_prime_bounded,range(2,limit+1))),'previous_MR64_classification':lambda:bytes(map(mr64,range(2,limit+1)))}
    if limit>1000000:methods.pop('previous_MR64_classification')
    rows={}
    for name,fn in methods.items():
        reps=1 if limit>1000000 and name!='odd_sieve_classification' else 3
        a,t=timed(fn,reps);assert a==expected;rows[name]={**t,'primes':sum(a),'errors':0,'output_bytes':len(a),'single_pass':reps==1};print(limit,name,t['median_seconds'],flush=True)
    return {'limit':limit,'tree_setup':prep,'methods':rows}

def standalone():
    import sympy
    rows=[]
    for k in (10,12,14,16,18,20,22,24,25,30,40,60):
        n=int(sympy.prevprime(10**k));r,t=timed(lambda:classify_prime(n),30 if k<25 else 7)
        row={'exponent':k,'n':n,'decision':asdict(r),'seconds':t,'sympy_reference':bool(sympy.isprime(n)),'reference_note':'SymPy isprime above 64 bits is not used as a proof.'}
        if k<=18:
            res,old=timed(lambda:shared_is_prime(n));assert res;row['cycle14_classification_only']=old
        if k<=18:
            res,mr=timed(lambda:mr64(n),30);assert res;row['previous_mr64']=mr
        if r.certificate:assert verify_pocklington(r.certificate)
        print('standalone',k,r.status,r.method,t['median_seconds'],flush=True);rows.append(row)
    return rows

def random_check():
    import sympy
    r=random.Random(20261127);counts={}
    for bits in (32,64,67,79,81):
        nums=[r.randrange(2**(bits-1),min(2**bits,EXACT_LIMIT)) for _ in range(1000)]
        # Also include 50 actual primes, which are rare in uniform samples.
        nums += [int(sympy.nextprime(r.randrange(2**(bits-1),min(2**bits,EXACT_LIMIT)-10000))) for _ in range(50)]
        expected=[bool(sympy.isprime(n)) for n in nums];actual,t=timed(lambda:[is_prime_bounded(n) for n in nums]);assert actual==expected;counts[str(bits)]={'cases':len(nums),'primes':sum(actual),'errors':0,'timing':t}
    return counts

def main():
    data={'python':platform.python_version(),'platform':platform.platform(),'note':'Times exclude independent validation. Batch output is byte flags of every integer 2..limit, not factors. Tree setup separately timed; small lookup preparation not separately measured. Standalone includes proof preparation. SymPy is optional benchmark-only dependency.'}
    data['batch_1m']=batch(1000000);OUT.write_text(json.dumps(data,indent=2)+'\n')
    data['batch_10m']=batch(10000000);OUT.write_text(json.dumps(data,indent=2)+'\n')
    data['standalone']=standalone();OUT.write_text(json.dumps(data,indent=2)+'\n')
    data['random']=random_check();data['mersenne']=[]
    for p in (127,521,1279,2203,4423):
        ok,t=timed(lambda:mersenne_is_prime(p));assert ok;data['mersenne'].append({'exponent':p,'prime':ok,'decimal_digits':len(str((1<<p)-1)),'timing':t})
    data['memory']={}
    for name,fn in [('odd_sieve_10m_flags',lambda:odd_prime_flags(10**7)),('bounded_MR_near_1e20',lambda:is_prime_bounded(99999999999999999989)),('pocklington_near_1e30',lambda:classify_prime(999999999999999999999999999989)),('cycle14_near_1e12',lambda:shared_is_prime(999999999989))]:
        tracemalloc.start();out=fn();_,peak=tracemalloc.get_traced_memory();tracemalloc.stop();data['memory'][name]=peak
    OUT.write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
