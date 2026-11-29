"""Fresh scalar rank holdout; independent endpoint checks outside timing."""
import json,random,time,statistics,platform,argparse
from pathlib import Path
from src.siddhanta_cakra.rank2_v14 import Rank2V14
from src.siddhanta_cakra.rank2_v15 import Rank2V15
from src.siddhanta_cakra.rank2_v16 import Rank2V16
from src.siddhanta_cakra.rank_reference import LehmerReference
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v16'
ap=argparse.ArgumentParser();ap.add_argument("--seed",type=int,default=32163183);args=ap.parse_args()
a=Rank2V14();b=Rank2V16();l=LehmerReference();rng=random.Random(args.seed)
profiles=('reverse_cached','bidirectional','bidirectional_envelope','bidirectional_grouped','bidirectional_uncached','bidirectional_split')
report={'seed':args.seed,'protocol':'Seven rotated warm scalar rounds; all experimental profiles delegate small ranks <=100000 to V14 stable in this rank workload; stats and independent verification outside timing; sum of group medians.', 'platform':platform.platform(),'results':{}}
for e in (a,b):
 for w in (30030,510510,9699690):e.prepare(w)
for name,lo,hi,k in [('small',1,1000,30),('medium',1000,100000,50),('large',100001,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=rng.sample(range(lo,hi),k)
 methods={'V14_stable':lambda n,stats=False:a.nth(n,stats=stats,strategy='stable')}
 for p in profiles:methods[p]=lambda n,stats=False,p=p:b.nth(n,stats=stats,strategy='stable' if n<=100000 else p)
 times={key:[] for key in methods};answers={};loops=30 if name=='small' else 10 if name=='medium' else 1
 for i in range(7):
  order=list(methods);order=order[i:]+order[:i]
  for key in order:
   t=time.perf_counter()
   for _ in range(loops):got=[methods[key](n) for n in ns]
   times[key].append((time.perf_counter()-t)*1000/loops);answers[key]=got
 ref=answers['V14_stable'];assert all(v==ref for v in answers.values())
 for n,p in zip(ns,ref):assert l.count(p)==n and l.count(p-1)==n-1,(n,p)
 modes={}
 for key,fn in methods.items():
  ss=[fn(n,True)[1] for n in ns]
  fields=('calls','updates','roots','dependencies','omitted_seeds','dependency_scans','basis_marks','early_rows','seed_cells','symmetric_terms')
  modes[key]={'median_ms':statistics.median(times[key]),'runs_ms':times[key],'totals':{f:sum(s.get(f,0) for s in ss) for f in fields},'peak_bytes':max(s.get('peak_bytes',0) for s in ss),'one_chart':sum(s.get('calls',0)==1 for s in ss)}
 report['results'][name]={'indices':ns,'primes':ref,'modes':modes}
 (D/'benchmark.json').write_text(json.dumps(report,indent=2));print(name,{k:round(v['median_ms'],5) for k,v in modes.items()},flush=True)
for e in (a,b,l):e.close()
