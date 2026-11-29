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
from src.siddhanta_cakra.sc15_search import transformational_prime
from src.siddhanta_cakra.sc16_search import relational_prime
from src.siddhanta_cakra.sc17_search import reverse_prime
from src.prime_expanded_elliptic import ProjectiveBackend
from src.prime_native_backend import NativePrimeBackend
R=Path(__file__).resolve().parents[1];SC=R/'shared/dossiers/siddhanta-cakra';out=SC/'cycle-17/benchmark.json';out.parent.mkdir(exist_ok=True)
src=json.loads((SC/'cycle-11/benchmark.json').read_text());be=ProjectiveBackend();exact=NativePrimeBackend();cfg=src['limits']
opts=ChartOptions.all();base=ChartOptions()
configs={'sc11':{},'sc16':dict(options=base),'sc16staged':dict(options=base,stage_size=14,feedback=True),'sc17all':dict(options=base,reverse_mode='all',reverse_seed_neighbors=False),'sc17neighbor':dict(options=base,reverse_mode='all'),'sc17early':dict(options=base,reverse_mode='early',stage_size=14,feedback=True),'sc17targeted':dict(options=base,reverse_mode='targeted',reverse_seed_neighbors=False,stage_size=14,feedback=True),'sc17early_no_neighbor':dict(options=base,reverse_mode='early',reverse_seed_neighbors=False,stage_size=14,feedback=True)}

def run(n,name,limits):
 _support.cache_clear();t=time.perf_counter();kw=dict(limits,backend=be,exact_backend=exact,native_search=True)
 if name=='sc11':s,c,st=hybrid_prime(n,**kw)
 elif name=='sc14light':s,c,st=dynamic_prime(n,**kw,options=base)
 elif name=='sc14feedback':s,c,st=dynamic_prime(n,**kw,options=opts,lazy_rank=True,stage_size=14,feedback=True)
 elif name=='sc14eager':s,c,st=dynamic_prime(n,**kw,options=opts)
 elif name.startswith('sc16'):s,c,st=relational_prime(n,**kw,**configs[name])
 else:s,c,st=reverse_prime(n,**kw,**configs[name])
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
  metrics={k:(max if k=='basis_max_terms' else sum)(r['stats'].get(k,0) for r in rr) for k in rr[0]['stats']}
  result[name]=dict(proved=sum(r['status']=='prime' for r in rr),seconds=sum(r['seconds'] for r in rr),metrics=metrics,cases=rr)
  out.write_text(json.dumps(j,indent=2));print(section,name,result[name]['proved'],round(result[name]['seconds'],5),{k:v for k,v in metrics.items() if k.startswith('reverse') or k in ('orders','point_attempts','nodes','ring_early_proofs')},flush=True)
if __name__=='__main__':main()
