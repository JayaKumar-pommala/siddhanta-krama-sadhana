import unittest,random,math
from src.siddhanta_cakra.rank2_v5 import Rank2V5,MODES
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V5Tests(unittest.TestCase):
 def test_bounded_rank(self):
  r=Rank2V5();rng=random.Random(3202574);N=1000000
  b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  ps=[i for i,v in enumerate(b) if v]
  ns=list(range(1,129))+[250,570,2350,9999,10000,10001]+[rng.randrange(1,len(ps)+1) for _ in range(150)]
  for n in ns:
   for w in (30,210,2310):
    for m in MODES:self.assertEqual(r.nth(n,w,strategy=m),ps[n-1],(n,w,m))
 def test_boundaries_and_endpoints(self):
  r=Rank2V5();l=LehmerReference();self.addCleanup(l.close)
  for n in (18,31,32,9999,10000,9999999,10000000,123456789,4118054813):
   for m in MODES:
    p,s=r.nth(n,stats=True,strategy=m);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1);self.assertEqual(s['one_chart'],s['calls']==1)
  for n in (0,-1,True,1.2,4118054814,10**11+1):
   with self.assertRaises(ValueError):r.nth(n)
  with self.assertRaises(ValueError):r.nth(250,strategy='invalid')
 def test_independence(self):
  r=Rank2V5();ns=[250,570,2350,999999,72192871];a=[r.nth(n) for n in ns];b=[r.nth(n) for n in ns[::-1]][::-1];self.assertEqual(a,b);self.assertEqual(a[:3],[1583,4139,20897])
