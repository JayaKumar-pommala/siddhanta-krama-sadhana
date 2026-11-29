"""Fresh matched rank/count comparison. No modern reference in SC runtime."""
import ctypes as C, json, random, statistics, time, platform, shutil
from pathlib import Path
from src.siddhanta_cakra.rank2_v13 import Rank2V13
from src.siddhanta_cakra.rank2_v14 import Rank2V14
from src.siddhanta_cakra.rank_reference import LehmerReference
R=Path(__file__).resolve().parents[1];D=R/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v14';D.mkdir(parents=True,exist_ok=True)
a=Rank2V13();b=Rank2V14();l=LehmerReference();m=C.CDLL(str(R/'native/libscrankv12ref.so'));m.sc32_ref_init.restype=C.c_void_p;h=m.sc32_ref_init();m.sc32_ref_free.argtypes=[C.c_void_p];m.sc32_v12_ref_seeded.argtypes=[C.c_void_p,C.c_uint64,C.c_uint64,C.c_int,C.POINTER(C.c_uint64)];m.sc32_v12_ref_seeded.restype=C.c_int
m.sc32_v12_ref_count.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64)];m.sc32_v12_ref_count.restype=C.c_int
est=b.lib.sc32_rank2_v9_estimate;est.argtypes=[C.c_uint64];est.restype=C.c_uint64
for v in (a,b):
 for w in (30030,510510,9699690):v.prepare(w)
def seeded(n,mode):
 out=C.c_uint64();x=est(n) if n>=32 else max(3,n*(3*n.bit_length()+2)//4);assert m.sc32_v12_ref_seeded(h,n,x,mode,C.byref(out));return out.value
def refcount(x,mode):
 out=C.c_uint64();assert m.sc32_v12_ref_count(h,x,mode,C.byref(out));return out.value
def times(methods,ns,loops=1,rounds=5):
 ts={k:[] for k in methods};ans={}
 for j in range(rounds):
  for k in (list(methods) if j%2==0 else list(methods)[::-1]):
   t=time.perf_counter()
   for _ in range(loops):v=[methods[k](n) for n in ns]
   ts[k].append((time.perf_counter()-t)*1000/loops);ans[k]=v
 return {k:{'median_ms':statistics.median(v),'runs_ms':v} for k,v in ts.items()},ans
r=random.Random(32141971);report={'seed':32141971,'platform':platform.platform(),'protocol':'Five alternating rounds, prepared immutable wheels and independent modern reference tables, scalar public APIs, exact endpoint validation outside timing, no answer cache. Matched references use same predictor.','results':{}}
for name,lo,hi,k in [('small',1,1000,50),('medium',1000,100000,150),('large',100000,10000000,16),('very_large',10000000,100000000,8),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=r.sample(range(lo,hi),k);methods={'V13':a.nth,'V14':b.nth,'Lehmer_matched':lambda n:seeded(n,0)}
 if name in ('small','medium'):methods.update({'Meissel_matched':lambda n:seeded(n,1),'Legendre_matched':lambda n:seeded(n,2)})
 else:methods.update({s:lambda n,s=s:b.nth(n,strategy=s) for s in ('sparse','vector','quotient_cache')})
 t,ans=times(methods,ns,loops=20 if name=='small' else 5 if name=='medium' else 1);ref=ans['V13'];assert all(v==ref for v in ans.values())
 for n,p in zip(ns,ref):assert l.count(p)==n and l.count(p-1)==n-1,(n,p)
 stats={}
 for key,fn in [('V13',a.nth),('V14',b.nth)]+([] if name in ('small','medium') else [('sparse',lambda n,stats:b.nth(n,strategy='sparse',stats=stats))]):
  vs=[fn(n,stats=True)[1] for n in ns];stats[key]={f:sum(v.get(f,0) for v in vs) for f in ('calls','updates','one_chart','tail_terms','retired_coordinates','fallback_calls')};stats[key]['peak_bytes']=max(v.get('peak_bytes',0) for v in vs)
 report['results'][name]={'indices':ns,'primes':ref,'modes':t,'stats':stats};(D/'benchmark.json').write_text(json.dumps(report,indent=2));print(name,{k:round(v['median_ms'],4) for k,v in t.items()},flush=True)
cr={}
for x in (271849,1934789,4194304,7931759,83492761,932547131,7164382591,91822715133):
 w=30030 if x<10**8 else 510510 if x<10**10 else 9699690
 methods={'V13':lambda x:a.count(x,w),'V14':b.count,'Lehmer':lambda x:refcount(x,0)}
 if x<=4194304:methods['V13_fixed']=lambda x:a.small_count(x,30030)
 if x<=10**8:methods['Meissel']=lambda x:refcount(x,1)
 if x<=10**7:methods['Legendre']=lambda x:refcount(x,2)
 t,ans=times(methods,[x],loops=100 if x<10**7 else 10 if x<10**9 else 1);assert all(v==ans['Lehmer'] for v in ans.values());cr[str(x)]={'pi':ans['Lehmer'][0],'modes':t};(D/'count_benchmark.json').write_text(json.dumps(cr,indent=2));print('count',x,{k:round(v['median_ms'],4) for k,v in t.items()},flush=True)
for v in (a,b,l):v.close()
m.sc32_ref_free(h)
