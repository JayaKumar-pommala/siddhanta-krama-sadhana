"""Calibrate execution-cost selector only; no rank answers in runtime data."""
import random,statistics,time,json,math
from pathlib import Path
from src.siddhanta_cakra.rank2_v9 import Rank2V9
from src.siddhanta_cakra.rank2_v8 import Rank2V8
r=random.Random(3202990);b=Rank2V8();v=Rank2V9();dest=Path('shared/dossiers/siddhanta-cakra/cycle-32/rank2-v9');configs=[(w,e) for w in (30030,510510,9699690) for e in range(4)]
setup={}
for w in (30030,510510,9699690):
 ts=[]
 for _ in range(7):
  z=Rank2V8();t=time.perf_counter_ns();z.prepare(w);ts.append((time.perf_counter_ns()-t)/1000);z.close()
 setup[str(w)]=statistics.median(ts);v.prepare(w);b.prepare(w)
rows=[]
for lo,hi in [(1000000,3000000),(3000000,10000000),(10000000,30000000),(30000000,100000000),(100000000,300000000),(300000000,1000000000),(1000000000,2500000000),(2500000000,4118054814)]:
 ns=[r.randrange(lo,hi) for _ in range(5)];reference=[b.nth(n) for n in ns];runs={f'{w}:{e}':[] for w,e in configs}
 for _ in range(5):
  cs=configs[:];r.shuffle(cs)
  for w,e in cs:
   t=time.perf_counter_ns();out=[v.nth(n,w,strategy='virtual',extra=e) if e else b.nth(n,w,strategy='folded') for n in ns];elapsed=(time.perf_counter_ns()-t)/1000/len(ns);assert out==reference;runs[f'{w}:{e}'].append(elapsed)
 med={k:statistics.median(t) for k,t in runs.items()};rows.append({'indices':ns,'log_rank':statistics.mean(math.log(n) for n in ns),'us':med,'runs_us':runs});print(lo,min(med,key=med.get),round(min(med.values()),2),flush=True)
report={'seed':3202990,'setup_us':setup,'rows':rows};(dest/'selector_calibration.json').write_text(json.dumps(report,indent=2))
# runtime cost model has only timings; no index answers or counts
p=Path('src/siddhanta_cakra/rank2_v9_cost.py');p.write_text('"""Measured per-query scheduling costs in microseconds; not prime positions."""\nKNOTS='+repr(tuple(row['log_rank'] for row in rows))+'\nSETUP='+repr({int(k):v for k,v in setup.items()})+'\nCOSTS='+repr({(w,e):tuple(row['us'][f'{w}:{e}'] for row in rows) for w,e in configs})+'\n')
v.close();b.close()
