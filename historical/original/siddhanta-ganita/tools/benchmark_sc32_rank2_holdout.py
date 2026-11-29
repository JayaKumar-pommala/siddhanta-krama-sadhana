"""Fresh holdout of the frozen adaptive R2 profile, versus unchanged references."""
import json, random, statistics, time, platform
from pathlib import Path
from src.siddhanta_cakra.rank2 import Rank2
from src.siddhanta_cakra.rank import Rank
from src.siddhanta_cakra.rank_reference import LehmerReference
root=Path(__file__).resolve().parents[1];dest=root/'shared/dossiers/siddhanta-cakra/cycle-32/rank2/holdout.json';rng=random.Random(3202351)
a=Rank2();b=Rank();t=time.perf_counter();l=LehmerReference();setup=(time.perf_counter()-t)*1000
report={'seed':3202351,'rounds':5,'platform':platform.platform(),'lehmer_setup_ms':setup,'results':{}}
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,30),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4)]:
 ns=[rng.randrange(low,high) for _ in range(k)];modes={'SC32-R':lambda n:b.nth(n,210,True),'R2_auto':lambda n:a.nth(n,stats=True),'Lehmer':lambda n:(l.nth(n),{})};runs={m:[] for m in modes};vals={};counts={};loops=10 if name=='small' else 1
 for turn in range(5):
  for m in (list(modes) if turn%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[modes[m](n) for n in ns]
   runs[m].append((time.perf_counter()-t)*1000/loops);vals[m]=[x[0] for x in v];counts[m]={c:sum(x[1].get(c,0) for x in v) for c in ('calls','updates','local_span','local_marks')};counts[m].update({c:max(x[1].get(c,0) for x in v) for c in ('peak_cells','peak_bytes')})
 assert vals['SC32-R']==vals['R2_auto']==vals['Lehmer'];t=time.perf_counter()
 for n,p in zip(ns,vals['R2_auto']):assert l.count(p)==n and l.count(p-1)==n-1
 report['results'][name]={'indices':ns,'primes':vals['R2_auto'],'count':k,'modes':{m:{'median_ms':statistics.median(v),'runs_ms':v,'stats':counts[m]} for m,v in runs.items()},'validation_seconds':time.perf_counter()-t};dest.write_text(json.dumps(report,indent=2));print(name,{m:round(statistics.median(v),3) for m,v in runs.items()},flush=True)
l.close()
