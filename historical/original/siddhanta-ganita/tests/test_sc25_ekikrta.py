import random, unittest
from src.siddhanta_cakra.ekikrta import Ekikrta, MODES
from src.siddhanta_cakra.samanvaya import Samanvaya
from src.siddhanta_cakra.gati import Gati
from src.prime_classification import is_prime_bounded
class SC25Tests(unittest.TestCase):
    def test_lookup(self):
        a=Ekikrta();self.addCleanup(a.close)
        for n in range(1023,121143,2):
            x=a.lib.sc25_lookup_probe(a.handle,n,0)
            self.assertEqual(x,a.lib.sc25_lookup_probe(a.handle,n,1))
            self.assertEqual(x,a.lib.sc25_lookup_probe(a.handle,n,2))
    def test_profiles(self):
        a=Ekikrta();b=Samanvaya();g=Gati();self.addCleanup(a.close);self.addCleanup(b.close);self.addCleanup(g.close)
        r=random.Random(251);ns=list(range(20000))+[r.getrandbits(64) for _ in range(50000)]+[2**64-i for i in range(1,200)]
        buf=a.pack(ns);old=b.run_buffer(buf,'seven');sync=b.run_buffer(buf,'sync')
        for m in MODES:self.assertEqual(a.run_buffer(buf,m),sync if m=='fused_no7' else old,m)
    def test_small_exact(self):
        a=Ekikrta(1021);g=Gati(1021);self.addCleanup(a.close);self.addCleanup(g.close)
        buf=a.pack(range(1000001));self.assertEqual(a.run_buffer(buf,'fused_small'),g.run_buffer(buf,'mr'))
    def test_montgomery_trace(self):
        a=Ekikrta();b=Samanvaya();self.addCleanup(a.close);self.addCleanup(b.close)
        # Sevenfold probe calls exactly the original sevenfold schedule.
        r=random.Random(252)
        for n in list(range(19,500,2))+[r.getrandbits(64)|1 for _ in range(1000)]:
            for t in (4,8,16):
                for e in (7,21,35,49,77,105):
                    for s in (-1,1):
                        ref=b.lib.sc24_trace_probe(n,t,e,s)
                        for prefix in (0,1):self.assertEqual(a.lib.sc25_trace_probe(n,t,e,s,7,prefix),ref,(n,t,e,s,prefix))
