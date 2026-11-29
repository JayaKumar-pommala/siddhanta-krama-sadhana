"""Cycle 21 equal-rho-evaluation-budget comparison, with verified certificates."""
import json,platform,statistics,random
from pathlib import Path
from time import perf_counter
from dataclasses import asdict
from src.prime_trace_certificates import *
from src.prime_dual_certificates import quadratic_power
from src.prime_classification import odd_prime_flags
from tools.verify_dual_certificates import dual
ROOT=Path(__file__).resolve().parents[1]
def median_time(fn,loops=10):
    times=[]
    for _ in range(7):
        start=perf_counter()
        for i in range(loops):fn()
        times.append((perf_counter()-start)/loops)
    return statistics.median(times)
def check(c,g):
    if isinstance(c,DualCertificate):return verify_dual_certificate(c) and verify_trace_certificate(c,plus_check=g.plus_order)
    return verify_recursive_certificate(c)
def main():
    g=NativeTraceBackend();old=json.loads((ROOT/'data/prime_dual_certificates_benchmark.json').read_text());rows=[];verify=[]
    for r in old['sample']:
        n=int(r['n']);row={'n':str(n),'digits':r['digits'],'cycle20_proved':r['dual_proved'],'methods':{}}
        for name,dualflag,batched in [('single_floyd',False,False),('dual_floyd',True,False),('single_brent',False,True),('dual_brent',True,True)]:
            t=perf_counter();c,stats=shared_budget_certificate(n,dual=dualflag,batched=batched,plus_check=g.plus_order);elapsed=perf_counter()-t
            if c:assert c.n==n and check(c,g)
            row['methods'][name]=dict(proved=bool(c),seconds=elapsed,**stats,kind=type(c).__name__ if c else None,certificate=asdict(c) if c else None)
        rows.append(row)
        print(r['digits'],[(name,m['proved'],round(m['seconds'],3),m['rho_evaluations']) for name,m in row['methods'].items()],flush=True)
        if r['certificate']:
            c=dual(r['certificate']);assert check(c,g) and verify_trace_certificate(c)
            verify.append(dict(n=str(n),digits=r['digits'],pair_seconds=median_time(lambda:verify_dual_certificate(c)),trace_seconds=median_time(lambda:verify_trace_certificate(c)),gmp_seconds=median_time(lambda:verify_trace_certificate(c,plus_check=g.plus_order))))
    n=int(old['prior_unresolved_60_digit']['n']);t=perf_counter();c,stats=shared_budget_certificate(n,plus_check=g.plus_order);unresolved=dict(n=str(n),proved=bool(c),seconds=perf_counter()-t,**stats,certificate=asdict(c) if c else None)
    if c:assert check(c,g)
    rng=random.Random(21);micro=[]
    for bits in (64,128,256,512,1024):
        n=(1<<bits)-1
        for D in range(2,100):
            den=(4-D)%n
            if gcd(D,n)==1 and gcd(den,n)==1:break
        x=(4+D)*pow(den,-1,n)%n;y=4*pow(den,-1,n)%n;e=rng.getrandbits(bits)|(1<<(bits-1));t=2*x
        a,b=quadratic_power((x,y),e,D,n);assert 2*a%n==quadratic_trace(t,e,n)==g.trace(t,e,n)==g.pair_trace(x,y,D,e,n)
        micro.append(dict(bits=bits,pair_seconds=median_time(lambda:quadratic_power((x,y),e,D,n),20),trace_seconds=median_time(lambda:quadratic_trace(t,e,n),20),gmp_seconds=median_time(lambda:g.trace(t,e,n),20),gmp_pair_seconds=median_time(lambda:g.pair_trace(x,y,D,e,n),20)))
    flags=odd_prime_flags(10000);nprime=0;missing=0;start=perf_counter()
    for n in range(3,10001,2):
        c,stats=shared_budget_certificate(n,rho_evaluations=3000,trial_limit=100,plus_check=g.plus_order)
        if c:assert flags[n//2] and check(c,g);nprime+=1
        elif flags[n//2]:missing+=1
    result=dict(platform=platform.platform(),python=platform.python_version(),budget=dict(rho_evaluations_global=300000,trial_limit_per_node=10000,child_depth=16,dual_minus_initial_cap=150000,remaining_budget_for_plus=True,max_residue_checks=64,witness_limit=64),sample=rows,archived_verification=verify,trace_microbenchmark=micro,prior_unresolved_60_digit=unresolved,small_scan=dict(odd_inputs=4999,proved=nprime,inconclusive_primes=missing,false_prime_certificates=0,seconds=perf_counter()-start))
    (ROOT/'data/prime_trace_certificates_benchmark.json').write_text(json.dumps(result,indent=2)+'\n')
    print('summary',[(key,sum(r['methods'][key]['proved'] for r in rows)) for key in rows[0]['methods']],flush=True);print('small',result['small_scan'],flush=True)
if __name__=='__main__':main()
