"""Matched arbitrary ranks, independent endpoint checks; modern controls separate."""
import ctypes as C,json,platform,random,statistics,time,sys
from pathlib import Path
from src.siddhanta_cakra.rank2_v11 import Rank2V11
from src.siddhanta_cakra.rank2_v12 import Rank2V12
from src.siddhanta_cakra.rank2_v13 import Rank2V13
from src.siddhanta_cakra.rank_reference import LehmerReference
R=Path(__file__).resolve().parents[1];D=R/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v13'
a=Rank2V11();b=Rank2V12();c=Rank2V13();l=LehmerReference();m=C.CDLL(str(R/'native/libscrankv12ref.so'));m.sc32_ref_init.restype=C.c_void_p;h=m.sc32_ref_init();m.sc32_ref_free.argtypes=[C.c_void_p];m.sc32_v12_ref_seeded.argtypes=[C.c_void_p,C.c_uint64,C.c_uint64,C.c_int,C.POINTER(C.c_uint64)];m.sc32_v12_ref_seeded.restype=C.c_int
est=c.lib.sc32_rank2_v9_estimate;est.argtypes=[C.c_uint64];est.restype=C.c_uint64
for v in (a,b,c):
 for w in (30030,510510,9699690):v.prepare(w)
def seeded(n,mode):
 out=C.c_uint64();x=est(n) if n>=32 else max(3,n*(3*n.bit_length()+2)//4);assert m.sc32_v12_ref_seeded(h,n,x,mode,C.byref(out));return out.value
seed=321319 if '--explore' in sys.argv else 321391;r=random.Random(seed);report={'seed':seed,'rounds':3,'platform':platform.platform(),'protocol':'Independent arbitrary scalar ranks; prepared immutable wheels and native reference tables; matched initial prediction for seeded references; median 3 alternating rounds, validation outside timing; no precomputed rank results.','results':{}}
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,50),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=r.sample(range(low,high),k)
 modes={'V11':a.nth,'V12':b.nth,'V12_primary':lambda n:b.nth(n,strategy='primary'),'V13_symmetric':c.nth,'V13_paired':lambda n:c.nth(n,strategy='symmetric_paired') if n>=100000 else c.nth(n),'Lehmer_matched':lambda n:seeded(n,0)}
 if name in ('small','medium'):modes.update({'Meissel_matched':lambda n:seeded(n,1),'Legendre_matched':lambda n:seeded(n,2)})
 modes['Lehmer']=l.nth
 times={key:[] for key in modes};ans={};loops=20 if name=='small' else 5 if name=='medium' else 1
 for i in range(3):
  for key in (list(modes) if i%2==0 else list(modes)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[modes[key](n) for n in ns]
   times[key].append((time.perf_counter()-t)*1000/loops);ans[key]=v
 ref=ans['Lehmer'];assert all(v==ref for v in ans.values()),name
 for n,p in zip(ns,ref):assert l.count(p)==n and l.count(p-1)==n-1
 stats={}
 for key,fn in [('V11',a.nth),('V12',b.nth),('V12_primary',lambda n,stats:b.nth(n,strategy='primary',stats=stats)),('V13_symmetric',c.nth),('V13_paired',lambda n,stats:c.nth(n,strategy='symmetric_paired',stats=stats) if n>=100000 else c.nth(n,stats=stats))]:
  vals=[fn(n,stats=True)[1] for n in ns];stats[key]={f:sum(v.get(f,0) for v in vals) for f in ('calls','updates','one_chart','tail_terms','tail_sources','tail_outputs','symmetric_terms','boundary_groups','fallback_calls')};stats[key]['peak_bytes']=max(v.get('peak_bytes',0) for v in vals)
 report['results'][name]={'indices':ns,'primes':ref,'modes':{key:{'median_ms':statistics.median(v),'runs_ms':v} for key,v in times.items()},'stats':stats}
 (D/('explore.json' if '--explore' in sys.argv else 'benchmark.json')).write_text(json.dumps(report,indent=2));print(name,{key:round(statistics.median(v),3) for key,v in times.items()},flush=True)
for v in (a,b,c,l):v.close()
m.sc32_ref_free(h)
