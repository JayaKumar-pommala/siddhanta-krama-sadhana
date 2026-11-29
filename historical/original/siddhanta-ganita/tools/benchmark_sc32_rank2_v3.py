"""Independent rank queries; identical indices, five alternating rounds, exact validation outside timers."""
import json,random,statistics,time,platform,sys
from pathlib import Path
from src.siddhanta_cakra.rank2 import Rank2
from src.siddhanta_cakra.rank2_v1 import Rank2V1
from src.siddhanta_cakra.rank2_v2 import Rank2V2
from src.siddhanta_cakra.rank2_v3 import Rank2V3
from src.siddhanta_cakra.rank_reference import LehmerReference
root=Path(__file__).resolve().parents[1];dest=root/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v3';hold='--holdout' in sys.argv
seed=3202463 if hold else 3202462;rng=random.Random(seed);a=Rank2();b=Rank2V1();c=Rank2V2();d=Rank2V3();t=time.perf_counter();l=LehmerReference();setup=(time.perf_counter()-t)*1000
report={'seed':seed,'rounds':5,'platform':platform.platform(),'lehmer_setup_ms':setup,'results':{}}
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,30),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=[rng.randrange(low,high) for _ in range(k)]
 if not hold and name=='small':ns[:2]=[250,570]
 if not hold and name=='medium':ns[0]=2350
 modes={'R2':lambda n:a.nth(n,stats=True),'V1':lambda n:b.nth(n,stats=True),'V2_compact':lambda n:c.nth(n,stats=True,strategy='compact'),'V3_grouped':lambda n:d.nth(n,stats=True,strategy='grouped'),'V3_combined':lambda n:d.nth(n,stats=True,strategy='combined'),'V3_grouped_late':lambda n:d.nth(n,stats=True,strategy='grouped_late'),'V3_combined_late':lambda n:d.nth(n,stats=True,strategy='combined_late'),'Lehmer':lambda n:(l.nth(n),{})}
 if not hold:modes.update({f'V3_{m}':lambda n,m=m:d.nth(n,stats=True,strategy=m) for m in ('control','snapshots','grouped_early','combined_early')})
 runs={m:[] for m in modes};vals={};counts={};loops=10 if name=='small' else 1
 for turn in range(5):
  for m in (list(modes) if turn%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[modes[m](n) for n in ns]
   runs[m].append((time.perf_counter()-t)*1000/loops);vals[m]=[x[0] for x in v];counts[m]={c:sum(x[1].get(c,0) for x in v) for c in ('calls','updates','local_span','local_marks','local_attempts','map_positions','map_reused','group_runs','group_cells','reused_cells','snapshot_cells')};counts[m].update({c:max(x[1].get(c,0) for x in v) for c in ('peak_cells','peak_bytes')})
 assert all(v==vals['Lehmer'] for v in vals.values()),name;t=time.perf_counter()
 for n,p in zip(ns,vals['V2_compact']):assert l.count(p)==n and l.count(p-1)==n-1,(n,p)
 report['results'][name]={'indices':ns,'primes':vals['V2_compact'],'count':k,'modes':{m:{'median_ms':statistics.median(v),'runs_ms':v,'stats':counts[m]} for m,v in runs.items()},'validation_seconds':time.perf_counter()-t};(dest/('holdout.json' if hold else 'benchmark.json')).write_text(json.dumps(report,indent=2));print(name,{m:round(statistics.median(v),3) for m,v in runs.items()},flush=True)
l.close()
