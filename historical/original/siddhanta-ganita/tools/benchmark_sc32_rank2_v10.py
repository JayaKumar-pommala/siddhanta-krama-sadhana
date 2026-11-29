"""Fresh independent ranks; calibrated cost model frozen before holdout."""
import json,random,statistics,time,platform,sys,collections
from pathlib import Path
from src.siddhanta_cakra.rank2_v10 import Rank2V10
from src.siddhanta_cakra.rank2_v9 import Rank2V9
from src.siddhanta_cakra.rank_reference import LehmerReference
D=Path('shared/dossiers/siddhanta-cakra/cycle-32');dest=D/'rank2-v10';r=random.Random(32031091);a=Rank2V9();b=Rank2V10();l=LehmerReference()
train=set()
for folder in D.glob('rank*'):
 for f in folder.glob('*.json'):
  try:
   data=json.loads(f.read_text());rows=data.get('results',data) if isinstance(data,dict) else {}
   if isinstance(rows,dict):
    for v in rows.values():
     if isinstance(v,dict):train.update(n for n in v.get('indices',[]) if type(n) is int)
  except (ValueError,TypeError):pass
for w in (30030,510510,9699690):a.prepare(w);b.prepare(w)
report={'seed':32031091,'rounds':5,'platform':platform.platform(),'results':{}}
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,30),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=[]
 while len(ns)<k:
  n=r.randrange(low,high)
  if n not in train and n not in ns:ns.append(n)
 def cold(n,version):
  z=a if version==9 else b;z.close();return z.nth(n,stats=True)
 modes={'V9':lambda n:a.nth(n,stats=True),'V10_auto':lambda n:b.nth(n,stats=True),'V10_paired':lambda n:b.nth(n,stats=True,strategy='paired'),'V10_shared_direct':lambda n:b.nth(n,stats=True,strategy='shared_direct'),'V10_combined_direct':lambda n:b.nth(n,stats=True,strategy='combined_direct'),'Lehmer':lambda n:(l.nth(n),{})}
 runs={m:[] for m in modes};vals={};counts={};details={};loops=10 if name=='small' else 1
 for turn in range(5):
  for m in (list(modes) if turn%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[modes[m](n) for n in ns]
   runs[m].append((time.perf_counter()-t)*1000/loops);vals[m]=[x[0] for x in v];details[m]=[x[1] for x in v];counts[m]={c:sum(x[1].get(c,0) for x in v) for c in ('calls','updates','local_span','local_marks','one_chart','tail_rows','tail_terms','seed_cells','virtual_terms','virtual_rows','window_hits','window_marks','shared_terms','paired_rows','paired_cells','transform_cells','paired_sources')};counts[m]['peak_bytes']=max(x[1].get('peak_bytes',0) for x in v);counts[m]['wheel_bytes']=max(x[1].get('wheel_bytes',0) for x in v);counts[m]['selection']=dict(collections.Counter(str((x[1].get('selected_wheel',0),x[1].get('selected_extra',0),x[1].get('selected_window',0))) for x in v))
 assert all(v==vals['Lehmer'] for v in vals.values()),name
 t=time.perf_counter()
 for n,p in zip(ns,vals['V10_auto']):assert l.count(p)==n and l.count(p-1)==n-1,(n,p)
 valtime=time.perf_counter()-t
 cr={m:[] for m in ('V9_cold','V10_cold')};choices={}
 for turn in range(3):
  for m in (list(cr) if turn%2==0 else list(cr)[::-1]):
   t=time.perf_counter();v=[cold(n,9 if m=='V9_cold' else 10) for n in ns];cr[m].append((time.perf_counter()-t)*1000);assert [x[0] for x in v]==vals['Lehmer'];choices[m]=[x[1] for x in v]
 for w in (30030,510510,9699690):a.prepare(w);b.prepare(w)
 report['results'][name]={'indices':ns,'primes':vals['V10_auto'],'count':k,'modes':{m:{'median_ms':statistics.median(v),'runs_ms':v,'stats':counts[m],'queries':details[m]} for m,v in runs.items()},'cold':{m:{'median_ms':statistics.median(v),'runs_ms':v,'queries':choices[m]} for m,v in cr.items()},'validation_seconds':valtime};(dest/'holdout.json').write_text(json.dumps(report,indent=2));print(name,{m:round(statistics.median(v),3) for m,v in runs.items()},'cold',{m:round(statistics.median(v),3) for m,v in cr.items()},flush=True)
l.close();a.close();b.close()
