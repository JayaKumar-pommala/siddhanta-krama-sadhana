"""Matched arbitrary independent rank queries; exact reference checks untimed."""
import json,random,time,statistics,platform,sys
from pathlib import Path
from src.siddhanta_cakra.rank import Rank
from src.siddhanta_cakra.rank2 import Rank2
from src.siddhanta_cakra.rank_reference import LehmerReference
root=Path(__file__).resolve().parents[1];dest=root/'shared/dossiers/siddhanta-cakra/cycle-32/rank2/benchmark.json'
r=Rank();q=Rank2();t=time.perf_counter();l=LehmerReference();setup=time.perf_counter()-t
rng=random.Random(3202350);report={'seed':3202350,'rounds':3,'platform':platform.platform(),'python':sys.version,'lehmer_setup_ms':setup*1000,'results':{}}
old=json.loads((root/'shared/dossiers/siddhanta-cakra/cycle-32/rank/benchmark.json').read_text())
def run(name,ns):
 modes={'SC32-R':lambda n:r.nth(n,210,True),'compressed':lambda n:q.nth(n,210,True,'compressed'),'local':lambda n:q.nth(n,210,True,'local'),'wide':lambda n:q.nth(n,210,True,'wide'),'guided210':lambda n:q.nth(n,210,True,'guided'),'guided30':lambda n:q.nth(n,30,True,'guided'),'guided2310':lambda n:q.nth(n,2310,True,'guided'),'Lehmer':lambda n:(l.nth(n),{})}
 times={k:[] for k in modes};vals={};counts={};loops=10 if max(ns)<1000 else 1
 for turn in range(3):
  for k in (list(modes) if turn%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):res=[modes[k](n) for n in ns]
   times[k].append((time.perf_counter()-t)*1000/loops);vals[k]=[v[0] for v in res]
   counts[k]={c:sum(v[1].get(c,0) for v in res) for c in ('calls','updates','local_tests','local_span','local_marks','local_attempts')};counts[k].update({c:max(v[1].get(c,0) for v in res) for c in ('peak_cells','peak_bytes')})
 assert all(v==vals['Lehmer'] for v in vals.values());t=time.perf_counter()
 for n,p in zip(ns,vals['guided210']):assert l.count(p)==n and l.count(p-1)==n-1
 report['results'][name]={'indices':ns,'primes':vals['guided210'],'count':len(ns),'modes':{k:{'median_ms':statistics.median(v),'runs_ms':v,'stats':counts[k]} for k,v in times.items()},'validation_seconds':time.perf_counter()-t}
 dest.write_text(json.dumps(report,indent=2));print(name,len(ns),{k:round(statistics.median(v),3) for k,v in times.items()},flush=True)
for name,ns in [('small',[250,570]+[rng.randrange(1,1000) for _ in range(18)]),('medium',[2350]+[rng.randrange(1000,100000) for _ in range(19)]),('large',[rng.randrange(100000,10000000) for _ in range(12)]),('very_large',[rng.randrange(10000000,100000000) for _ in range(8)]),('extended',[rng.randrange(100000000,500000000) for _ in range(4)])]:run(name,ns)
# Same earlier benchmark ranks as an independent reproducibility set, no reuse across queries.
for name in ('very_large','extended'):run('prior_'+name,old['results'][name]['indices'])
l.close()
