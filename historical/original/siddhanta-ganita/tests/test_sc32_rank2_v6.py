import unittest, random, math
from src.siddhanta_cakra.rank2_v6 import Rank2V6,MODES
from src.siddhanta_cakra.rank2_v5 import Rank2V5
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V6Tests(unittest.TestCase):
 def test_reciprocal(self):
  r=Rank2V6();g=random.Random(3202674)
  for _ in range(20000):
   x=g.getrandbits(64);d=g.randrange(1,2**32)|1
   self.assertEqual(r.lib.sc32_rank2_v6_div_probe(x,d),x//d)
   self.assertEqual(r.lib.sc32_rank2_v6_div_probe(d,d),1)
  for d in (1,3,5,7,2311,30029,510509,2**32-1):
   for x in (0,1,d-1,d,d+1,2**32,10**11,2**64-1):self.assertEqual(r.lib.sc32_rank2_v6_div_probe(x,d),x//d)
 def test_exact_counts(self):
  r=Rank2V6();g=random.Random(3202675);N=500000
  b=bytearray(b'\1')*(N+1);b[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if b[p]:b[p*p::p]=b'\0'*((N-p*p)//p+1)
  ns=list(range(0,32))+[g.randrange(N+1) for _ in range(100)];want={x:sum(b[:x+1]) for x in ns}
  for w in (30,210,2310):
   for x in ns:
    for m in MODES:self.assertEqual(r.count(x,w,strategy=m),want[x],(x,w,m))
  for w in (30030,510510):
   for x in ns[:12]+ns[-12:]:
    for m in MODES:self.assertEqual(r.count(x,w,strategy=m),want[x],(x,w,m))
 def test_rank_and_boundary(self):
  r=Rank2V6();v=Rank2V5();g=random.Random(3202676)
  ns=[1,2,18,31,32,250,570,2350,9999,10000,10001]+[g.randrange(1,80000) for _ in range(100)]
  for n in ns:
   p=v.nth(n)
   for w in (30,210,2310):
    for m in MODES:self.assertEqual(r.nth(n,w,strategy=m),p,(n,w,m))
  l=LehmerReference();self.addCleanup(l.close)
  for n in (72192871,123456789,4118054813):
   for m in ('auto','retire','last_reader','word_all'):
    p,s=r.nth(n,stats=True,strategy=m);self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1);self.assertEqual(s['one_chart'],s['calls']==1)
  # Explicit modular wrap boundary (initial high counts > 2^32).
  for w in (30,210,2310,30030,510510):self.assertEqual(r.count(10**11,w,strategy='word_all'),4118054813)
  for n in (0,-1,True,1.2,4118054814,10**11+1):
   with self.assertRaises(ValueError):r.nth(n)
 def test_retirement_accounting(self):
  r=Rank2V6();v=Rank2V5()
  for n in (250,570,2350,123456789):
   p,b=v.nth(n,stats=True,wheel=2310)
   for m in ('retire','last_reader','word_all'):
    q,s=r.nth(n,2310,True,m);self.assertEqual(p,q);self.assertEqual(s['updates']+s['retired_updates'],b['updates'])
