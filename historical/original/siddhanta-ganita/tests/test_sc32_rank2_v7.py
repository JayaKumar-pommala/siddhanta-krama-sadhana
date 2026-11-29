import unittest,random,math
from src.siddhanta_cakra.rank2_v7 import Rank2V7,MODES
from src.siddhanta_cakra.rank2_v6 import Rank2V6
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V7Tests(unittest.TestCase):
 def test_exact_counts(self):
  a=Rank2V7();r=random.Random(3202774);N=300000
  b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  ns=list(range(32))+[r.randrange(N+1) for _ in range(100)]
  for x in ns:
   want=sum(b[:x+1])
   for w in (30,210,2310):
    for m in MODES:self.assertEqual(a.count(x,w,strategy=m),want,(x,w,m))
  for w in (30030,510510):
   for x in ns[:8]+ns[-8:]:
    for m in MODES:self.assertEqual(a.count(x,w,strategy=m),sum(b[:x+1]),(x,w,m))
 def test_rank_profiles(self):
  a=Rank2V7();v=Rank2V6();r=random.Random(3202775)
  for n in [1,2,18,31,32,250,570,2350,99999,100000]+[r.randrange(1,1000000) for _ in range(100)]:
   want=v.nth(n)
   for w in (30,210,2310):
    for m in MODES:self.assertEqual(a.nth(n,w,strategy=m),want,(n,w,m))
 def test_large_and_boundaries(self):
  a=Rank2V7();l=LehmerReference();self.addCleanup(l.close)
  for n in (72192871,123456789,4118054813):
   for m in MODES:
    p,s=a.nth(n,stats=True,strategy=m);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1);self.assertEqual(s['one_chart'],s['calls']==1)
  for w in (30,210,2310,30030,510510):self.assertEqual(a.count(10**11,w,strategy='word_tail'),4118054813)
  for n in (0,-1,True,1.2,4118054814,10**11+1):
   with self.assertRaises(ValueError):a.nth(n)
 def test_tail_accounting(self):
  a=Rank2V7();v=Rank2V6()
  for x in (1000000,10**9,10**11):
   p,b=v.count(x,2310,True);q,s=a.count(x,2310,True,'word_tail');self.assertEqual(p,q);self.assertGreater(s['tail_rows'],0);self.assertLess(s['updates'],b['updates']);self.assertEqual(s['tail_terms'],s['tail_groups'])
