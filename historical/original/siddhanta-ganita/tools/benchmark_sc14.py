"""SC-only timing and correctness comparison. Fixed proof budgets and verifier.
Usage PYTHONPATH=. python tools/benchmark_sc13.py [archive|holdout|large] [names...]
"""
import json,sys,time,platform
from pathlib import Path
from dataclasses import replace,asdict
from src.siddhanta_cakra.combined import ChartOptions,exclusion_product,_intersection,_product
from src.siddhanta_cakra.sc12_search import combined_prime
from src.siddhanta_cakra.hybrid import hybrid_prime,verify_hybrid,_support
from src.siddhanta_cakra.sc13_search import rotating_prime
from src.siddhanta_cakra.sc14_search import dynamic_prime
from src.prime_expanded_elliptic import ProjectiveBackend
from src.prime_native_backend import NativePrimeBackend
R=Path(__file__).resolve().parents[1];SC=R/'shared/dossiers/siddhanta-cakra';out=SC/'cycle-14/benchmark.json';out.parent.mkdir(exist_ok=True)
src=json.loads((SC/'cycle-11/benchmark.json').read_text());be=ProjectiveBackend();exact=NativePrimeBackend();cfg=src['limits']
opts=ChartOptions.all();base=ChartOptions()
configs={
 'sc11':{},'sc13':{},
 'dynamic':dict(mode='dynamic',options=opts,lazy_rank=True),
 'audit':dict(mode='dynamic',options=opts,lazy_rank=True,audit_hits=True),
 'light':dict(mode='dynamic',options=base),
 'light_no_pair':dict(mode='dynamic',options=base,paired_neighbors=False),
 'light_no_orientation':dict(mode='dynamic',options=base,dynamic_orientation=False),
 'stage7':dict(mode='dynamic',options=opts,lazy_rank=True,stage_size=7),
 'stage14':dict(mode='dynamic',options=opts,lazy_rank=True,stage_size=14),
 'feedback7':dict(mode='dynamic',options=opts,lazy_rank=True,stage_size=7,feedback=True),
 'feedback14':dict(mode='dynamic',options=opts,lazy_rank=True,stage_size=14,feedback=True),
 'feedback42':dict(mode='dynamic',options=opts,lazy_rank=True,stage_size=42,feedback=True),
}

def run(n,name,limits):
 _support.cache_clear();t=time.perf_counter();kw=dict(limits,backend=be,exact_backend=exact,native_search=True)
 if name=='sc11':s,c,st=hybrid_prime(n,**kw)
 elif name=='sc13':s,c,st=rotating_prime(n,**kw,options=opts,mode='active',lazy_rank=True)
 else:s,c,st=dynamic_prime(n,**kw,**configs[name])
 elapsed=time.perf_counter()-t
 if c:assert s=='prime' and verify_hybrid(c)
 return dict(status=s,seconds=elapsed,stats=st,verified=bool(c),certificate=asdict(c) if c else None)
def main():
 section=sys.argv[1];names=sys.argv[2:] or list(configs);rows=src['sample' if section.startswith('archive') else section.split('_')[0]];j=json.loads(out.read_text()) if out.exists() else dict(platform=platform.platform(),python=sys.version,limits=cfg,results={})
 result=j['results'].setdefault(section,{})
 for name in names:
  exclusion_product.cache_clear();_intersection.cache_clear();_product.cache_clear();rr=[]
  for row in rows:
   r=run(int(row['n']),name,row.get('limits',cfg));r.update(n=row['n'],digits=row['digits']);rr.append(r)
  metrics={k:sum(r['stats'].get(k,0) for r in rr) for k in rr[0]['stats']}
  result[name]=dict(proved=sum(r['status']=='prime' for r in rr),seconds=sum(r['seconds'] for r in rr),metrics=metrics,cases=rr)
  out.write_text(json.dumps(j,indent=2));print(section,name,result[name]['proved'],round(result[name]['seconds'],5),metrics,flush=True)
if __name__=='__main__':main()
