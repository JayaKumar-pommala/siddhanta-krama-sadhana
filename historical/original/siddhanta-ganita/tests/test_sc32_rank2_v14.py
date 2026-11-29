import math,random,unittest
from bisect import bisect_right
from src.siddhanta_cakra.rank2_v14 import Rank2V14
from src.siddhanta_cakra.rank2_v13 import Rank2V13
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V14Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  N=4194304;b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  cls.ps=[i for i,v in enumerate(b) if v]
 def test_small_count(self):
  m=Rank2V14();self.addCleanup(m.close);r=random.Random(1401)
  for x in list(range(100))+[289,83521,4194304]+r.sample(range(100,4194305),200):
   for w in (30,210,2310,30030):self.assertEqual(m.small_symmetric_count(x,w),bisect_right(self.ps,x),(x,w))
 def test_exhaustive_small_rank(self):
  m=Rank2V14();self.addCleanup(m.close)
  for n in range(1,100001):self.assertEqual(m.nth(n),self.ps[n-1],n)
 def test_sparse_and_cached_counts(self):
  m=Rank2V14();self.addCleanup(m.close);r=random.Random(1402)
  for x in list(range(40))+r.sample(range(100,4194305),40):
   for w in (30,210,2310,30030,510510,9699690):
    for e in (0,1,3):
     for s in ('sparse','vector','group2','quotient_cache'):self.assertEqual(m.count(x,w,extra=e,strategy=s),bisect_right(self.ps,x),(x,w,e,s))
 def test_large_counts(self):
  a=Rank2V13();m=Rank2V14();self.addCleanup(a.close);self.addCleanup(m.close);r=random.Random(1403)
  for x in [10**11]+r.sample(range(10**8,10**11),4):
   for w in (30,30030,9699690):
    v=a.count(x,w)
    for s in ('sparse','vector','group2','quotient_cache'):self.assertEqual(m.count(x,w,strategy=s),v,(x,w,s))
  self.assertEqual(m.count(10**11),4118054813)
 def test_boundary(self):
  m=Rank2V14();l=LehmerReference();self.addCleanup(m.close);self.addCleanup(l.close)
  for n in (250,570,2350,100001,123456789,4118054813):
   p=m.nth(n);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1)
  for n in (0,-1,True,4118054814):
   with self.assertRaises(ValueError):m.nth(n)
