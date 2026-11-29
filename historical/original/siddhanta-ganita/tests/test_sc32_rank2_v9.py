import ctypes as C,itertools,math,random,unittest
from src.siddhanta_cakra.rank2_v9 import Rank2V9
from src.siddhanta_cakra.rank2_v8 import Rank2V8,WHEELS
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V9Tests(unittest.TestCase):
 def test_virtual_wheel(self):
  a=Rank2V9();self.addCleanup(a.close);f=a.lib.sc32_rank2_v9_wheel_probe;f.argtypes=[C.c_void_p,C.c_uint64,C.c_int];f.restype=C.c_uint64;r=random.Random(3202992)
  ps=(2,3,5,7,11,13,17,19,23,29,31)
  for w in WHEELS:
   h=a.prepare(w);k=WHEELS[w]+2
   for e in range(4):
    terms=[(math.prod(t),(-1)**j) for j in range(k+e+1) for t in itertools.combinations(ps[:k+e],j)]
    for x in [0,1,2,3,23,29,31,w-1,w,w+1,10**11,2**64-1]+[r.getrandbits(64) for _ in range(25)]:self.assertEqual(f(h,x,e),sum(s*(x//d) for d,s in terms),(w,e,x))
 def test_counts(self):
  a=Rank2V9();self.addCleanup(a.close);r=random.Random(3202993);N=150000;b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  for x in list(range(40))+[r.randrange(N+1) for _ in range(40)]:
   want=sum(b[:x+1])
   for w in WHEELS:
    for e in range(4):
     self.assertEqual(a.count(x,w,extra=e),want,(x,w,e))
     if e:self.assertEqual(a.count(x,w,extra=e,window=True),want,(x,w,e,'window'))
 def test_ranks(self):
  a=Rank2V9();self.addCleanup(a.close);b=Rank2V8();self.addCleanup(b.close);r=random.Random(3202994)
  for n in [1,2,18,31,32,250,570,2350,99999]+[r.randrange(1,1000000) for _ in range(35)]:
   want=b.nth(n)
   for w in (30030,510510,9699690):
    for e in range(1,4):
     for strategy in ('virtual','window'):self.assertEqual(a.nth(n,w,strategy=strategy,extra=e),want,(n,w,e,strategy))
   self.assertEqual(a.nth(n),want)
 def test_boundaries_selector(self):
  a=Rank2V9();self.addCleanup(a.close);l=LehmerReference();self.addCleanup(l.close)
  for n in (72192871,123456789,4118054813):
   for strategy in ('auto','warm_auto','guarded','warm_guarded','window_auto'):
    p,s=a.nth(n,stats=True,strategy=strategy);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1);self.assertEqual(s['one_chart'],s['calls']==1)
  for e in range(4):
   self.assertEqual(a.count(10**11,9699690,extra=e),4118054813)
   if e:self.assertEqual(a.count(10**11,9699690,extra=e,window=True),4118054813)
  for n in (0,-1,True,1.2,4118054814,10**11+1):
   with self.assertRaises(ValueError):a.nth(n)
