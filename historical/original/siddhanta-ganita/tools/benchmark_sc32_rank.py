"""Random independent ranks, matched native outputs, no cross-query result cache."""
import json, random, time, statistics, platform, sys
from pathlib import Path
import sympy
from sympy.ntheory.generate import sieve
from src.siddhanta_cakra.rank import Rank
from src.siddhanta_cakra.rank_reference import LehmerReference
r=Rank();t=time.perf_counter();l=LehmerReference();setup=time.perf_counter()-t
rng=random.Random(320250570);result={'seed':320250570,'platform':platform.platform(),'python':sys.version,'sympy':sympy.__version__,'lehmer_setup_ms':setup*1000,'lehmer_base_bytes':(316228+1)*4+32768*64*4,'results':{}}
D=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-32/rank/benchmark.json'
for name,ns in [('small',[250,570]+[rng.randrange(1,1000) for _ in range(18)]),('medium',[rng.randrange(1000,100000) for _ in range(20)]),('large',[rng.randrange(100000,10000000) for _ in range(12)]),('very_large',[rng.randrange(10000000,100000000) for _ in range(8)]),('extended',[rng.randrange(100000000,500000000) for _ in range(3)])]:
 modes={'wheel0':lambda n:r.nth(n,0,True),'wheel30':lambda n:r.nth(n,30,True),'wheel210':lambda n:r.nth(n,210,True),'wheel2310':lambda n:r.nth(n,2310,True),'bracket210':lambda n:r.nth(n,210,True,'bracket'),'lehmer':lambda n:(l.nth(n),{})}
 times={k:[] for k in modes};vals={};counts={};loops=5 if name=='small' else 1
 for turn in range(3):
  for k in (list(modes) if turn%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):res=[modes[k](n) for n in ns]
   times[k].append((time.perf_counter()-t)*1000/loops);vals[k]=[v[0] for v in res];counts[k]={c:sum(v[1].get(c,0) for v in res) for c in ('calls','updates','local_tests')};counts[k]['peak_cells']=max(v[1].get('peak_cells',0) for v in res)
 # Independent exact ranks checked at both sides of the returned value.
 assert all(v==vals['lehmer'] for v in vals.values()); t=time.perf_counter()
 for n,p in zip(ns,vals['wheel210']):assert l.count(p)==n and l.count(p-1)==n-1
 validation=time.perf_counter()-t
 # SymPy direct nth reference on 3 independent ranks per stratum. Clear its global sieve before each query.
 st=[];sample=[]
 for n,p in list(zip(ns,vals['wheel210']))[:3]:
  sieve._reset();t=time.perf_counter();v=int(sympy.prime(n));st.append((time.perf_counter()-t)*1000);assert v==p;sample.append({'n':n,'p':p,'sympy_ms':st[-1]})
 result['results'][name]={'indices':ns,'primes':vals['wheel210'],'count':len(ns),'modes':{k:{'median_ms':statistics.median(v),'runs_ms':v,'stats':counts[k]} for k,v in times.items()},'independent_validation_seconds':validation,'sympy_sample':sample}
 D.write_text(json.dumps(result,indent=2));print(name,len(ns),{k:round(statistics.median(v),3) for k,v in times.items()},'sympy',st,flush=True)
l.close()
