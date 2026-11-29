"""Exact primary-only counts; independent test-only reference methods."""
import math,random,unittest
from bisect import bisect_right
from src.siddhanta_cakra.rank2_v12 import Rank2V12
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V12Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  N=1000000;m=bytearray(b'\1')*(N+1);m[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if m[p]:m[p*p::p]=b'\0'*((N-p*p)//p+1)
  cls.ps=[i for i,v in enumerate(m) if v]
 def test_counts(self):
  r=random.Random(32120);m=Rank2V12();self.addCleanup(m.close)
  xs=list(range(40))+[49,121,529,841,961,1000000]+r.sample(range(100,1000000),40)
  for x in xs:
   for w in (30,210,2310,30030,510510,9699690):
    for e in (0,1,3):
     for k in ('primary','tail','paired_primary'):self.assertEqual(m.count(x,w,extra=e,strategy=k),bisect_right(self.ps,x),(x,w,e,k))
 def test_rank(self):
  r=random.Random(32121);m=Rank2V12();self.addCleanup(m.close)
  for n in [1,2,18,250,570,2350,999,1000]+r.sample(range(1,len(self.ps)),200):
   for k in ('primary','tail','paired_primary','auto'):self.assertEqual(m.nth(n,strategy=k),self.ps[n-1],(n,k))
 def test_boundary(self):
  m=Rank2V12();l=LehmerReference();self.addCleanup(m.close);self.addCleanup(l.close)
  for w in (30,30030,510510,9699690):
   for k in ('primary','tail','paired_primary'):self.assertEqual(m.count(10**11,w,strategy=k),4118054813)
  for n in (10000001,123456789,500000000,4118054813):
   p=m.nth(n);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1)
  for n in (0,-1,True,4118054814):
   with self.assertRaises(ValueError):m.nth(n)
 def test_fallback(self):
  m=Rank2V12();self.addCleanup(m.close)
  # Rank 18 exercises real fallback; never use the retired anchor.
  p,s=m.nth(18,strategy='primary',stats=True);self.assertEqual(p,61)
  self.assertGreater(s['fallback_calls'],0);self.assertEqual(s['calls'],1+s['fallback_calls'])
  with self.assertRaises(ValueError):m.nth(4118054814,strategy='primary')
