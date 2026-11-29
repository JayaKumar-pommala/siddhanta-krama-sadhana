import math,random,unittest
from bisect import bisect_right
from src.siddhanta_cakra.rank2_v13 import Rank2V13
from src.siddhanta_cakra.rank2_v12 import Rank2V12
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V13Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  N=1000000;b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  cls.ps=[i for i,v in enumerate(b) if v]
 def test_bounded_count(self):
  m=Rank2V13();self.addCleanup(m.close);r=random.Random(1301)
  for x in list(range(40))+[49,121,529,841,961,1000000]+r.sample(range(100,1000000),40):
   for w in (30,210,2310,30030,510510,9699690):
    for e in (0,1,3):
     for k in ('symmetric','symmetric_paired'):self.assertEqual(m.count(x,w,extra=e,strategy=k),bisect_right(self.ps,x),(x,w,e,k))
 def test_bounded_rank(self):
  m=Rank2V13();self.addCleanup(m.close);r=random.Random(1302)
  for n in [1,2,18,250,570,2350,999,1000]+r.sample(range(1,len(self.ps)),200):
   for k in ('symmetric','symmetric_paired','auto'):self.assertEqual(m.nth(n,strategy=k),self.ps[n-1],(n,k))
 def test_symmetry_identity(self):
  # Explicit triples, independently check the rearrangement, including q=k and p=k.
  for x in (10000,20000,56789,100000,234567,999999):
   r=math.isqrt(x);cut=math.isqrt(r);ps=[p for p in self.ps if cut<p<=r]
   a=sum(1 for q in ps for p in ps if p>q and q*q*p<=x for k in ps if k>=q and q*p*k<=x)
   b=sum(sum(1 for p in ps if p>q and q*q*p<=x)+sum(2*sum(1 for k in ps if k>=p and q*p*k<=x)-1 for p in ps if p>q and q*p*p<=x) for q in ps)
   self.assertEqual(a,b)
 def test_large_count(self):
  m=Rank2V13();b=Rank2V12();self.addCleanup(m.close);self.addCleanup(b.close);r=random.Random(1303)
  for x in [10**11]+r.sample(range(10000000,10**11),8):
   for w in (30,30030,510510,9699690):
    a=m.count(x,w);self.assertEqual(a,b.count(x,w));self.assertEqual(a,m.count(x,w,strategy='symmetric_paired'))
  self.assertEqual(m.count(10**11),4118054813)
  for n in (0,-1,True,4118054814):
   with self.assertRaises(ValueError):m.nth(n)
 def test_boundary_and_fallback(self):
  m=Rank2V13();self.addCleanup(m.close);l=LehmerReference();self.addCleanup(l.close)
  p,s=m.nth(18,strategy='symmetric',stats=True);self.assertEqual(p,61);self.assertGreater(s['fallback_calls'],0)
  for n in (123456789,4118054813):
   p=m.nth(n);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1)
