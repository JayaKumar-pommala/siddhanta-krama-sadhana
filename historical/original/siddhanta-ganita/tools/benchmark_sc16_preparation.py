"""Compare identical norm-order and eligible curve sets before proof search."""
from pathlib import Path
from collections import defaultdict
import json,time,statistics
from src.siddhanta_cakra.dynamic import DynamicCurveSearch
from src.siddhanta_cakra.relations import RelationCurveSearch
from src.siddhanta_cakra.transform import TransformCurveSearch,CLASS_PARAMETERS,ROOT_PARAMETERS,BASIS
from src.prime_expanded_elliptic import ProjectiveBackend,DISCRIMINANTS
R=Path(__file__).resolve().parents[1];SC=R/'shared/dossiers/siddhanta-cakra'
ns=[int(r['n']) for r in json.loads((SC/'cycle-11/benchmark.json').read_text())['sample']];be=ProjectiveBackend()
configs={'sc14':None,'sc15full':dict(),'sc16family':dict(),'sc16class':dict(compose='class')}
results={k:{'seconds':[],'metrics':{}} for k in configs};ref=None
for i in range(7):
 for name in (list(configs) if i%2==0 else list(configs)[::-1]):
  st=defaultdict(int);search=DynamicCurveSearch(be,st) if configs[name] is None else (RelationCurveSearch if name.startswith('sc16') else TransformCurveSearch)(be,st,**configs[name]);t=time.perf_counter();rows=[]
  for n in ns:
   orders=[(D,search.orders(n,D)) for D in DISCRIMINANTS]
   rows.extend((n,D,ms,tuple(search.curves(n,D)) if ms else ()) for D,ms in orders)
  dt=time.perf_counter()-t
  if ref is None:ref=rows
  assert rows==ref,(name,'different proposals')
  results[name]['seconds'].append(dt);results[name]['metrics']=dict(st)
for v in results.values():v['median']=statistics.median(v['seconds'])
report=dict(cases=len(ns),order_sets=len(ref),eligible_curve_sets=sum(bool(r[2]) for r in ref),class_parameters=len(CLASS_PARAMETERS),signed_classes=len({s for s,f in ROOT_PARAMETERS.values()}),basis=len(BASIS),results=results)
(SC/'cycle-16/preparation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
