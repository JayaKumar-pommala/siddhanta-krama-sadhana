import math,random,unittest
from src.siddhanta_cakra.sammiti import Sammiti
from src.prime_classification import is_prime_bounded

class SC31Tests(unittest.TestCase):
 def setUp(self):
  self.m=Sammiti();self.addCleanup(self.m.close)
 def test_complementary_intervals(self):
  rng=random.Random(3101);count=0;improvements=0
  for n in range(3,3000,2):
   aa=[i for i in range(1,n) if (n-1)%i==0];bb=[i for i in range(1,n+2) if (n+1)%i==0]
   for _ in range(12):
    A,B=rng.choice(aa),rng.choice(bb);M=math.lcm(A,B,2);r=n%M
    self.assertEqual(r*r%M,1%M)
    for floor in (2,61):
     a=floor+1+(1-(floor+1))%M
     b=floor+1+(r-(floor+1))%M
     # Independently enumerate actual complementary pairs above the floor.
     pairs=[(p,n//p) for p in range(floor+1,math.isqrt(n)+1) if n%p==0 and n//p>floor and {p%M,(n//p)%M}<={1%M,r}]
     for cap in (0,4):
      v=self.m.lib.sc31_exclusion_probe(n,A,B,cap,floor)
      if v==1:self.assertFalse(pairs,(n,A,B,cap,floor))
      if v==-1:self.assertTrue(pairs,(n,A,B,cap,floor))
      if a*b>n:self.assertEqual(v,1)
      count+=1
     if self.m.lib.sc31_exclusion_probe(n,A,B,0,2)==1 and self.m.lib.sc30_exclusion_probe(n,A,B,0)==0:improvements+=1
  self.assertGreater(improvements,0);print('symmetry interval checks',count,'strict improvements',improvements)
 def test_machine_word_boundaries(self):
  for n in (2**64-3,2**64-59,2**63+1,2**63-1,4294967291**2):
   for A,B in ((1,1),(n-1,n+1),(1,n+1),(n-1,1),(2,2)):
    v=self.m.lib.sc31_exclusion_probe(n,A,B,4,2)
    # hypothetical supports: not proof for n without order verification;
    # independently test interval consistency rather than primality.
    M=math.lcm(A,B,2);r=n%M;a=M+1;b=r if r>1 else M+1
    if a*b>n:self.assertEqual(v,1)
  self.assertEqual(self.m.lib.sc31_exclusion_probe(2**64-1,1,1,0,2),-2)
 def test_profiles(self):
  rng=random.Random(3102);ns=[rng.getrandbits(64) for _ in range(30000)]+list(range(1025))+[2**64-1,2**64-59,4294967291**2,124134067,181602691,178076491]
  for A,B in [(2**18,3**12),(3**12,2**18),(2**18,5**8),(2**18,7**7)]:
   M=A*B;first=1+A*((-2*pow(A,-1,B))%B);ns.extend(first+M*rng.randrange(1,(2**64-first)//M) for _ in range(2000))
  labels=[is_prime_bounded(n) for n in ns]
  for mode in ('symmetry','positions','remaining'):
   out,c=self.m.run(ns,mode,True);self.assertEqual([x in (1,2) for x in out],labels);print(mode,c)
