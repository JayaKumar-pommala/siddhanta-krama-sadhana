"""Reference-only modern controls. SC query never imports these libraries.
Run from repo root after make -C native rank rank-reference rank-v12-reference.
Optional system primecount/primesieve libraries via ctypes; set PRIMECOUNT_LIB /
PRIMESIEVE_LIB to absolute library filenames. One thread, matched scalar calls.
"""
import ctypes as C,ctypes.util,os,json,random,time,statistics,platform,shutil,subprocess
from pathlib import Path
from src.siddhanta_cakra.rank2_v11 import Rank2V11
from src.siddhanta_cakra.rank2_v12 import Rank2V12
from src.siddhanta_cakra.rank_reference import LehmerReference
R=Path(__file__).resolve().parents[1];D=R/'shared/dossiers/siddhanta-cakra/cycle-32/rank2-v12';D.mkdir(exist_ok=True)
class Modern:
 def __init__(self):
  self.lib=C.CDLL(str(R/'native/libscrankv12ref.so'));self.lib.sc32_ref_init.restype=C.c_void_p;self.h=self.lib.sc32_ref_init();assert self.h
  self.lib.sc32_ref_free.argtypes=[C.c_void_p]
  self.lib.sc32_v12_ref_seeded.argtypes=[C.c_void_p,C.c_uint64,C.c_uint64,C.c_int,C.POINTER(C.c_uint64)];self.lib.sc32_v12_ref_seeded.restype=C.c_int
  self.lib.sc32_v12_ref_segmented.argtypes=[C.c_void_p,C.c_uint64,C.POINTER(C.c_uint64)];self.lib.sc32_v12_ref_segmented.restype=C.c_int
 def seeded(self,n,x,m):
  p=C.c_uint64();ok=self.lib.sc32_v12_ref_seeded(self.h,n,x,m,C.byref(p));return p.value if ok else None
 def segmented(self,n):
  p=C.c_uint64();ok=self.lib.sc32_v12_ref_segmented(self.h,n,C.byref(p));return p.value if ok else None
 def close(self):self.lib.sc32_ref_free(self.h)
def library(name):
 try:return C.CDLL(os.environ.get(name.upper()+'_LIB') or ctypes.util.find_library(name) or 'lib'+name+'.so')
 except OSError:return None
pc=library('primecount');ps=library('primesieve');optional={};availability={}
if pc:
 pc.primecount_set_num_threads.argtypes=[C.c_int];pc.primecount_set_num_threads(1);pc.primecount_nth_prime.argtypes=[C.c_int64];pc.primecount_nth_prime.restype=C.c_int64;optional['primecount_nth']=pc.primecount_nth_prime
if ps:
 ps.primesieve_set_num_threads.argtypes=[C.c_int];ps.primesieve_set_num_threads(1);ps.primesieve_nth_prime.argtypes=[C.c_int64,C.c_uint64];ps.primesieve_nth_prime.restype=C.c_uint64;optional['primesieve_nth']=lambda n:ps.primesieve_nth_prime(n,0)
availability={'primecount_library':bool(pc),'primesieve_library':bool(ps),'primecount_cli':shutil.which('primecount'),'primesieve_cli':shutil.which('primesieve')}
if pc:
 pc.primecount_version.restype=C.c_char_p;availability['primecount_version']=pc.primecount_version().decode()
import sympy
r=random.Random(321219);a=Rank2V11();b=Rank2V12();l=LehmerReference();m=Modern()
for z in (a,b):
 for w in (30030,510510,9699690):z.prepare(w)
est=b.lib.sc32_rank2_v9_estimate;est.argtypes=[C.c_uint64];est.restype=C.c_uint64
# For n<32 use existing SC integer scheduling expression, not an answer table.
def predict(n):return est(n) if n>=32 else max(3,n*(3*n.bit_length()+2)//4)
report={'seed':321219,'rounds':3,'platform':platform.platform(),'availability':availability,'sympy_version':sympy.__version__,'protocol':'same independent scalar ranks, warmed immutable setup; median 3 alternating rounds; validation separate; seeded controls share only V5 prediction, not counting or repair; reference enumeration only for small ranks','results':{}}
for name,low,high,k in [('small',1,1000,30),('medium',1000,100000,50),('large',100000,10000000,12),('very_large',10000000,100000000,6),('extended',100000000,500000000,4),('upper',500000000,4118054814,3)]:
 ns=r.sample(range(low,high),k);modes={'V11':a.nth,'V12':b.nth,'Lehmer':l.nth,'Lehmer_same_seed':lambda n:m.seeded(n,predict(n),0)}
 if name in ('small','medium'):modes.update({'Meissel_same_seed':lambda n:m.seeded(n,predict(n),1),'Legendre_same_seed':lambda n:m.seeded(n,predict(n),2),'segmented_enumeration':m.segmented})
 # SymPy is a library reference; restrict costly algorithm to small sample below.
 if name=='small':modes['SymPy']=lambda n:int(sympy.prime(n))
 modes.update({key:fn for key,fn in optional.items() if key!='primesieve_nth' or name in ('small','medium')})
 times={key:[] for key in modes};answers={};loops=15 if name=='small' else 2 if name=='medium' else 1
 for t in range(3):
  for key in (list(modes) if t%2==0 else list(modes)[::-1]):
   repeat=1 if key in ('SymPy','segmented_enumeration','primesieve_nth') else loops
   if key=='SymPy':sympy.core.cache.clear_cache()
   st=time.perf_counter()
   for _ in range(repeat):v=[modes[key](n) for n in ns]
   times[key].append((time.perf_counter()-st)*1000/repeat);answers[key]=v
 ref=answers['Lehmer'];assert all(v==ref for v in answers.values()),(name,[(key,v==ref) for key,v in answers.items()]);st=time.perf_counter()
 for n,p in zip(ns,ref):assert l.count(p)==n and l.count(p-1)==n-1
 ss={k:[fn(n,stats=True)[1] for n in ns] for k,fn in [('V11',a.nth),('V12',b.nth)]}
 report['results'][name]={'indices':ns,'primes':ref,'modes':{key:{'median_ms':statistics.median(v),'runs_ms':v} for key,v in times.items()},'stats':{key:{field:sum(x.get(field,0) for x in v) for field in ('calls','updates','tail_terms','tail_sources','one_chart','fallback_calls','discarded_anchor')} for key,v in ss.items()},'verification_seconds':time.perf_counter()-st}
 (D/'benchmark.json').write_text(json.dumps(report,indent=2));print(name,{key:round(statistics.median(v),3) for key,v in times.items()},flush=True)
for z in (a,b,l,m):z.close()
