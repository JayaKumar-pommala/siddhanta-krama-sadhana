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
from src.prime_expanded_elliptic import ProjectiveBackend
from src.prime_native_backend import NativePrimeBackend
R=Path(__file__).resolve().parents[1];SC=R/'shared/dossiers/siddhanta-cakra';out=SC/'cycle-13/benchmark.json';out.parent.mkdir(exist_ok=True)
src=json.loads((SC/'cycle-11/benchmark.json').read_text());be=ProjectiveBackend();exact=NativePrimeBackend();cfg=src['limits']
opts=ChartOptions.all();base=ChartOptions()
configs={
 'sc11':{},'sc12':{},'active':dict(mode='active',options=opts),
 'active_direct':dict(mode='active_direct',options=opts),
 'paired':dict(mode='paired',options=opts),
 'paired_no_lookahead':dict(mode='paired',options=replace(opts,lookahead=False)),
 'active_no_lookahead':dict(mode='active',options=replace(opts,lookahead=False)),
 'active_no_root':dict(mode='active',options=opts,root_rotation=False),
 'active_no_batch':dict(mode='active',options=opts,batch_lookahead=False),
 'shared_rotated':dict(mode='shared',options=base),
 'shared_lookahead':dict(mode='shared',options=replace(base,lookahead=True)),
 'composed_active':dict(mode='active',options=opts,root_composition=True),
 'composed_paired':dict(mode='paired',options=opts,root_composition=True),
 'composed_shared':dict(mode='shared',options=base,root_composition=True),
 'ring9':dict(mode='active',options=opts,first_ring=9,root_composition=True),
 'ring13':dict(mode='active',options=opts,first_ring=13,root_composition=True),
 'ring21':dict(mode='active',options=opts,first_ring=21,root_composition=True),
 'ring13_paired':dict(mode='paired',options=opts,first_ring=13,root_composition=True),
 'lazy_active':dict(mode='active',options=opts,lazy_rank=True),
 'lazy_paired':dict(mode='paired',options=opts,lazy_rank=True),
 'lazy_shared':dict(mode='shared',options=replace(base,lookahead=True),lazy_rank=True),
 'lazy_composed':dict(mode='active',options=opts,lazy_rank=True,root_composition=True),
}
def run(n,name,limits):
 _support.cache_clear();t=time.perf_counter();kw=dict(limits,backend=be,exact_backend=exact,native_search=True)
 if name=='sc11':s,c,st=hybrid_prime(n,**kw)
 elif name=='sc12':s,c,st=combined_prime(n,**kw,options=opts)
 else:s,c,st=rotating_prime(n,**kw,**configs[name])
 elapsed=time.perf_counter()-t
 if c:assert s=='prime' and verify_hybrid(c)
 return dict(status=s,seconds=elapsed,stats=st,verified=bool(c),certificate=asdict(c) if c else None)
def main():
 section=sys.argv[1];names=sys.argv[2:] or list(configs);rows=src['sample' if section.startswith('archive') else section];j=json.loads(out.read_text()) if out.exists() else dict(platform=platform.platform(),python=sys.version,limits=cfg,results={})
 result=j['results'].setdefault(section,{})
 for name in names:
  exclusion_product.cache_clear();_intersection.cache_clear();_product.cache_clear();rr=[]
  for row in rows:
   r=run(int(row['n']),name,row.get('limits',cfg));r.update(n=row['n'],digits=row['digits']);rr.append(r)
  metrics={k:sum(r['stats'].get(k,0) for r in rr) for k in rr[0]['stats']}
  result[name]=dict(proved=sum(r['status']=='prime' for r in rr),seconds=sum(r['seconds'] for r in rr),metrics=metrics,cases=rr)
  out.write_text(json.dumps(j,indent=2));print(section,name,result[name]['proved'],round(result[name]['seconds'],5),metrics,flush=True)
if __name__=='__main__':main()
