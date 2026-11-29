import random, unittest
from src.siddhanta_cakra.trikala import Trikala, MODES
from src.siddhanta_cakra.gati import Gati

def power_oracle(n, mode):
    if n < 3 or n % 2 == 0: return -1
    if mode in (0,5,6): return int(pow(2,n-1,n)==1)
    e=(n-1)//2;sign=1 if n%8 in (1,7) else n-1
    if mode in (1,3):return int(pow(2,e,n)==sign)
    s=(e&-e).bit_length()-1;d=e>>s
    vs=[pow(2,d<<i,n) for i in range(s+1)]
    return int(vs[-1]==sign and all(y!=1 or x in (1,n-1) for x,y in zip(vs,vs[1:])))

class SC22Tests(unittest.TestCase):
    def test_power_state_equivalence(self):
        r=random.Random(22003);z=Trikala()
        ns=list(range(3,12000,2))+[r.getrandbits(64)|1 for _ in range(6000)]+[2**64-i for i in range(1,200,2)]
        for n in ns:
            for mode in range(8):self.assertEqual(z.power_probe(n,mode),power_oracle(n,mode),(n,mode))
        z.close()
    def test_predecessor_composite(self):
        z=Trikala();n=561 # 2^280=1 but 2^35=263, then 166,67,1; nontrivial square root of 1
        self.assertEqual(z.power_probe(n,0),1);self.assertEqual(z.power_probe(n,1),1)
        for mode in (2,4,7):self.assertEqual(z.power_probe(n,mode),0)
        z.close()
    def test_full_profiles(self):
        r=random.Random(22004);z=Trikala();g=Gati()
        ns=list(range(3000))+[r.getrandbits(64) for _ in range(20000)]+[2**64-i for i in range(1,200)]
        b=z.pack(ns);ref=g.run_buffer(b,'mr');old=g.run_buffer(b,'extra_power')
        for mode in MODES:
            out=z.run_buffer(b,mode)
            self.assertEqual([x in (1,2) for x in out],[x==1 for x in ref],mode)
            self.assertEqual(out,old,mode)
        z.close();g.close()
    def test_coverage(self):
        for B in (1021,2000,10000):
            z=Trikala(B);g=Gati(B);ns=[B*B+i for i in range(-100,101)]+[0,1,2,61,1021,2**64-59]
            for mode in ('conditional_chain','adaptive_chain','chain_shared'):
                self.assertEqual(z.run(ns,mode),g.run(ns,'extra_power'))
            z.close();g.close()
    def test_input_contract(self):
        z=Trikala();self.assertEqual(z.run([]),b'');self.assertEqual(z.run([0,1,2,3,4]),b'\x03\x03\x01\x01\x00')
        with self.assertRaises(OverflowError):z.run([2**64])
        with self.assertRaises(ValueError):z.power_probe(-1,0)
        self.assertEqual(z.power_probe(2,0),-1);z.close()
