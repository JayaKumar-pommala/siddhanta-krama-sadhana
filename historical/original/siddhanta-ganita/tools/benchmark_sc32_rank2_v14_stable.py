"""Confirm conservative hybrid on another fresh workload; large ranks delegate to V13."""
import json,random,time,statistics
from pathlib import Path
from src.siddhanta_cakra.rank2_v13 import Rank2V13
from src.siddhanta_cakra.rank2_v14 import Rank2V14
from src.siddhanta_cakra.rank_reference import LehmerReference
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v14';a=Rank2V13();b=Rank2V14();l=LehmerReference();r=random.Random(32149173);out={'seed':32149173,'protocol':'Five alternating warm scalar rounds, independent endpoint checks outside timing; stable delegates larger ranks to V13.','results':{}}
for e in (a,b):
 for w in (30030,510510,9699690):e.prepare(w)
for name,lo,hi,k in [('small',1,1000,50),('medium',1000,100000,150),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=r.sample(range(lo,hi),k);methods={'V13':a.nth,'V14_stable':lambda n:b.nth(n,strategy='stable')};ts={k:[] for k in methods};ans={};loops=20 if name=='small' else 5 if name=='medium' else 1
 for i in range(5):
  for key in (list(methods) if i%2==0 else list(methods)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[methods[key](n) for n in ns]
   ts[key].append((time.perf_counter()-t)*1000/loops);ans[key]=v
 assert ans['V13']==ans['V14_stable'];ref=ans['V13']
 for n,p in zip(ns,ref):assert l.count(p)==n and l.count(p-1)==n-1
 out['results'][name]={'indices':ns,'primes':ref,'modes':{k:{'median_ms':statistics.median(v),'runs_ms':v} for k,v in ts.items()},'single_chart':sum(b.nth(n,strategy='stable',stats=True)[1].get('one_chart',0) for n in ns)}
 (D/'stable_benchmark.json').write_text(json.dumps(out,indent=2));print(name,{k:round(statistics.median(v),4) for k,v in ts.items()},flush=True)
for e in (a,b,l):e.close()
