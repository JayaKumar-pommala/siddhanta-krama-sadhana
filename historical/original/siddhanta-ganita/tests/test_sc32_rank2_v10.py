"""V10 exact row pairing and common-tail quotient transformations."""
import math,random,unittest
from src.siddhanta_cakra.rank2_v10 import Rank2V10
from src.siddhanta_cakra.rank2_v9 import Rank2V9
from src.siddhanta_cakra.rank_reference import LehmerReference
PROFILES=('control','shared','paired','combined','shared_direct','combined_direct','guarded_pair','guarded_combined')
class Rank2V10Tests(unittest.TestCase):
 def test_independent_counts(self):
  a=Rank2V10();self.addCleanup(a.close);r=random.Random(1032);N=250000;b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  for n in [0,1,2,3,23,29,31,49,121,169,529,10000,250000]+[r.randrange(3,N+1) for _ in range(24)]:
   c=sum(b[:n+1])
   for w in (30,2310,30030,9699690):
    for extra in (0,1,3):
     for mode in PROFILES:self.assertEqual(a.count(n,w,extra=extra,strategy=mode),c,(n,w,extra,mode))
 def test_large_counts_and_rank(self):
  a=Rank2V10();b=Rank2V9();self.addCleanup(a.close);self.addCleanup(b.close);r=random.Random(1033)
  for w in (30,210,2310,30030,510510,9699690):
   for x in (123456789,r.randrange(10**8,10**10),10**11):
    want=4118054813 if x==10**11 else b.count(x,w,extra=1,window=True)
    for mode in PROFILES:self.assertEqual(a.count(x,w,extra=1,strategy=mode),want,(x,w,mode))
  for n in (18,250,570,2350,1234567,72839177,123456789,4118054813):
   want=b.nth(n)
   for mode in PROFILES:self.assertEqual(a.nth(n,strategy=mode),want,(n,mode))
 def test_shared_and_paired_paths_exercised(self):
  a=Rank2V10();self.addCleanup(a.close)
  p,c=a.nth(123456789,stats=True,strategy='combined_direct');self.assertEqual(p,2543568463);self.assertGreater(c['shared_terms'],0);self.assertGreater(c['paired_rows'],0);self.assertEqual(c['transform_cells'],0);self.assertGreaterEqual(c['paired_sources'],2*c['paired_cells'])
  for n in (0,-1,True,1.1,4118054814):
   with self.assertRaises(ValueError):a.nth(n)
