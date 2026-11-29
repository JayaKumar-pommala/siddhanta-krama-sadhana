import unittest,random,math,bisect,ctypes as C
from src.siddhanta_cakra.rank2_v4 import Rank2V4,MODES
from src.siddhanta_cakra.rank2_v3 import Rank2V3
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V4Tests(unittest.TestCase):
 def test_bounded_ranks(self):
  r=Rank2V4();rng=random.Random(3202474);N=1000000
  b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  ps=[i for i,v in enumerate(b) if v]
  ns=list(range(1,101))+[250,570,2350,9999,10000,10001]+[rng.randrange(1,len(ps)+1) for _ in range(100)]
  for n in ns:
   for w in (30,210,2310):
    for m in MODES:self.assertEqual(r.nth(n,w,strategy=m),ps[n-1],(n,w,m))
 def test_high_anchors(self):
  r=Rank2V4();l=LehmerReference();self.addCleanup(l.close);rng=random.Random(3202475)
  f=r.lib.sc32_rank2_v4_anchor_probe;f.argtypes=[C.c_uint64,C.c_int,C.c_uint64,C.POINTER(C.c_uint64),C.POINTER(C.c_uint64)];f.restype=C.c_int
  checks=0
  for x in [3,49,121,169,2310,10000,999983]+[rng.randrange(10000,10000000) for _ in range(50)]+[100000000000]:
   for mode in (1,2,3):
    for i in (0,1,2,5,11):
     q=C.c_uint64();v=C.c_uint64()
     if f(x,mode,i,C.byref(q),C.byref(v)):
      self.assertEqual(v.value,l.count(q.value),(x,mode,i));checks+=1
  self.assertGreater(checks,800)
 def test_boundary_and_independence(self):
  r=Rank2V4();l=LehmerReference();self.addCleanup(l.close)
  for n in (250,570,2350,72192871,123456789,724046061,2744902566,4118054813):
   for m in ('anchor','pilot_half','pilot4_tight'):
    p,s=r.nth(n,stats=True,strategy=m);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1)
  for n in (0,-1,True,1.2,4118054814,10**11+1):
   with self.assertRaises(ValueError):r.nth(n)
  with self.assertRaises(ValueError):r.nth(250,strategy='invalid')
  self.assertEqual(r.nth(570),4139)
