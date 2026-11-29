import ctypes as C,random,unittest
from src.siddhanta_cakra.laya import Laya,MODES
from src.siddhanta_cakra.trikala import Trikala
from src.siddhanta_cakra.gati import Gati
from src.prime_classification import is_prime_bounded

def trace(n,t,e):
    a,b=2%n,t%n
    for bit in bin(e)[2:]:
        c=(a*b-t)%n
        a,b=(c,(b*b-2)%n) if bit=='1' else ((a*a-2)%n,c)
    return a

def chain(n,t,e,sign):
    s=(e&-e).bit_length()-1
    v=trace(n,t,e>>s)
    for left in range(s,-1,-1):
        if not left:return v==(2*sign)%n
        if v in (2,n-2):return sign==1
        if not v:return (sign==-1) if left==1 else (sign==1)
        if left==1:return False
        v=(v*v-2)%n

class SC23Tests(unittest.TestCase):
    def test_prefix_and_montgomery(self):
        r=random.Random(23001);z=Laya()
        ns=[r.getrandbits(64)|1 for _ in range(1500)]+list(range(19,200,2))+[2**64-i for i in range(1,100,2)]
        for n in ns:
            for t in (2,4,6,8,10,12,14,16):
                e=r.getrandbits(64) or 1
                for m in (0,1):self.assertEqual(z.lib.sc23_trace_probe(n,t,e,m),trace(n,t,e),(n,t,e,m))
            self.assertEqual(z.lib.sc23_power_probe(n),z.power_probe(n,7),n)
        z.close()
    def test_rhythm_implication_and_prime_equivalence(self):
        z=Laya();f=z.lib.sc23_rhythm_probe;f.argtypes=[C.c_uint64,C.c_uint,C.c_uint64,C.c_int];f.restype=C.c_int
        for n in range(19,400,2):
            p=is_prime_bounded(n)
            for t in (4,6,8,12,16):
                for e in (1,3,5,6,9,10,12,15,18,20,24,25,30,45,75,96):
                    for sign in (-1,1):
                        v=f(n,t,e,sign);old=chain(n,t,e,sign)
                        self.assertTrue(not v or old,(n,t,e,sign))
                        if p:self.assertEqual(bool(v),old,(n,t,e,sign))
        z.close()
    def test_power_rhythm(self):
        z=Laya();f=z.lib.sc23_power_rhythm_probe;f.argtypes=[C.c_uint64];f.restype=C.c_int
        for n in range(3,20000,2):
            v=f(n);old=z.power_probe(n,7);self.assertTrue(not v or old,n)
            if is_prime_bounded(n):self.assertEqual(v,1,n)
        z.close()
    def test_profiles(self):
        z=Laya();r=random.Random(23002);b=z.pack(list(range(5000))+[r.getrandbits(64) for _ in range(20000)]+[2**64-i for i in range(1,200)])
        ref=Trikala();old=ref.run_buffer(b,'conditional_chain');g=Gati();labels=g.run_buffer(b,'mr');g.close()
        for mode in MODES:
            v=z.run_buffer(b,mode);self.assertEqual(v,old,mode);self.assertEqual([x in (1,2) for x in v],[x==1 for x in labels],mode)
        z.close();ref.close()
