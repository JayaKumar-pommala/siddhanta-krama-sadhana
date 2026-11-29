"""Repeat the held-out workload, charging wheel construction per V8 query.
Both engine objects are prepared outside timing; no rank state is reused."""
import json,time,statistics
from pathlib import Path
from src.siddhanta_cakra.rank2_v7 import Rank2V7
from src.siddhanta_cakra.rank2_v8 import Rank2V8
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v8'
hold=json.loads((D/'holdout.json').read_text());a=Rank2V7();b=Rank2V8();c=Rank2V8()
for w in (30030,510510,9699690):b.prepare(w)
def cold(n):
 c.close()
 return c.nth(n,stats=True)[0]
methods={'V7':lambda n:a.nth(n,stats=True)[0],'V8_warm':lambda n:b.nth(n,stats=True)[0],'V8_wheel_cold':cold}
result={'rounds':5,'note':'Both Python engine objects already constructed; V8 wheel-cold discards immutable wheel before each query and rebuilds it; warm reuses only the immutable wheel. Identical previously held-out indices.','results':{}}
for g,row in hold['results'].items():
 runs={m:[] for m in methods};loops=10 if g in ('small','medium') else 1
 for turn in range(5):
  for m in (list(methods) if turn%2==0 else list(methods)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):values=[methods[m](n) for n in row['indices']]
   runs[m].append((time.perf_counter()-t)*1000/loops);assert values==row['primes']
 result['results'][g]={m:{'median_ms':statistics.median(x),'runs_ms':x} for m,x in runs.items()};print(g,{m:round(statistics.median(x),3) for m,x in runs.items()},flush=True)
(D/'cold_benchmark.json').write_text(json.dumps(result,indent=2));b.close();c.close()
