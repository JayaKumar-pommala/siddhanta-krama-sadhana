"""Repeat SG23 and SC09, isolate paired control; bounded 200-digit case."""
import json,time
from pathlib import Path
from dataclasses import asdict
from src.siddhanta_cakra import chart_certificate
from src.prime_expanded_elliptic import expanded_cm_certificate,ProjectiveBackend,verify_elliptic_certificate
ROOT=Path(__file__).resolve().parents[1];SC=ROOT/'shared/dossiers/siddhanta-cakra';p=SC/'data/benchmark.json'
def measured(fn,n,cfg,kw):
    t=time.perf_counter();c,s=fn(n,**cfg,**kw);dt=time.perf_counter()-t
    if c:assert verify_elliptic_certificate(c)
    return {'proved':bool(c),'seconds':dt,'stats':s,'certificate':asdict(c) if c else None}
def main():
    j=json.loads(p.read_text());backend=ProjectiveBackend();cfg=dict(j['limits'],backend=backend)
    variants=[('paired_control',chart_certificate,{'preparation':'paired'}),('sg23_repeat',expanded_cm_certificate,{}),('sc09_repeat',chart_certificate,{})]
    for r in j['sample']:
        for name,fn,kw in variants:r[name]=measured(fn,int(r['n']),cfg,kw)
    for k,_,_ in variants:j['summary'][k]={'proved':sum(r[k]['proved'] for r in j['sample']),'seconds':sum(r[k]['seconds'] for r in j['sample']),'nodes':sum(r[k]['stats']['nodes'] for r in j['sample']),'rho_evaluations':sum(r[k]['stats']['rho_evaluations'] for r in j['sample'])}
    old=json.loads((SC/'evidence/sg23_benchmark.json').read_text());n=int(next(r['n'] for r in old['larger'] if r['digits']==200));cfg2=dict(trial_limit=10000,max_nodes=24,max_depth=40,point_limit=12,backend=backend,rho_evaluations=0,rho_per_order=100000)
    j['larger_200']={'n':str(n),'limits':{k:v for k,v in cfg2.items() if k!='backend'}}
    for name,fn in [('sg23',expanded_cm_certificate),('sc09',chart_certificate)]:j['larger_200'][name]=measured(fn,n,cfg2,{})
    p.write_text(json.dumps(j,indent=2)+'\n');print(json.dumps(j['summary'],indent=2))
if __name__=='__main__':main()
