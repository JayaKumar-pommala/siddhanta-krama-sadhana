"""V11 independent small rank oracle and dense late-correction tests."""
import math,random,unittest
from src.siddhanta_cakra.rank2_v11 import Rank2V11,SMALL_MODES
from src.siddhanta_cakra.rank_reference import LehmerReference
class Rank2V11Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  # Verification only. Not used by the SC kernel or during timed queries.
  N=4194304;mark=bytearray(b'\1')*(N+1);mark[:2]=b'\0\0'
  for p in range(2,math.isqrt(N)+1):
   if mark[p]:mark[p*p::p]=b'\0'*((N-p*p)//p+1)
  cls.primes=[i for i,v in enumerate(mark) if v]
 def test_small_counts(self):
  from bisect import bisect_right
  m=Rank2V11();self.addCleanup(m.close);r=random.Random(1132)
  xs=list(range(200))+[30,210,2310,30030,4194304]+[r.randrange(4194305) for _ in range(200)]
  for x in xs:
   want=bisect_right(self.primes,x)
   for w in (30,210,2310,30030):
    for fast in (False,True):self.assertEqual(m.small_count(x,w,fast),want,(x,w,fast))
 def test_small_ranks(self):
  m=Rank2V11();self.addCleanup(m.close);r=random.Random(1133)
  ns=list(range(1,1000))+[1000,2350,99999,100000]+[r.randrange(1000,100000) for _ in range(500)]
  for n in ns:
   for mode in SMALL_MODES:self.assertEqual(m.small(n,SMALL_MODES[mode],None),self.primes[n-1],(n,mode))
  # Exhaustively check the chosen medium-rank profile.
  for n in range(1000,100001):self.assertEqual(m.nth(n),self.primes[n-1],n)
 def test_stream(self):
  m=Rank2V11();l=LehmerReference();self.addCleanup(m.close);self.addCleanup(l.close);r=random.Random(1134)
  for w in (30,2310,30030,510510,9699690):
   for x in (100000,123456789,r.randrange(10**8,10**10),10**11):
    self.assertEqual(m.count(x,w,strategy='stream'),l.count(x))
  for n in (250,570,2350,1234567,72839177,123456789,4118054813):
   p=m.nth(n,strategy='stream');self.assertEqual(l.count(p),n);self.assertEqual(l.count(p-1),n-1)
 def test_public(self):
  m=Rank2V11();self.addCleanup(m.close)
  for n in (1,2,18,250,570,2350,999,1000,99999,100000):
   p,s=m.nth(n,stats=True);self.assertEqual(p,self.primes[n-1]);self.assertTrue(s['small_route']);self.assertLessEqual(s['calls'],1)
  for n in (0,-1,True,1.1,4118054814):
   with self.assertRaises(ValueError):m.nth(n)
