"""Independent count-only diagnostic; distinct from nth rank query latency."""
import ctypes as C,json,time,statistics
from pathlib import Path
from src.siddhanta_cakra.rank2_v12 import Rank2V12
from src.siddhanta_cakra.rank2_v13 import Rank2V13
from src.siddhanta_cakra.rank_reference import LehmerReference
R=Path(__file__).resolve().parents[1];D=R/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v13';m=Rank2V12();v13=Rank2V13();l=LehmerReference();dll=C.CDLL(str(R/'native/libscrankv12ref.so'));dll.sc32_ref_init.restype=C.c_void_p;h=dll.sc32_ref_init();dll.sc32_ref_free.argtypes=[C.c_void_p];f=dll.sc32_v12_ref_count;f.argtypes=[C.c_void_p,C.c_uint64,C.c_int,C.POINTER(C.c_uint64)];f.restype=C.c_int
import sympy

for z in (m,v13):
 for w in (30030,510510,9699690):z.prepare(w)
report={}
for x in (271849,1934789,7931759,83492761,932547131,7164382591,91822715133):
 expected=l.count(x);methods={'V12':lambda:m.count(x,wheel=30030 if x<10**8 else 510510 if x<10**10 else 9699690),'V13_symmetric':lambda:v13.count(x,wheel=30030 if x<10**8 else 510510 if x<10**10 else 9699690),'Lehmer':lambda:l.count(x)}
 if x<=4194304:methods['V13_fixed_chart']=lambda:v13.count(x,strategy='small')
 def call(k):
  out=C.c_uint64();assert f(h,x,k,C.byref(out));return out.value
 if x<=10**8:methods['Meissel']=lambda:call(1)
 if x<=10**7:methods['Legendre']=lambda:call(2)
 if x<=10**8:methods['SymPy_primepi']=lambda:int(sympy.primepi(x))
 row={}
 for k,fn in methods.items():
  ts=[]
  for _ in range(3):
   if k=="SymPy_primepi":sympy.core.cache.clear_cache()
   t=time.perf_counter();v=fn();ts.append((time.perf_counter()-t)*1000);assert v==expected,(x,k,v,expected)
  row[k]={'median_ms':statistics.median(ts),'runs_ms':ts}
 report[str(x)]={'pi':expected,'modes':row};print(x,expected,{k:round(v['median_ms'],4) for k,v in row.items()},flush=True)
(D/'count_benchmark.json').write_text(json.dumps(report,indent=2));m.close();v13.close();l.close();dll.sc32_ref_free(h)
