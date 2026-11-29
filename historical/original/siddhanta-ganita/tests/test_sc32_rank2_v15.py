import math,random,unittest
from bisect import bisect_right
from src.siddhanta_cakra.rank2_v15 import Rank2V15
from src.siddhanta_cakra.rank2_v14 import Rank2V14
from src.siddhanta_cakra.rank_reference import LehmerReference
MODES=('reverse','reverse_bitmap','reverse_cached','reverse_bitmap_cached')
class Rank2V15Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  N=5000000;b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  cls.ps=[i for i,v in enumerate(b) if v]
 def test_bounded_count(self):
  m=Rank2V15();self.addCleanup(m.close);rng=random.Random(1501)
  xs=list(range(64))+[83521,1000000,2000000,5000000]+rng.sample(range(100,5000001),35)
  for x in xs:
   for w in (30,210,2310,30030,510510,9699690):
    for e in (0,1,3):
     for s in MODES:self.assertEqual(m.count(x,w,extra=e,strategy=s),bisect_right(self.ps,x),(x,w,e,s))
 def test_reverse_closure(self):
  m=Rank2V15();self.addCleanup(m.close)
  for x in (10**8,10**9,10**10,10**11):
   for mode in MODES:
    _,s=m.count(x,wheel=9699690,stats=True,strategy=mode)
    self.assertGreater(s['omitted_seeds'],0)
    self.assertEqual(s['seed_cells'],2*(s['roots']+s['dependencies'])+s['omitted_seeds'])
 def test_independent_large_counts(self):
  m=Rank2V15();l=LehmerReference();self.addCleanup(m.close);self.addCleanup(l.close)
  for x in (10**8-1,932547131,7164382591,99999999977,10**11):
   expected=l.count(x)
   for mode in MODES:
    for w in (30,30030,9699690):self.assertEqual(m.count(x,w,strategy=mode),expected,(x,w,mode))
  self.assertEqual(m.count(10**11,strategy='reverse_cached'),4118054813)
 def test_rank(self):
  m=Rank2V15();self.addCleanup(m.close);rng=random.Random(1502)
  for n in [1,2,250,570,2350,100000,100001]+rng.sample(range(3,300000),80):
   for mode in MODES:self.assertEqual(m.nth(n,strategy=mode),self.ps[n-1],(n,mode))
 def test_boundary_and_fallback(self):
  m=Rank2V15();l=LehmerReference();self.addCleanup(m.close);self.addCleanup(l.close)
  for n in (123456789,4118054813):
   for mode in MODES:
    p=m.nth(n,strategy=mode);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1)
  for n in (0,-1,True,4118054814):
   for mode in MODES:
    with self.assertRaises(ValueError):m.nth(n,strategy=mode)
