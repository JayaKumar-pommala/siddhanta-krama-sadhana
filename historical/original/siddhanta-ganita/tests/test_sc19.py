import unittest,random
from src.siddhanta_cakra.maha import Maha,MODES,predecessor_pass
from src.siddhanta_cakra.determination import Determination,trace_value
from src.prime_classification import primes_through,is_prime_bounded
from src.prime_dual_certificates import jacobi
from math import gcd
class SC19Tests(unittest.TestCase):
 def test_trace_arithmetic(self):
  r=random.Random(19001);e=Maha()
  for bits in (11,32,63,64,65,128,256):
   for _ in range(300):
    n=r.getrandbits(bits)|1|(1<<(bits-1));t=r.randrange(2,130);k=r.randrange(1,n+1)
    v=trace_value(t,k,n)
    for mode in (0,2,3):self.assertEqual(e.trace(n,t,k,mode),v,(n,t,k,mode))
  e.close()
 def test_predecessor_prime_necessity(self):
  for n in primes_through(10000):
   if n<=131:continue
   for x in (2,3,4,5,7,11):
    chi=jacobi(x*x-1,n);sign=jacobi(2*(x+1),n)
    self.assertTrue(predecessor_pass(n,2*x,(n-chi)//2,sign),(n,x))
 def test_all_profiles(self):
  r=random.Random(19);ns=list(range(-1,20000))+[r.randrange(10**8,2**64) for _ in range(12000)]
  a=Determination();b=Maha();baseline=a.run(ns,'rotated_native')
  self.assertEqual(b.run(ns,'short'),baseline)
  strong=b.run(ns,'chain');self.assertEqual(strong,b.run(ns,'montgomery_chain'));self.assertEqual(strong,b.run(ns,'gmp_chain'));self.assertEqual(strong,b.run(ns,'fused'));self.assertEqual(strong,b.run(ns,'fused_trace_first'));self.assertEqual(strong,b.run(ns,'split_wheel'));self.assertEqual(strong,b.run(ns,'split_fused'))
  for n,v,w in zip(ns,baseline,strong):
   self.assertFalse(w in (1,2) and v not in (1,2));self.assertEqual(w in (1,2),is_prime_bounded(n))
  a.close();b.close()
 def test_split_wheel(self):
  for r in range(6678671):
   a=r%7429;b=r%899
   self.assertEqual(gcd(r,6678671)==1,gcd(min(a,7429-a),7429)==1 and gcd(min(b,899-b),899)==1)
 def test_word_boundary(self):
  a=Determination();b=Maha();ns=[2**64-i for i in range(1,100)]+[2**64+1,2**64+13]
  for mode in MODES:self.assertEqual([x in (1,2) for x in b.run(ns,mode)],[is_prime_bounded(n) for n in ns])
  a.close();b.close()
 def test_nontrivial_square_root_exclusion(self):
  # Explicit witness: V1=7 mod 15, V2=2 mod 15, but 7 is neither ±2.
  self.assertEqual(trace_value(7,2,15),2)
  self.assertFalse(predecessor_pass(15,7,2,1))
