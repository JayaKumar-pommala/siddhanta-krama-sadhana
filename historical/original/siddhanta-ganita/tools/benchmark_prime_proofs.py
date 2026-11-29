"""Cycle 17 validation; optional SymPy only selects sample candidates."""
import json,platform,time,statistics,tracemalloc,random
from pathlib import Path
from math import prod
from src.prime_classification import odd_prime_flags,is_prime_bounded,classify_prime
from src.prime_proofs import segmented_prime_count,segmented_prime_flags,segmented_primes,classify_prime_extended,verify_recursive_certificate,recursive_prime_certificate,extend_certified_prime

def measure(fn,reps=3):
    times=[];out=None
    for _ in range(reps):
        t=time.perf_counter();out=fn();times.append(time.perf_counter()-t)
    return out,{'times_seconds':times,'median_seconds':statistics.median(times)}

def peak(fn):
    tracemalloc.start();fn();_,p=tracemalloc.get_traced_memory();tracemalloc.stop();return p

def summary(c):
    if c is None:return None
    f=prod(q**e for q,e,a,ch in c.factors)
    return {'n':str(c.n),'known_factor_product':str(f),'criterion':'square' if f*f>c.n else 'cubic','factors':[{'q':str(q),'exponent':e,'witness':a,'child':summary(ch)} for q,e,a,ch in c.factors]}

def main():
    out={'python':platform.python_version(),'platform':platform.platform(),'note':'Classification/count only. Separate validation outside timing. Peak traced Python allocations, not RSS. All sample proof candidates must have verified certificates; SymPy candidate selection is not a proof.'}
    ranges=[]
    for limit in (10_000_000,100_000_000):
        a=odd_prime_flags(limit);count=a.count(1)+1
        full,t1=measure(lambda:odd_prime_flags(limit).count(1)+1)
        seg,t2=measure(lambda:segmented_prime_count(2,limit,segment_odds=32768))
        for lo,flags in segmented_prime_flags(2,limit,segment_odds=32768):assert flags==a[lo//2:lo//2+len(flags)]
        assert full==seg==count
        del a
        row={'limit':limit,'primes':count,'errors':0,'full':t1,'segmented':t2,'full_peak_bytes':peak(lambda:odd_prime_flags(limit).count(1)+1),'segmented_peak_bytes':peak(lambda:segmented_prime_count(2,limit))}
        ranges.append(row);print('range',row,flush=True)
    out['ranges']=ranges
    lo=10**12;hi=lo+99999
    actual,t=measure(lambda:list(segmented_primes(lo,hi,segment_odds=32768)))
    expected,t2=measure(lambda:[n for n in range(lo,hi+1) if is_prime_bounded(n)])
    assert actual==expected
    out['high_interval']={'start':lo,'stop':hi,'primes':len(actual),'errors':0,'segmented':t,'bounded_mr':t2,'first_prime':actual[0],'last_prime':actual[-1]}
    print('high interval',out['high_interval'],flush=True)
    rows=[]
    for n in (337,10**25-123,10**30-11,10**40-17,10**60-161):
        old,ot=measure(lambda:classify_prime(n),3)
        (status,method,cert),nt=measure(lambda:classify_prime_extended(n),3)
        if cert:assert verify_recursive_certificate(cert)
        vt=measure(lambda:verify_recursive_certificate(cert),10)[1] if cert else None
        row={'n':str(n),'old_status':old.status,'old':ot,'status':status,'method':method,'new':nt,'verified':bool(cert and verify_recursive_certificate(cert)),'verification':vt,'certificate':summary(cert)}
        rows.append(row);print('proof',n,old.status,status,nt['median_seconds'],flush=True)
    out['proofs']=rows
    try:import sympy as sp
    except ImportError:sp=None
    if sp:
        rng=random.Random(1717);rows=[]
        for digits in (40,60,80):
            for _ in range(6):
                n=int(sp.nextprime(rng.randrange(10**(digits-1),10**digits)))
                (status,method,cert),t=measure(lambda:classify_prime_extended(n,rho_steps=100000),1)
                if cert:assert verify_recursive_certificate(cert)
                rows.append({'digits':digits,'n':str(n),'status':status,'seconds':t['median_seconds'],'certificate':summary(cert)})
            print('sample',digits,[r['status'] for r in rows if r['digits']==digits],flush=True)
        out['sample_candidates']=rows
    c=recursive_prime_certificate(10**40-17);rows=[]
    assert c and verify_recursive_certificate(c)
    for digits in (60,100,180):
        c,t=measure(lambda:extend_certified_prime(c,digits),3)
        assert c and verify_recursive_certificate(c)
        rows.append({'digits':digits,'n':str(c.n),'timing':t,'verification':measure(lambda:verify_recursive_certificate(c),10)[1],'certificate':summary(c)})
    out['structured_generation']=rows
    Path('data/prime_proofs_benchmark.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
