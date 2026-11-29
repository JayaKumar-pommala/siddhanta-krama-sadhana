import unittest, random, math, bisect
from src.siddhanta_cakra.rank2_v3 import Rank2V3
from src.siddhanta_cakra.rank2_v2 import Rank2V2
from src.siddhanta_cakra.rank_reference import LehmerReference
MODES=('control','grouped','snapshots','combined','grouped_early','combined_early','grouped_late','combined_late')
class Rank2V3Tests(unittest.TestCase):
 def test_counts_and_ranks(self):
  r=Rank2V3(); rng=random.Random(3202464); N=1000000
  b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  ps=[i for i,v in enumerate(b) if v]
  xs=list(range(100))+[rng.randrange(N+1) for _ in range(150)]+[p*p+d for p in (7,11,13,17,19,97,997) for d in (-1,0,1)]
  for x in xs:
   for w in (30,210,2310):
    for m in MODES:self.assertEqual(r.count(x,w,strategy=m),bisect.bisect_right(ps,x),(x,w,m))
  for n in list(range(1,101))+[250,570,2350]+[rng.randrange(1,len(ps)+1) for _ in range(100)]:
   for w in (30,210,2310):
    for m in MODES:self.assertEqual(r.nth(n,w,strategy=m),ps[n-1],(n,w,m))
 def test_actual_reuse(self):
  r=Rank2V3();v=Rank2V2()
  for n in (724046061,287354917,72192871):
   p,old=v.nth(n,stats=True);q,s=r.nth(n,stats=True,strategy='combined_late');self.assertEqual(p,q);self.assertEqual(old['calls'],s['calls']);self.assertEqual(old['updates'],s['updates']+s['reused_cells']);self.assertGreater(s['group_cells'],s['group_runs'])
  self.assertGreater(r.nth(724046061,stats=True,strategy='combined_late')[1]['reused_cells'],0)
 def test_boundaries(self):
  r=Rank2V3();l=LehmerReference();self.addCleanup(l.close)
  for n in (123456789,1105347891,4118054813):
   for m in ('grouped_late','combined_late'):
    p=r.nth(n,strategy=m);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1)
  self.assertEqual(r.count(10**11),4118054813)
  with self.assertRaises(ValueError):r.nth(4118054814)
  for n in (0,-1,True,1.2,10**11+1):
   with self.assertRaises(ValueError):r.nth(n)
  with self.assertRaises(ValueError):r.nth(250,0)
  with self.assertRaises(ValueError):r.nth(250,strategy='unknown')
