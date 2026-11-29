"""Fresh arbitrary ranks, matched public API without stats; stats separately.
Reference checks never enter the timed SC query. Immutable wheels warm.
"""
import json,random,statistics,time,platform,sys
from pathlib import Path
from src.siddhanta_cakra.rank2_v9 import Rank2V9
from src.siddhanta_cakra.rank2_v10 import Rank2V10
from src.siddhanta_cakra.rank2_v11 import Rank2V11
from src.siddhanta_cakra.rank_reference import LehmerReference
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-32';dest=D/'rank2-v11';r=random.Random(321112);a=Rank2V9();b=Rank2V10();c=Rank2V11();l=LehmerReference()
for m in (a,b,c):
 for w in (30030,510510,9699690):m.prepare(w)
prior=set()
for p in D.glob('rank*/*.json'):
 if p==dest/"holdout.json":continue
 try:
  z=json.loads(p.read_text());rs=z.get('results',{})
  if isinstance(rs,dict):
   for v in rs.values():
    if isinstance(v,dict):prior.update(n for n in v.get('indices',[]) if type(n) is int)
 except (ValueError,AttributeError):pass
report={'seed':321112,'platform':platform.platform(),'rounds':5,'method':'matched public nth API, no stats during timing; statistics collected separately; warm wheels; exact endpoints independently verified','results':{}}
if '--resume' in sys.argv:report=json.loads((dest/'holdout.json').read_text())
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,300),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 # Small-domain earlier runs may already cover most indices; guarantee fresh within this sample.
 pool=range(low,high);ns=[]
 if high<=1000:
  available=[n for n in pool if n not in prior];ns=r.sample(available if len(available)>=k else pool,k)
 else:
  while len(ns)<k:
   n=r.randrange(low,high)
   if n not in prior and n not in ns:ns.append(n)
 if '--resume' in sys.argv and name in report['results']:continue
 modes={'V9':a.nth,'V10':b.nth,'V11':c.nth,'Lehmer':l.nth}
 if name not in ('small','medium'):modes['V11_stream']=lambda n:c.nth(n,strategy='stream')
 runs={m:[] for m in modes};answers={};loops=30 if name=='small' else 3 if name=='medium' else 1
 for t in range(5):
  for m in (list(modes) if t%2==0 else list(modes)[::-1]):
   st=time.perf_counter()
   for _ in range(loops):v=[modes[m](n) for n in ns]
   runs[m].append((time.perf_counter()-st)*1000/loops);answers[m]=v
 assert all(v==answers['Lehmer'] for v in answers.values()),name
 st=time.perf_counter()
 for n,p in zip(ns,answers['V11']):assert l.count(p)==n and l.count(p-1)==n-1,(n,p)
 valtime=time.perf_counter()-st
 stats={}
 for m,func in [('V10',lambda n:b.nth(n,stats=True)),('V11',lambda n:c.nth(n,stats=True))]+([('V11_stream',lambda n:c.nth(n,stats=True,strategy='stream'))] if 'V11_stream' in modes else []):
  s=[func(n)[1] for n in ns];stats[m]={q:sum(x.get(q,0) for x in s) for q in ('calls','updates','one_chart','local_tests','small_route','fallback','tail_terms','local_marks')};stats[m]['peak_bytes']=max(x.get('peak_bytes',0) for x in s)
 report['results'][name]={'indices':ns,'primes':answers['V11'],'count':k,'fresh_vs_recorded_prior':sum(n not in prior for n in ns),'modes':{m:{'median_ms':statistics.median(v),'runs_ms':v,'stats':stats.get(m,{})} for m,v in runs.items()},'validation_seconds':valtime};(dest/'holdout.json').write_text(json.dumps(report,indent=2));print(name,{m:round(statistics.median(v),4) for m,v in runs.items()},stats,flush=True)
for m in (a,b,c,l):m.close()
