"""Fresh independent ranks; calibrated cost model frozen before holdout."""
import json,random,statistics,time,platform,sys,collections
from pathlib import Path
from src.siddhanta_cakra.rank2_v8 import Rank2V8
from src.siddhanta_cakra.rank2_v9 import Rank2V9
from src.siddhanta_cakra.rank_reference import LehmerReference
D=Path('shared/dossiers/siddhanta-cakra/cycle-32');dest=D/'rank2-v9';r=random.Random(3202996);a=Rank2V8();b=Rank2V9();l=LehmerReference()
train={n for row in json.loads((dest/'selector_calibration.json').read_text())['rows'] for n in row['indices']}
for v in json.loads((dest/'holdout.json').read_text())['results'].values():train.update(v['indices'])
for folder in D.glob('rank2-v*'):
 for name in ('benchmark.json','holdout.json'):
  p=folder/name
  if p.exists() and folder!=dest:train.update(n for v in json.loads(p.read_text()).get('results',{}).values() for n in v.get('indices',[]))
for w in (30030,510510,9699690):a.prepare(w);b.prepare(w)
report={'seed':3202996,'rounds':5,'platform':platform.platform(),'results':{}}
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,30),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=[]
 while len(ns)<k:
  n=r.randrange(low,high)
  if n not in train and n not in ns:ns.append(n)
 def vw(n,e):return b.nth(n,9699690 if n>=500000000 else 510510 if n>=10000000 else 30030,True,'virtual',e)
 def cold(n,version):
  # object already created; only immutable wheel cache reset within timer
  z=a if version==8 else b;z.close();return z.nth(n,stats=True) if version==8 else z.nth(n,stats=True,strategy='guarded')
 modes={'V8':lambda n:a.nth(n,stats=True),'V9_auto':lambda n:b.nth(n,stats=True,strategy='warm_auto'),'V9_guarded':lambda n:b.nth(n,stats=True,strategy='warm_guarded'),'V9_window_1':lambda n:b.nth(n,9699690 if n>=500000000 else 510510 if n>=10000000 else 30030,True,'window',1),'V9_window_3':lambda n:b.nth(n,9699690 if n>=500000000 else 510510 if n>=10000000 else 30030,True,'window',3),'Lehmer':lambda n:(l.nth(n),{})}
 runs={m:[] for m in modes};vals={};counts={};details={};loops=10 if name=='small' else 1
 for turn in range(5):
  for m in (list(modes) if turn%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[modes[m](n) for n in ns]
   runs[m].append((time.perf_counter()-t)*1000/loops);vals[m]=[x[0] for x in v];details[m]=[x[1] for x in v];counts[m]={c:sum(x[1].get(c,0) for x in v) for c in ('calls','updates','local_span','local_marks','one_chart','tail_rows','tail_terms','seed_cells','virtual_terms','virtual_rows','window_hits','window_marks')};counts[m]['peak_bytes']=max(x[1].get('peak_bytes',0) for x in v);counts[m]['wheel_bytes']=max(x[1].get('wheel_bytes',0) for x in v);counts[m]['selection']=dict(collections.Counter(str((x[1].get('selected_wheel',0),x[1].get('selected_extra',0),x[1].get('selected_window',0))) for x in v))
 assert all(v==vals['Lehmer'] for v in vals.values()),name
 t=time.perf_counter()
 for n,p in zip(ns,vals['V9_auto']):assert l.count(p)==n and l.count(p-1)==n-1,(n,p)
 valtime=time.perf_counter()-t
 cr={m:[] for m in ('V8_cold','V9_cold')};choices={}
 for turn in range(3):
  for m in (list(cr) if turn%2==0 else list(cr)[::-1]):
   t=time.perf_counter();v=[cold(n,8 if m=='V8_cold' else 9) for n in ns];cr[m].append((time.perf_counter()-t)*1000);assert [x[0] for x in v]==vals['Lehmer'];choices[m]=[x[1] for x in v]
 for w in (30030,510510,9699690):a.prepare(w);b.prepare(w)
 report['results'][name]={'indices':ns,'primes':vals['V9_auto'],'count':k,'modes':{m:{'median_ms':statistics.median(v),'runs_ms':v,'stats':counts[m],'queries':details[m]} for m,v in runs.items()},'cold':{m:{'median_ms':statistics.median(v),'runs_ms':v,'queries':choices[m]} for m,v in cr.items()},'validation_seconds':valtime};(dest/'window_holdout.json').write_text(json.dumps(report,indent=2));print(name,{m:round(statistics.median(v),3) for m,v in runs.items()},'cold',{m:round(statistics.median(v),3) for m,v in cr.items()},flush=True)
l.close();a.close();b.close()
