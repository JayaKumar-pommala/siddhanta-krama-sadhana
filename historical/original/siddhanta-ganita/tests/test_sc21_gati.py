import unittest,random
from array import array
from src.siddhanta_cakra.gati import Gati,MODES
from src.siddhanta_cakra.micro import Micro
from src.prime_classification import is_prime_bounded
class SC21Tests(unittest.TestCase):
 def test_all_profiles(self):
  r=random.Random(21022);g=Gati(policy=[i%2 for i in range(32)]);m=Micro();ns=list(range(3000))+[r.getrandbits(64) for _ in range(20000)]+[2**64-i for i in range(1,200)];buf=g.pack(ns);base=m.run_buffer(buf)
  for mode in MODES:
   out=g.run_buffer(buf,mode)
   if mode in ('gmp','mr'):self.assertEqual([x in (1,2) for x in out],[x in (1,2) for x in base])
   else:self.assertEqual(out,base,mode)
  g.close();m.close()
 def test_policy_and_probe(self):
  g=Gati();ns=g.pack([2,1000000007,1000000009,1000000007*1000000009,2**64-59]);b,p,t=g.probe(ns)
  self.assertEqual(b[0],255);self.assertEqual((p[1],t[1]),(1,1));self.assertEqual([bool(x and y) for x,y in zip(p[1:],t[1:])],[z==2 for z in g.run_buffer(ns)[1:]])
  for policy in ([0]*31,[2]*32):
   with self.assertRaises(ValueError):g.set_policy(policy)
  for policy in ([0]*32,[1]*32):
   g.set_policy(policy);self.assertEqual(g.run_buffer(ns,'adaptive'),g.run_buffer(ns,'power'))
  g.close()
 def test_coverage_and_boundaries(self):
  for B in (1021,2000,10000):
   g=Gati(B);m=Micro(B);ns=[B*B+i for i in range(-100,101)]+[37,41,43,47,53,59,61,37*1000000007,61*1000000007,2**64-1]
   for mode in ('extra_power','extra_trace','extra_mont_power','extra_ui_power'):self.assertEqual(g.run(ns,mode),m.run(ns))
   g.close();m.close()
 def test_buffer_contract(self):
  g=Gati();self.assertEqual(g.run_buffer(array('Q')),b'');self.assertEqual(g.run([0,1,2,3,4]),b'\x03\x03\x01\x01\x00')
  with self.assertRaises(ValueError):g.run_buffer(array('q',[1]))
  with self.assertRaises(OverflowError):g.run([2**64])
  g.close()
  with self.assertRaises(RuntimeError):g.run([3])

 def test_extra_support(self):
  import ctypes as C
  from math import gcd
  g=Gati();g.lib.sc21_support_probe.argtypes=[C.c_void_p,C.c_uint64];g.lib.sc21_support_probe.restype=C.c_int
  for n in range(190747):self.assertEqual(bool(g.lib.sc21_support_probe(g.handle,n)),gcd(n,1517*2021*190747)==1)
  g.close()
