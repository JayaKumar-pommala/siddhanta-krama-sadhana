"""Matched independent rank queries; immutable wheel tables only, no rank-result reuse."""
import json,random,statistics,time,platform,sys
from pathlib import Path
from src.siddhanta_cakra.rank2_v7 import Rank2V7
from src.siddhanta_cakra.rank2_v8 import Rank2V8,WHEELS
from src.siddhanta_cakra.rank_reference import LehmerReference
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-32';dest=D/'rank2-v8';hold='--holdout' in sys.argv
seed=3202883 if hold else 3202882;r=random.Random(seed);a=Rank2V7();b=Rank2V8();t=time.perf_counter();l=LehmerReference();setup=(time.perf_counter()-t)*1000
train={n for x in json.loads((D/'rank2-v5/calibration.json').read_text()) for n,p in x['calibration']}
for folder in sorted(D.glob('rank2-v*')):
 for name in ('benchmark.json','holdout.json'):
  p=folder/name
  if p.exists() and (folder!=dest or hold and name=='benchmark.json'):
   train.update(n for v in json.loads(p.read_text()).get('results',{}).values() for n in v.get('indices',[]))
# Measure independent construction, then prepare immutable wheels once for warm queries.
ws={}
for w in WHEELS:
 times=[]
 for _ in range(5):
  tmp=Rank2V8();t=time.perf_counter();h=tmp.prepare(w);times.append((time.perf_counter()-t)*1000);size=tmp.lib.sc32_rank2_v8_wheel_bytes(h);tmp.close()
 ws[str(w)]={'median_ms':statistics.median(times),'runs_ms':times,'bytes':size};b.prepare(w)
report={'seed':seed,'rounds':3,'platform':platform.platform(),'lehmer_setup_ms':setup,'wheel_setup':ws,'results':{}}
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,30),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=[]
 while len(ns)<k:
  n=r.randrange(low,high)
  if n not in train and n not in ns:ns.append(n)
 if not hold and name=='small':ns[:2]=[250,570]
 if not hold and name=='medium':ns[0]=2350
 modes={'V7':lambda n:a.nth(n,stats=True),'V8_auto':lambda n:b.nth(n,stats=True),'Lehmer':lambda n:(l.nth(n),{})}
 if hold:
  def cold(n):
   z=Rank2V8()
   try:return z.nth(n,stats=True)
   finally:z.close()
  modes.update({'V8_cold':cold,'V8_matched_wheel':lambda n:b.nth(n,30 if n<1000 else 210 if n<100000 else 30030 if n>=500000000 else 2310,True,'folded')})
 if not hold:modes.update({str(w):lambda n,w=w:b.nth(n,w,True,'folded') for w in (2310,30030,510510,9699690)})
 runs={m:[] for m in modes};vals={};counts={};details={};loops=10 if name=='small' else 1
 for turn in range(3):
  for m in (list(modes) if turn%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[modes[m](n) for n in ns]
   runs[m].append((time.perf_counter()-t)*1000/loops);vals[m]=[x[0] for x in v];details[m]=[x[1] for x in v];counts[m]={c:sum(x[1].get(c,0) for x in v) for c in ('calls','updates','local_span','local_marks','local_attempts','one_chart','tail_rows','tail_sources','tail_terms','tail_groups','tail_outputs','seed_cells','wheel_rows')};counts[m].update({c:max(x[1].get(c,0) for x in v) for c in ('peak_bytes','wheel_bytes')});counts[m]['single_count_actual']=sum(x[1].get('calls',-1)==1 for x in v)
 assert all(v==vals['Lehmer'] for v in vals.values()),name
 t=time.perf_counter()
 for n,p in zip(ns,vals['V8_auto']):assert l.count(p)==n and l.count(p-1)==n-1,(n,p)
 report['results'][name]={'indices':ns,'primes':vals['V8_auto'],'count':k,'modes':{m:{'median_ms':statistics.median(v),'runs_ms':v,'stats':counts[m],'queries':details[m]} for m,v in runs.items()},'validation_seconds':time.perf_counter()-t};(dest/('holdout.json' if hold else 'benchmark.json')).write_text(json.dumps(report,indent=2));print(name,{m:round(statistics.median(v),3) for m,v in runs.items()},flush=True)
l.close();b.close()
