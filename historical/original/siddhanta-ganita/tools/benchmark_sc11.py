"""SC11 same-input controls, all proof search times include final validation as supplied by APIs."""
import json,time,statistics,ctypes as C,platform,sys
from pathlib import Path
from dataclasses import asdict
from src.siddhanta_cakra.search import chart_certificate
from src.siddhanta_cakra.hybrid import hybrid_prime,verify_hybrid,_support
from src.prime_expanded_elliptic import ProjectiveBackend,expanded_cm_certificate,verify_elliptic_certificate
from src.prime_native_backend import NativePrimeBackend
from src.prime_classification import EXACT_LIMIT,odd_prime_flags
R=Path(__file__).resolve().parents[1];SC=R/'shared/dossiers/siddhanta-cakra';out=SC/'cycle-11/benchmark.json'
backend=ProjectiveBackend();exact=NativePrimeBackend();cfg=dict(trial_limit=100000,max_nodes=128,max_depth=40,point_limit=12,backend=backend,rho_evaluations=1000000,rho_per_order=100000)
source=json.loads((SC/'data/benchmark.json').read_text());ns=[int(r['n']) for r in source['sample']];

def run_one(n,name,limits=None):
    params=cfg if limits is None else dict(limits,backend=backend)
    # Fresh preparation for each complete proof, not a cached prior certificate.
    _support.cache_clear()
    t=time.perf_counter()
    if name in ('sg23','sc09'):
        c,stats=(expanded_cm_certificate if name=='sg23' else chart_certificate)(n,**params);s='prime' if c else 'inconclusive'
        elapsed=time.perf_counter()-t
        if c:assert verify_elliptic_certificate(c)
    else:
        s,c,stats=hybrid_prime(n,**params,exact_backend=exact,neighbor=name!='sc11_elliptic_only',lookahead=name=='sc11',native_search=name=='sc11_native')
        elapsed=time.perf_counter()-t
        if c:assert verify_hybrid(c)
    t=time.perf_counter();ok=(verify_elliptic_certificate(c) if name in ('sg23','sc09') else verify_hybrid(c)) if c else None;verification=time.perf_counter()-t
    return dict(status=s,seconds=elapsed,verified=ok,verification_seconds=verification if c else None,stats=stats,certificate=asdict(c) if c else None)

def main():
    out.parent.mkdir(exist_ok=True);result=dict(platform=platform.platform(),python=sys.version,limits={k:v for k,v in cfg.items() if k!='backend'},sample=[],large=[],bounded={})
    methods=['sg23','sc09','sc11_elliptic_only','sc11_no_lookahead','sc11','sc11_native']
    for i,n in enumerate(ns):
        row=dict(n=str(n),digits=len(str(n)))
        for name in methods[i%len(methods):]+methods[:i%len(methods)]:row[name]=run_one(n,name)
        result['sample'].append(row);print(i+1,row['digits'],[(m,row[m]['status'],round(row[m]['seconds'],3)) for m in methods],flush=True);out.write_text(json.dumps(result,indent=2))
    result['summary']={m:{'proved':sum(r[m]['status']=='prime' for r in result['sample']),'seconds':sum(r[m]['seconds'] for r in result['sample']),'nodes':sum(r[m]['stats']['nodes'] for r in result['sample']),'rho_evaluations':sum(r[m]['stats']['rho_evaluations'] for r in result['sample'])} for m in methods}
    for n in [10**100+267,int(source['larger_200']['n'])]:
        row=dict(n=str(n),digits=len(str(n)))
        for m in ('sc09','sc11_no_lookahead','sc11_native'):row[m]=run_one(n,m,source['larger_200']['limits'] if n==int(source['larger_200']['n']) else None)
        result['large'].append(row);print('large',row['digits'],[(m,row[m]['status'],round(row[m]['seconds'],3)) for m in ('sc09','sc11_no_lookahead','sc11_native')],flush=True);out.write_text(json.dumps(result,indent=2))
    # Exact bounded classification vs same backend, with comparable Python calls.
    ns2=[9999999967,999999999989,99999999999973,9999999999999937,999999999999999989,10**20-83]
    for n in ns2:
        assert n<EXACT_LIMIT
        rr={}
        for name,fn in [('gmp_exact',exact.modern_is_prime),('sc11_dispatch',lambda n:hybrid_prime(n,exact_backend=exact)[0]=='prime')]:
            times=[]
            for _ in range(5):
                t=time.perf_counter_ns()
                for k in range(1000):a=fn(n)
                times.append((time.perf_counter_ns()-t)/1000/1000)
            assert a==exact.modern_is_prime(n);rr[name]=statistics.median(times)
        result['bounded'][str(n)]=rr
    flags=odd_prime_flags(100000);errors=0
    for n in range(2,100001):
        s,c,_=hybrid_prime(n,exact_backend=exact);expected=n==2 or bool(n%2 and flags[n//2]);errors+=((s=='prime')!=expected)
    result['bounded_scan']={'count':99999,'errors':errors};assert not errors
    out.write_text(json.dumps(result,indent=2));print(result['summary'],flush=True)
if __name__=='__main__':main()
