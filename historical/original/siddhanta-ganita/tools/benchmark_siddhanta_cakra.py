"""SC-01..10 reproducible checks and same-input, same-budget SG23 control."""
import csv,json,time,statistics,sys
from pathlib import Path
from collections import defaultdict
from math import gcd,prod
from dataclasses import asdict
from src.siddhanta_cakra.operations import *
from src.siddhanta_cakra import chart_certificate
from src.prime_expanded_elliptic import ProjectiveBackend,expanded_cm_certificate,verify_elliptic_certificate
from src.prime_classification import primes_through
ROOT=Path(__file__).resolve().parents[1];SC=ROOT/'shared/dossiers/siddhanta-cakra'
def prep():
    rows=list(csv.DictReader((SC/'evidence/curve_order_chart.csv').open()))
    entries=[Entry(int(r['n']),int(r['order']),int(r['D'])) for r in rows]
    expected={(int(r['n']),int(r['order'])):int(r['residual']) for r in rows}
    ix=index_entries(entries);by=defaultdict(list);bykey=defaultdict(list)
    for n,m in ix:by[n].append(m)
    for e in entries:bykey[e.n,e.order].append(e)
    ps=tuple(primes_through(100000));P=prod(ps);blocks=[prod(ps[i:i+128]) for i in range(0,len(ps),128)]
    assert all(e.valid_norm() for e in entries)
    checks=excluded=0
    for e in entries:
        for p in ps[:128]:
            h1,h2=diagonal_hits(e.n,e.trace,p)
            assert h1==(e.order%p==0) and h2==((e.n+1+e.trace)%p==0)
            if p>2 and (e.n-1)%p and e.D%p and pow(e.D%p,(p-1)//2,p)==p-1:
                assert not h1 and not h2;excluded+=1
            checks+=1
    t=time.perf_counter();exceptions={n:gcd(n-1,P) for n in by};masks={k:intersection_support(v,ps,exceptions[k[0]]) for k,v in bykey.items()};maskprep=time.perf_counter()-t
    assert {k:strip_support(k[1],s) for k,s in masks.items()}==expected
    single={k:intersection_support(v[:1],ps,exceptions[k[0]]) for k,v in bykey.items()}
    smaller=sum(masks[k].bit_length()<single[k].bit_length() for k in masks)
    def straight():return {(n,m):grouped_strip([(m,)],blocks)[m] for n,m in ix}
    def paired():return {(n,m):r for n,orders in by.items() for m,r in grouped_strip(pair_groups(orders,n),blocks).items()}
    def shared():return {(n,m):r for n,orders in by.items() for m,r in tree_strip(orders,P).items()}
    def maskquery():return {k:strip_support(k[1],s) for k,s in masks.items()}
    ts={}
    for name,fn in [('straight',straight),('paired',paired),('shared_remainder',shared),('intersection_mask',maskquery)]:
        a=[]
        for i in range(3):
            t=time.perf_counter();out=fn();a.append(time.perf_counter()-t);assert out==expected
        ts[name]={'seconds':a,'median':statistics.median(a)}
    tile_checks=0
    for side in (9,10):
        for p in (7,11,13,31,101):
            for a in range(p):
                for b in range(p):
                    A=tile_coordinate(a,b,side);assert untile(A,side)==(a,b)
                    assert (a==b,b==(-a)%p)==diagonal_hits(a-1,b,p);tile_checks+=1
    result={'dataset':{'entries':len(entries),'unique_orders':len(ix),'parents':len(by),'opposite_pairs':sum(len(pair_groups(orders,n)) for n,orders in by.items()),'primes':len(ps)},'checks':{'diagonals':checks,'exclusions':excluded,'intersection_residuals':len(expected),'smaller_mask_count':smaller,'tiles':tile_checks},'preparation':ts,'mask_setup_seconds':maskprep,'sample':[]}
    print(json.dumps(result,indent=2),flush=True);return result

def run():
    result=prep();sg=json.loads((SC/'evidence/sg23_benchmark.json').read_text());ns=[int(r['n']) for r in sg['sample']];backend=ProjectiveBackend()
    cfg=dict(trial_limit=100000,max_nodes=128,max_depth=40,point_limit=12,backend=backend,rho_evaluations=1000000,rho_per_order=100000)
    result['limits']={k:v for k,v in cfg.items() if k!='backend'}
    variants=[('sg23',expanded_cm_certificate,{}),('sc09',chart_certificate,{}),('sc08_radial',chart_certificate,{'rank':'radial','retry_pending':True})]
    for i,n in enumerate(ns):
        row={'n':str(n),'digits':len(str(n))}
        # Alternate order deterministically to reduce simple execution-order bias.
        for name,fn,kw in variants[i%3:]+variants[:i%3]:
            t=time.perf_counter();c,stats=fn(n,**cfg,**kw);elapsed=time.perf_counter()-t
            if c:assert verify_elliptic_certificate(c)
            row[name]={'seconds':elapsed,'proved':bool(c),'stats':stats,'certificate':asdict(c) if c else None}
        result['sample'].append(row)
        print(i+1,len(str(n)),[(k,row[k]['proved'],round(row[k]['seconds'],4)) for k,_,_ in variants],flush=True)
        (SC/'data/benchmark.json').write_text(json.dumps(result,indent=2)+'\n')
    result['summary']={k:{'proved':sum(r[k]['proved'] for r in result['sample']),'seconds':sum(r[k]['seconds'] for r in result['sample']),'nodes':sum(r[k]['stats']['nodes'] for r in result['sample']),'rho_evaluations':sum(r[k]['stats']['rho_evaluations'] for r in result['sample'])} for k,_,_ in variants}
    n=10**100+267;result['external_example']={'n':str(n)}
    for name,fn,kw in variants:
        t=time.perf_counter();c,stats=fn(n,**cfg,**kw);elapsed=time.perf_counter()-t
        if c:assert verify_elliptic_certificate(c)
        result['external_example'][name]={'seconds':elapsed,'proved':bool(c),'stats':stats,'certificate':asdict(c) if c else None}
        print('101 digits',name,bool(c),round(elapsed,4),flush=True)
    (SC/'data/benchmark.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result['summary'],indent=2),flush=True)
if __name__=='__main__':run()
