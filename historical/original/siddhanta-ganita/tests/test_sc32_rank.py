import unittest, random, math
from src.siddhanta_cakra.rank import Rank
from src.siddhanta_cakra.rank_reference import LehmerReference

class RankTests(unittest.TestCase):
 def test_dense_and_random(self):
  # Independent bounded sieve used ONLY as an oracle.
  bound=1000000; b=bytearray(b'\1')*(bound+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(bound)+1):
   if b[p]:b[p*p::p]=b'\0'*((bound-p*p)//p+1)
  ps=[i for i,v in enumerate(b) if v];r=Rank();rng=random.Random(3201)
  for n in list(range(1,101))+[250,570]+[rng.randrange(1,len(ps)+1) for _ in range(100)]:
   for w in (0,30,210,2310):
    for t in ('secant','bracket'):
     self.assertEqual(r.nth(n,w,strategy=t),ps[n-1],(n,w,t))
  import bisect
  for x in list(range(100))+[rng.randrange(bound+1) for _ in range(100)]:
   for w in (0,30,210,2310):self.assertEqual(r.count(x,w),bisect.bisect_right(ps,x))
 def test_large_rank(self):
  r=Rank();l=LehmerReference();self.addCleanup(l.close)
  for n in (71543,1782973,72192871,123456789):
   p=r.nth(n);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1);self.assertEqual(l.nth(n),p)
 def test_contract(self):
  r=Rank();self.assertEqual(r.count(0),0);self.assertEqual(r.count(1),0)
  for n in (0,-1,True,1.2,10**11+1):
   with self.assertRaises(ValueError):r.nth(n)
  with self.assertRaises(ValueError):r.nth(250,17)
  with self.assertRaises(ValueError):r.nth(250,strategy='unknown')
