"""Independent arbitrary-rank benchmark. Reference bounds never enter SC query."""
import json,random,statistics,time,platform,sys,math
from pathlib import Path
from src.siddhanta_cakra.rank2_v4 import Rank2V4
from src.siddhanta_cakra.rank2_v5 import Rank2V5
from src.siddhanta_cakra.rank2_v6 import Rank2V6
from src.siddhanta_cakra.rank_reference import LehmerReference
root=Path(__file__).resolve().parents[1];dest=root/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v6';hold='--holdout' in sys.argv
seed=3202673 if hold else 3202672;rng=random.Random(seed);a=Rank2V4();b=Rank2V5();c6=Rank2V6();t=time.perf_counter();l=LehmerReference();setup=(time.perf_counter()-t)*1000
report={'seed':seed,'rounds':5,'platform':platform.platform(),'lehmer_setup_ms':setup,'v6_default':'V5 for n<100000; word_all with 2310 otherwise, 30030 for n>=500000000; fixed before holdout','results':{}}
train={n for x in json.loads((dest.parent/'rank2-v5/calibration.json').read_text()) for n,p in x['calibration']}
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,30),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=[]
 while len(ns)<k:
  n=rng.randrange(low,high)
  if n not in train and n not in ns:ns.append(n)
 if not hold and name=='small':ns[:2]=[250,570]
 if not hold and name=='medium':ns[0]=2350
 modes={'V5_tight':lambda n:b.nth(n,stats=True),'V6_auto':lambda n:c6.nth(n,stats=True),'Lehmer':lambda n:(l.nth(n),{})}
 if not hold:
  modes.update({m:lambda n,m=m:c6.nth(n,stats=True,strategy=m) for m in ('retire','early_group','last_reader','last_reader_early','word','word_reciprocal','word_retire','word_all')})
  if low>=100000:modes.update({f'wheel_{w}':lambda n,w=w:c6.nth(n,w,stats=True,strategy='word_all') for w in (30030,510510)})
 runs={m:[] for m in modes};vals={};counts={};details={};loops=10 if name=='small' else 1
 for turn in range(5):
  for m in (list(modes) if turn%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[modes[m](n) for n in ns]
   runs[m].append((time.perf_counter()-t)*1000/loops);vals[m]=[x[0] for x in v];details[m]=[x[1] for x in v];counts[m]={c:sum(x[1].get(c,0) for x in v) for c in ('calls','updates','local_span','local_marks','local_attempts','map_positions','map_reused','group_runs','group_cells','one_chart','calibrated','retired_updates','lpf_marks','reciprocal_entries')};counts[m].update({c:max(x[1].get(c,0) for x in v) for c in ('peak_cells','peak_bytes')});counts[m]['single_count_actual']=sum(x[1].get('calls',-1)==1 for x in v)
 assert all(v==vals['Lehmer'] for v in vals.values()),name;t=time.perf_counter()
 for n,p in zip(ns,vals['V6_auto']):assert l.count(p)==n and l.count(p-1)==n-1,(n,p)
 report['results'][name]={'indices':ns,'primes':vals['V6_auto'],'count':k,'modes':{m:{'median_ms':statistics.median(v),'runs_ms':v,'stats':counts[m],'queries':details[m]} for m,v in runs.items()},'validation_seconds':time.perf_counter()-t};(dest/('holdout.json' if hold else 'benchmark.json')).write_text(json.dumps(report,indent=2));print(name,{m:(round(statistics.median(v),3),counts[m]['single_count_actual']) for m,v in runs.items()},flush=True)
l.close()
