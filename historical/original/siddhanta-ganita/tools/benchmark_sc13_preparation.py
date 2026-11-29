"""Measure identical archived chart preparation and root generation separately."""
import csv,json,time,statistics
from collections import defaultdict
from pathlib import Path
from src.siddhanta_cakra.rotation import orbit_residuals,RotatingCurveSearch,composition_routes
from src.siddhanta_cakra.combined import chart_residuals,ChartOptions,exclusion_product,_product,_intersection
from src.siddhanta_cakra.operations import Entry,tree_strip,index_entries
from src.siddhanta_cakra.hybrid import _support
from src.prime_expanded_elliptic import ProjectiveBackend,DISCRIMINANTS
R=Path(__file__).resolve().parents[1];sc=R/'shared/dossiers/siddhanta-cakra';rows=defaultdict(list);expected={}
with (sc/'evidence/curve_order_chart.csv').open() as f:
 for r in csv.DictReader(f):
  n,m,D=int(r['n']),int(r['order']),int(r['D']);rows[n].append(Entry(n,m,D));expected[n,m]=int(r['residual'])
t=time.perf_counter();levels=_support(100000);support_seconds=time.perf_counter()-t
P=levels[-1][0]
methods=['sc03','sc12_cold','sc12_warm','paired','active','active_direct']
prep={m:[] for m in methods};met={}
for i in range(5):
 for m in (methods if i%2==0 else methods[::-1]):
  if m.startswith('sc12'):
   exclusion_product.cache_clear();_intersection.cache_clear();_product.cache_clear()
   if m.endswith('warm'):
    for n,es in rows.items():chart_residuals(n,es,levels[0],ChartOptions.all(),defaultdict(int))
  stats=defaultdict(int);t=time.perf_counter()
  for n,es in rows.items():
   if m=='sc03':a=index_entries(es);r=tree_strip([e.order for e in es],P)
   elif m.startswith('sc12'):a,r=chart_residuals(n,es,levels[0],ChartOptions.all(),stats)
   else:a,r=orbit_residuals(n,es,levels,stats,m)
   assert a==index_entries(es) and r=={o:expected[n,o] for nn,o in a}
  prep[m].append(time.perf_counter()-t);met[m]=dict(stats)
be=ProjectiveBackend();rt={k:[] for k in ['original','squareclass','composed']};rm={};ref=None
composition_routes.cache_clear();t=time.perf_counter();composition_routes();route_setup=time.perf_counter()-t
for i in range(5):
 for name in (list(rt) if i%2==0 else list(rt)[::-1]):
  stats=defaultdict(int);t=time.perf_counter();res=[]
  for n in rows:
   ns=RotatingCurveSearch(be,stats,enabled=name!='original',compose=name=='composed')
   res.append([ns.orders(n,D) for D in DISCRIMINANTS])
  rt[name].append(time.perf_counter()-t);rm[name]=dict(stats)
  if ref is None:ref=res
  assert res==ref
out={'input_entries':sum(map(len,rows.values())),'distinct_orders':len(expected),'parents':len(rows),'support_seconds':support_seconds,'composition_route_setup_seconds':route_setup,'preparation':{m:{'seconds':v,'median':statistics.median(v),'metrics':met[m]} for m,v in prep.items()},'root_generation':{m:{'seconds':v,'median':statistics.median(v),'metrics':rm[m]} for m,v in rt.items()}}
(sc/'cycle-13/preparation.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
