import unittest,random,math
from src.siddhanta_cakra.vyapaka import Vyapaka
from src.prime_classification import is_prime_bounded
class SC29Tests(unittest.TestCase):
 def test_intersection(self):
  m=Vyapaka();self.addCleanup(m.close)
  for a in range(1,32):
   for b in range(1,32):
    for L in (0,1,2,5,17,31,100,1000):
     want=not any((p-1)%a==0 and ((p-1)%b==0 or (p+1)%b==0) for p in range(2,L+1))
     self.assertEqual(m.lib.sc29_crt_probe(a,b,L),want,(a,b,L))
 def test_fresh_and_structured(self):
  m=Vyapaka();self.addCleanup(m.close);r=random.Random(29)
  ns=[r.getrandbits(64) for _ in range(20000)]+[2**64-1,2**64-59,4294967291**2,124134067,181602691,178076491]
  for f in (2**12*3**8,2**10*5**7,2**7*3**5*7**4,3**12*5**6,2**28):
   for sign in (-1,1):ns.extend(r.randrange(1,2**64//f)*f+sign for _ in range(1500))
  base=m.run(ns,'baseline');a,c=m.run(ns,'smooth',True);b=m.run(ns,'post')
  self.assertGreater(c['power_exact']+c['trace_exact'],0)
  self.assertEqual(a,b)
  self.assertEqual(a,m.run(ns,'shared'))
  for n,x,y in zip(ns,a,base):
   self.assertTrue(x==y or x==1 and y==2,(n,x,y));
   if x in (1,2):self.assertTrue(is_prime_bounded(n),n)

 def test_composition(self):
  m=Vyapaka();self.addCleanup(m.close);r=random.Random(2903)
  def trace(t,e,n):
   a,b=2,t%n
   for _ in range(e):a,b=b,(t*b-a)%n
   return a%n
  for _ in range(5000):
   n=r.randrange(100,2**64)|1;t=r.randrange(n);a=r.randrange(1,20);b=r.randrange(1,20)
   v=trace(t,a,n);self.assertEqual(m.lib.sc29_compose_probe(n,v,b),trace(t,a*b,n))
