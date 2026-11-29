"""Reproduce SC11 repeat, holdout and special-form comparisons after main benchmark."""
from tools.benchmark_sc11 import *
from random import Random
from sympy import nextprime
from src.prime_classification import mersenne_is_prime

def main():
    j=json.loads(out.read_text())
    for i,r in enumerate(j['sample']):
        for m,tag in [('sc11_native','sc11_native'),('sc09','sc09_repeat'),('sc11_no_lookahead','sc11_no_lookahead_repeat')]:
            r[tag]=run_one(int(r['n']),m)
        out.write_text(json.dumps(j,indent=2))
    for m in ('sc11_native','sc09_repeat','sc11_no_lookahead_repeat'):
        j['summary'][m]={'proved':sum(r[m]['status']=='prime' for r in j['sample']),'seconds':sum(r[m]['seconds'] for r in j['sample']),'nodes':sum(r[m]['stats']['nodes'] for r in j['sample']),'rho_evaluations':sum(r[m]['stats']['rho_evaluations'] for r in j['sample'])}
    rng=Random(112026);j['holdout']=[]
    for digits in (40,60,80):
        for i in range(2):
            n=int(nextprime(rng.randrange(10**(digits-1),10**digits-10000)));r=dict(n=str(n),digits=digits)
            for m in (('sc09','sc11_native') if i%2==0 else ('sc11_native','sc09')):r[m]=run_one(n,m)
            j['holdout'].append(r);out.write_text(json.dumps(j,indent=2))
    j['special']=[]
    for p in (127,521,1279,4423):
        n=(1<<p)-1;times=[];direct=[]
        for _ in range(3):
            t=time.perf_counter();s,c,_=hybrid_prime(n,backend=backend,exact_backend=exact,native_search=True);times.append(time.perf_counter()-t);assert s=='prime' and verify_hybrid(c)
            t=time.perf_counter();assert mersenne_is_prime(p);direct.append(time.perf_counter()-t)
        j['special'].append({'exponent':p,'digits':len(str(n)),'hybrid_seconds':statistics.median(times),'direct_ll_seconds':statistics.median(direct),'certificate':asdict(c)})
    out.write_text(json.dumps(j,indent=2))
if __name__=='__main__':main()
