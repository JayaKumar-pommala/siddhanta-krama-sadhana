"""Experiments derived from native operations, not historical prime algorithms.
Run with PYTHONPATH pointing at the cycle09 repository. Sieve is validation only.
"""
from src.kuttaka import mutual_divisor as gcd
from src.roots import square_root
from src.prime_research import prime_product_index
from time import perf_counter
import json,platform
N=1_000_000; B=square_root(N).root
ref=bytearray(b'\1')*(N+1);ref[:2]=b'\0\0'
for d in range(2,B+1):
    if ref[d]:ref[d*d::d]=b'\0'*((N-d*d)//d+1)
def prepare(mode):
    t=perf_counter()
    if mode=='prime':p=prime_product_index(N)
    else:
        p=[1,1];v=1
        for k in range(2,B+1):
            if mode=='all' or k in (2,3,5) or (k%2 and k%3 and k%5):v*=k
            p.append(v)
        p=tuple(p)
    return p,perf_counter()-t

def factor_at_bound(n,p,k):
    g=gcd(n,p[k]);
    if g==1:return None
    if g<n:return g
    lo,hi=1,k
    while hi-lo>1:
        mid=(lo+hi)//2
        if gcd(n,p[mid])>1:hi=mid
        else:lo=mid
    return gcd(n,p[hi])

def run(p,recover):
    t=perf_counter();pr=fc=whole=0;k=1
    for n in range(2,N+1):
        if (k+1)**2<=n:k+=1
        f=factor_at_bound(n,p,k) if recover else gcd(n,p[k])
        isp=(f is None) if recover else f==1
        assert isp==bool(ref[n]),(n,f)
        pr+=isp
        if not isp:
            assert 1<f<=n and n%f==0,(n,f)
            if f<n:fc+=1
            else:whole+=1
    assert not recover or whole==0
    return dict(seconds=perf_counter()-t,primes=pr,proper_factors=fc,whole=whole,errors=0)

out={'limit':N,'python':platform.python_version(),'methods':{}}
for mode in ('prime','all','wheel'):
    p,prep=prepare(mode)
    row={'preparation_seconds':prep,'last_product_bits':p[-1].bit_length(),'unique_integer_payload_bytes':sum((x.bit_length()+7)//8 for x in set(p))}
    for recover in (False,True):
        row['recovery' if recover else 'classification']=run(p,recover)
    out['methods'][mode]=row;print(mode,row,flush=True)

# LIL 112 recurrence: compute coefficients incrementally, check divisibility.
t=perf_counter();hits=0;prime=0;checks=0
for n in range(2,10001):
    c=1;found=None
    for k in range(1,square_root(n).root+1):
        c=c*(n-k+1)//k;checks+=1
        if c%n:found=k;break
    assert (found is None)==bool(ref[n]),(n,found)
    if found is not None:
        assert n%found==0 and ref[found]
        hits+=1
    else:prime+=1
out['selection']={'limit':10000,'primes':prime,'composites':hits,'checks':checks,'seconds':perf_counter()-t,'errors':0}
print('selection',out['selection'],flush=True)
SQUARES64={i*i%64 for i in range(64)}
def near_square_factor(n,limit=1000):
    if n%2==0:return (2,n//2),0,0
    r=square_root(n);a=r.root+bool(r.remainder);delta=a*a-n;checks=0
    for i in range(limit):
        if delta%64 in SQUARES64:
            checks+=1;b=square_root(delta)
            if b.remainder==0:
                x,y=a-b.root,a+b.root
                if x>1:return (x,y),i+1,checks
                return None,i+1,checks
        delta+=2*a+1;a+=1
    return None,limit,checks
examples=[341,2047,999983,99991*100003,1000003*1000033,3*1000003,1009*9901,1009**2]
rows=[]
for n in examples:
    factor,steps,roots=near_square_factor(n)
    assert factor is None or (1<factor[0]<n and factor[0]*factor[1]==n)
    rows.append({'n':n,'factor':factor,'candidate_steps':steps,'root_extractions':roots})
out['square_difference_examples']=rows
print('square difference',rows,flush=True)
# Sample all odd composites <=100k, cap 8 candidate positions.
t=perf_counter();hit=miss=roots=0
for n in range(3,100001,2):
    if ref[n]:continue
    f,steps,rc=near_square_factor(n,8);roots+=rc
    if f is None:miss+=1
    else:assert 1<f[0]<n and f[0]*f[1]==n;hit+=1
out['square_difference_cap8']={'limit':100000,'odd_composites':hit+miss,'factors_recovered':hit,'inconclusive':miss,'root_extractions':roots,'seconds':perf_counter()-t}
print('cap8',out['square_difference_cap8'],flush=True)
# Results are written after the final experiment below.

# Exploratory वर्गप्रकृति test; existing exact_wheel is reference only.
from src.chakravala import chakravala
from src.prime_research import exact_wheel
from math import comb
from pathlib import Path
start=perf_counter(); total=hit=trivial=failed=0; examples=[]; prime_checked=0
for n in range(3,2001,2):
    if square_root(n).remainder==0:continue
    composite=not exact_wheel(n).prime
    if composite:total+=1
    else:prime_checked+=1
    try:
        r=chakravala(n,max_steps=100); x=r.solution.x; y=r.solution.y
        assert x*x-n*y*y==1
    except (ValueError,RuntimeError,ArithmeticError):
        if composite:failed+=1
        continue
    f=next((g for z in (x-1,x+1) if z>0 and 1<(g:=gcd(z,n))<n),None)
    if f is not None:
        assert composite and n%f==0
        hit+=1
        if len(examples)<8:examples.append(dict(n=n,x=x,y=y,factor=f,steps=len(r.multipliers)))
    elif composite:trivial+=1
out['chakravala']={'limit':2000,'odd_nonsquare_composites':total,'proper_factor_hits':hit,'trivial':trivial,'failed':failed,'prime_inputs':prime_checked,'seconds':perf_counter()-start,'examples':examples}
out['selection']['examples']=[{'n':n,'k':k,'remainder':comb(n,k)%n} for n,k in [(9,3),(341,11),(2047,23)]]
Path(__file__).with_name('formula_review_results.json').write_text(json.dumps(out,indent=2)+'\n')
