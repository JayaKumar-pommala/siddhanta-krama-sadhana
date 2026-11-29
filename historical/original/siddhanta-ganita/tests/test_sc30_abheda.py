import unittest, random, math
from src.siddhanta_cakra.abheda import Abheda
from src.prime_classification import is_prime_bounded

class SC30Tests(unittest.TestCase):
 def setUp(self):
  self.m=Abheda();self.addCleanup(self.m.close)
 def test_intersection(self):
  m=self.m;r=random.Random(30)
  for n in range(67,1200,2):
   aa=[a for a in range(1,n) if (n-1)%a==0];bb=[b for b in range(1,n+2) if (n+1)%b==0]
   for _ in range(8):
    a,b=r.choice(aa),r.choice(bb);L=math.isqrt(n)
    ps=[p for p in range(3,L+1,2) if (p-1)%a==0 and ((p-1)%b==0 or (p+1)%b==0)]
    self.assertEqual(m.lib.sc30_exclusion_probe(n,a,b,0),int(not ps))
    v=m.lib.sc30_exclusion_probe(n,a,b,4)
    if v==1:self.assertTrue(all(n%p for p in ps))
    if v==-1:self.assertFalse(is_prime_bounded(n))
 def test_support(self):
  m=self.m;lib=m.lib;r=random.Random(3001)
  # For each accepted support, verify the weaker exponent of every claimed prime power cannot annihilate any component.
  def check(n,A,E,fn):
   self.assertEqual(E%A,0)
   for p in (2,3,5,7):
    a=1;b=1
    while A%(a*p)==0:a*=p
    while E%(b*p)==0:b*=p
    if a>1:self.assertEqual(math.gcd(fn(E//(b//a*p)),n),1,(n,A,E,p))
  for n in [i for i in range(67,5000,2) if math.gcd(i,210)==1]+[r.randrange(2**63,2**64)|1 for _ in range(8000)]:
   if math.gcd(n,210)!=1:continue
   # Explicit equivalent schedule (independent of the native chart encoding).
   p=3 if n%3==1 and n%4==3 else 0
   t=3 if n%3==2 else 5 if n%5==4 and n%4==1 else 7 if n%7==6 and n%4==1 else 0
   A=lib.sc30_power_probe(n,p)
   self.assertEqual(bool(A),bool(lib.sc27_power_probe(n,p,1)))
   if A:check(n,A,n-1,lambda e:pow(2,e,n)-1)
   x=r.randrange(2,9);sign=r.choice((-1,1));B=lib.sc30_trace_probe(n,2*x,sign,t)
   self.assertEqual(bool(B),bool(lib.sc25_trace_probe(n,2*x,n//2+1,sign,t,1)))
   # Independent Python binary trace ladder for the order witnesses.
   def trace(e):
    a,b=2,2*x
    for bit in bin(e)[2:]:
     c=(a*b-2*x)%n
     a,b=(c,(b*b-2)%n) if bit=='1' else ((a*a-2)%n,c)
    return a-2
   if B:check(n,B,n+1,trace)
 def test_profiles(self):
  m=self.m;r=random.Random(3002)
  ns=[r.getrandbits(64) for _ in range(30000)]+[0,1,2,3,2**64-1,2**64-59,4294967291**2,124134067,181602691,178076491]
  for f in (2**12*3**8,2**10*5**7,2**7*3**5*7**4,3**12*5**6,2**28):
   for sign in (-1,1):ns.extend(r.randrange(1,2**64//f)*f+sign for _ in range(2000))
  base=m.run(ns,'baseline')
  for mode in ('observed','positions','remaining'):
   a,c=m.run(ns,mode,True)
   for n,x,y in zip(ns,a,base):
    self.assertTrue(x==y or x==1 and y==2 or x==0 and y==2,(n,x,y,mode))
    if x in (1,2):self.assertTrue(is_prime_bounded(n),n)
   print(mode,c,flush=True)

 def test_example(self):
  n=16903183035824078849
  self.assertEqual(self.m.lib.sc30_power_probe(n,0),65536)
  self.assertEqual(self.m.lib.sc30_trace_probe(n,4,-1,3),1062882)
  self.assertEqual(self.m.lib.sc30_exclusion_probe(n,65536,1062882,0),1)
  self.assertEqual(self.m.run([n],'observed'),b'\x01')
  self.assertTrue(is_prime_bounded(n))
 def test_modern_reference(self):
  from src.siddhanta_cakra.abheda_reference import Reference,REF
  ref=Reference();self.addCleanup(ref.close);r=random.Random(3004)
  ns=list(range(1025))+[r.getrandbits(64) for _ in range(15000)]+[2**64-1,2**64-59,4294967291**2,16903183035824078849,124134067,181602691,178076491]
  labels=[is_prime_bounded(n) for n in ns];buf=ref.pack(ns)
  for k in REF:
   out=ref.reference(buf,k)
   self.assertEqual([v in (1,2) for v in out],labels)
