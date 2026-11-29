import unittest,random,math,bisect
from src.siddhanta_cakra.rank import Rank
from src.siddhanta_cakra.rank2_v2 import Rank2V2
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V2Tests(unittest.TestCase):
 def test_odd_chart_and_repair(self):
  r=Rank2V2();rng=random.Random(3202);N=1000000;b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  ps=[i for i,v in enumerate(b) if v]
  for x in list(range(200))+[rng.randrange(N+1) for _ in range(300)]+[p*p+d for p in (7,11,13,17,19,97,997) for d in (-1,0,1)]:
   for w in (30,210,2310):
    for compact in (False,True):self.assertEqual(r.count(x,w,compact=compact),bisect.bisect_right(ps,x),(x,w,compact))
  for n in list(range(1,201))+[250,570,2350]+[rng.randrange(1,len(ps)+1) for _ in range(150)]:
   for w in (30,210,2310):
    for m in ('reuse','compact','wide','adaptive','tight','tight_wide','tight_adaptive','balanced','balanced_tight'):self.assertEqual(r.nth(n,w,strategy=m),ps[n-1],(n,w,m))
 def test_large_and_limit(self):
  r=Rank2V2();l=LehmerReference();self.addCleanup(l.close)
  for n in (72192871,123456789,497868575,4118054813):
   p=r.nth(n,strategy='compact');self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1)
  self.assertEqual(r.count(10**11),4118054813)
  with self.assertRaises(ValueError):r.nth(4118054814,strategy='compact')
 def test_contract(self):
  r=Rank2V2()
  for n in (0,-1,True,1.2,10**11+1):
   with self.assertRaises(ValueError):r.nth(n)
  with self.assertRaises(ValueError):r.nth(250,0)
  with self.assertRaises(ValueError):r.nth(250,strategy='unknown')

 def test_reuse(self):
  a=Rank2V2();b=__import__('src.siddhanta_cakra.rank2_v1',fromlist=['Rank2V1']).Rank2V1()
  for n in (250,570,2350,271827,47186231,287354917):
   p,old=b.nth(n,stats=True)
   for m in ('reuse','compact'):
    q,s=a.nth(n,stats=True,strategy=m);self.assertEqual(p,q);self.assertEqual(old['calls'],s['calls']);self.assertEqual(old['updates'],s['updates']);self.assertLessEqual(s['map_positions'],s['map_positions']+s['map_reused'])
  self.assertGreater(a.nth(287354917,stats=True)[1]['map_reused'],0)
