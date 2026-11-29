"""Second cost model; same original calibration indices, no holdout tuning."""
import json,random,statistics,time
from pathlib import Path
from src.siddhanta_cakra.rank2_v9 import Rank2V9
from src.siddhanta_cakra.rank2_v8 import Rank2V8
D=Path('shared/dossiers/siddhanta-cakra/cycle-32/rank2-v9');old=json.loads((D/'selector_calibration.json').read_text());v=Rank2V9();b=Rank2V8();r=random.Random(3202995)
for w in (30030,510510,9699690):v.prepare(w);b.prepare(w)
configs=[(w,e,f) for w in (30030,510510,9699690) for e in range(4) for f in range(1+(e>0))];rows=[]
for row in old['rows']:
 ns=row['indices'];reference=[b.nth(n) for n in ns];runs={str(k):[] for k in configs}
 for _ in range(5):
  cs=configs[:];r.shuffle(cs)
  for w,e,f in cs:
   t=time.perf_counter_ns();out=[v.nth(n,w,strategy='window' if f else 'virtual',extra=e) if e else b.nth(n,w,strategy='folded') for n in ns];dt=(time.perf_counter_ns()-t)/1000/len(ns);assert out==reference;runs[str((w,e,f))].append(dt)
 med={k:statistics.median(t) for k,t in runs.items()};rows.append({'indices':ns,'log_rank':row['log_rank'],'us':med,'runs_us':runs});print(ns[0],min(med,key=med.get),round(min(med.values()),2),flush=True)
(D/'window_calibration.json').write_text(json.dumps({'seed':3202995,'setup_us':old['setup_us'],'rows':rows},indent=2));p=Path('src/siddhanta_cakra/rank2_v9_cost.py');p.write_text(p.read_text()+'\nWINDOW_COSTS='+repr({k:tuple(row['us'][str(k)] for row in rows) for k in configs})+'\n');v.close();b.close()
