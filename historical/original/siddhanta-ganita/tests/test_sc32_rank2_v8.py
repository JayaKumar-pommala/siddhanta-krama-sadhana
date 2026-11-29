import itertools,math,random,unittest
from src.siddhanta_cakra.rank2_v8 import Rank2V8,WHEELS
from src.siddhanta_cakra.rank2_v7 import Rank2V7
from src.siddhanta_cakra.rank_reference import LehmerReference

class Rank2V8Tests(unittest.TestCase):
 def test_wheel_rank(self):
  a=Rank2V8();self.addCleanup(a.close);r=random.Random(3202884)
  for w in WHEELS:
   h=a.prepare(w);ps=[p for p in (2,3,5,7,11,13,17,19) if w%p==0]
   terms=[(math.prod(p),(-1)**k) for k in range(len(ps)+1) for p in itertools.combinations(ps,k)]
   xs=[0,1,2,3,63,64,65,127,128,129,w-1,w,w+1,2*w-1,2*w,2*w+1,10**11,2**64-1]+[r.getrandbits(64) for _ in range(200)]
   for x in xs:self.assertEqual(a.lib.sc32_rank2_v8_wheel_probe(h,x),sum(s*(x//d) for d,s in terms),(w,x))
 def test_exact_counts(self):
  a=Rank2V8();self.addCleanup(a.close);r=random.Random(3202885);N=300000
  b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  xs=list(range(40))+[r.randrange(N+1) for _ in range(100)]
  for x in xs:
   want=sum(b[:x+1])
   for w in WHEELS:self.assertEqual(a.count(x,w),want,(x,w))
 def test_rank_profiles(self):
  a=Rank2V8();self.addCleanup(a.close);b=Rank2V7();r=random.Random(3202886)
  ns=[1,2,18,31,32,250,570,2350,99999,100000]+[r.randrange(1,1000000) for _ in range(100)]
  for n in ns:
   want=b.nth(n)
   for w in WHEELS:self.assertEqual(a.nth(n,w,strategy='folded'),want,(n,w))
  a.close();self.assertEqual(a.nth(2350),20897)
 def test_large_boundaries(self):
  a=Rank2V8();self.addCleanup(a.close);l=LehmerReference();self.addCleanup(l.close)
  for n in (72192871,123456789,4118054813):
   for w in (30030,510510,9699690):
    p,s=a.nth(n,w,True,'folded');self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1);self.assertEqual(s['one_chart'],s['calls']==1)
  for w in WHEELS:self.assertEqual(a.count(10**11,w),4118054813)
  for n in (0,-1,True,1.2,4118054814,10**11+1):
   with self.assertRaises(ValueError):a.nth(n)
