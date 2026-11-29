import unittest,random
from math import gcd,prod
from array import array
from src.siddhanta_cakra.micro import Micro,MODES
from src.siddhanta_cakra.maha import Maha
from src.prime_classification import is_prime_bounded
class SC20Tests(unittest.TestCase):
 def test_layout_equivalence(self):
  m=Micro(layout=None);rng=random.Random(20001);W=prod((2,3,5,7,11,13,17,19,23,29,31))
  for n in list(range(10000))+[rng.getrandbits(64) for _ in range(10000)]:
   expected=gcd(n,W)==1
   for k in range(8):self.assertEqual(bool(m.lib.sc20_support_probe(m.handle,n,k)),expected,(n,k))
  m.close()
 def test_all_profiles(self):
  r=random.Random(20002);m=Micro(layout=None);ns=list(range(20000))+[r.getrandbits(64) for _ in range(10000)]+[2**64-i for i in range(1,100)]
  b=m.pack(ns);base=m.run_buffer(b,'sc19_raw')
  for mode in MODES:
   out=m.run_buffer(b,mode)
   if mode in ('gmp_raw','mr_raw'):self.assertEqual([x in (1,2) for x in out],[x in (1,2) for x in base])
   else:self.assertEqual(out,base,mode)
  self.assertEqual([x in (1,2) for x in base],[is_prime_bounded(n) for n in ns]);m.close()
 def test_buffer_contract(self):
  m=Micro(layout=None);self.assertEqual(m.run_buffer(array('Q')),b'');self.assertEqual(m.run_buffer(array('Q',[0,1,2,3,4])),b'\x03\x03\x01\x01\x00')
  for a in (b'12345678',array('I',[1,2]),array('q',[1,-1]),memoryview(array('Q',[1,2])).toreadonly()):
   with self.assertRaises(ValueError):m.run_buffer(a)
  with self.assertRaises(OverflowError):m.run([2**64])
  with self.assertRaises(OverflowError):m.run([-1])
  m.close()
  with self.assertRaises(RuntimeError):m.run([3])
 def test_coverage_bounds(self):
  for B in (1021,2000,10000):
   m=Micro(B);base=Maha(B);ns=[B*B+i for i in range(-100,101)]+[1021,1023,1031,2**64-59]
   self.assertEqual(m.run(ns),base.run(ns));m.close();base.close()

 def test_selected_layouts(self):
  ns=[0,2,3,10007,10009,2**64-59,2**64-1,1000000007];a=Micro(layout=None);ref=a.run(ns,'sc19_raw')
  for k in range(8):
   m=Micro(layout=k);self.assertEqual(m.run(ns),ref);self.assertLess(m.table_bytes,a.table_bytes)
   with self.assertRaises(RuntimeError):m.run(ns,next(name for name,v in MODES.items() if v==10+(k+1)%8))
   m.close()
  a.close()
