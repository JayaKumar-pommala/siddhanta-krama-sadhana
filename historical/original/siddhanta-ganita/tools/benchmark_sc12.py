"""SC-only ablations. Every successful certificate independently verified.
Run named configurations in separate bounded command invocations. Setup for
exclusion masks is explicitly timed per configuration; query times use them.
Usage: PYTHONPATH=. python tools/benchmark_sc12.py archive sc11 base all ...
       PYTHONPATH=. python tools/benchmark_sc12.py holdout sc11 all ...
       PYTHONPATH=. python tools/benchmark_sc12.py large sc11 all ...
       PYTHONPATH=. python tools/benchmark_sc12.py repeat sc11 all ...
"""
import json,time,sys,platform
from pathlib import Path
from dataclasses import replace,asdict
from src.siddhanta_cakra.combined import ChartOptions,exclusion_product,_intersection,_product
from src.siddhanta_cakra.sc12_search import combined_prime,verify_hybrid
from src.siddhanta_cakra.hybrid import hybrid_prime,_support
from src.prime_expanded_elliptic import ProjectiveBackend,DISCRIMINANTS
from src.prime_native_backend import NativePrimeBackend
from src.prime_classification import primes_through
R=Path(__file__).resolve().parents[1];SC=R/'shared/dossiers/siddhanta-cakra';out=SC/'cycle-12/benchmark.json';out.parent.mkdir(exist_ok=True)
src=json.loads((SC/'cycle-11/benchmark.json').read_text());be=ProjectiveBackend();exact=NativePrimeBackend();cfg=src['limits']
base=ChartOptions();allopts=ChartOptions.all();extra=['directions','opposition','exclusion','tiles','radial','lookahead'];controls=['shared','cache','alternatives','neighbor']
options={'base':base,'all':allopts,**{'only_'+k:replace(base,**{k:True}) for k in extra},**{'all_without_'+k:replace(allopts,**{k:False}) for k in extra+controls}}
def run(n,opt,limits):
 _support.cache_clear()
 t=time.perf_counter();kw=dict(limits,backend=be,exact_backend=exact,native_search=True)
 s,c,stats=(hybrid_prime(n,**kw) if opt is None else combined_prime(n,**kw,options=opt))
 elapsed=time.perf_counter()-t
 if c:assert s=='prime' and verify_hybrid(c)
 return dict(status=s,seconds=elapsed,stats=stats,verified=bool(c),certificate=asdict(c) if c else None)
def main():
 section=sys.argv[1];names=sys.argv[2:];rows=src['sample' if section in ('archive','repeat') else section]
 j=json.loads(out.read_text()) if out.exists() else dict(platform=platform.platform(),python=sys.version,limits=cfg,options={k:asdict(v) for k,v in options.items()},results={})
 result=j['results'].setdefault(section,{})
 for name in names:
  opt=options.get(name);exclusion_product.cache_clear();_intersection.cache_clear();_product.cache_clear()
  t=time.perf_counter()
  if opt and opt.exclusion:
   for limit in sorted({row.get('limits',cfg)['trial_limit'] for row in rows}):
    ps=tuple(p for p in primes_through(limit) if not opt.directions or p>31)
    for D in DISCRIMINANTS:exclusion_product(D,ps)
  setup=time.perf_counter()-t
  rr=[]
  for row in rows:
   r=run(int(row['n']),opt,row.get('limits',cfg));r.update(n=row['n'],digits=row['digits']);rr.append(r)
  metrics={k:sum(r['stats'].get(k,0) for r in rr) for k in rr[0]['stats']}
  result[name]=dict(proved=sum(r['status']=='prime' for r in rr),seconds=sum(r['seconds'] for r in rr),setup_seconds=setup,metrics=metrics,cases=rr)
  out.write_text(json.dumps(j,indent=2));print(section,name,result[name]['proved'],round(result[name]['seconds'],4),'setup',round(setup,4),flush=True)
if __name__=='__main__':main()
