import unittest,random
from src.siddhanta_cakra.bahu import Bahu,MODES
from src.siddhanta_cakra.ekikrta import Ekikrta
class SC26Tests(unittest.TestCase):
    def test_index_positions(self):
        a=Bahu();self.addCleanup(a.close)
        for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
            for r in range(p):
                for d in range(p):
                    z=a.lib.sc26_hit_probe(r,d,p)
                    expect=[i for i in range(p) if (r+i*d)%p==0]
                    got=[] if z<0 else list(range(z%64,p,z//64))
                    self.assertEqual(got,expect)
    def test_batch_profiles(self):
        a=Bahu();b=Ekikrta();self.addCleanup(a.close);self.addCleanup(b.close);r=random.Random(2601)
        randoms=[r.getrandbits(64) for _ in range(20000)]
        cases=[[],[0],[2],[2**64-1],[2**64-1,0,1],list(range(999000,1002000)),list(range(2**64-50000,2**64,7)),[100000000000001+840*i for i in range(20000)],[100000000000001+7*i for i in range(10000)],randoms,randoms[::-1],[0]*1000,[2**64-59]*1000,randoms[:100]*100,[x for x in randoms[:1000] for _ in range(5)]]
        for ns in cases:
            buf=a.pack(ns);ref=b.run_buffer(buf,'fused_small_prefix')
            for m in MODES:self.assertEqual(a.run_buffer(buf,m),ref,(m,ns[:3]))
    def test_progression_boundary(self):
        for B in (1021,10000):
            a=Bahu(B);b=Ekikrta(B);self.addCleanup(a.close);self.addCleanup(b.close)
            for start,step in ((0,1009),(999990,1),(B*B-20000,1),(1000001,2),(1000003,120120),(999999,61),(2**64-100000,11)):
                ns=list(range(start,min(start+step*2000,2**64),step));ref=b.run(ns,'fused_small_prefix')
                self.assertEqual(a.run(ns,'progression'),ref);self.assertEqual(a.run(ns,'progression_bits'),ref)
    def test_group_common_divisor(self):
        a=Bahu();self.addCleanup(a.close)
        for g in (37,1009,1000003,4294967291):
            ns=[g*(1000000+i) for i in range(100)]
            self.assertEqual(a.run(ns),bytes(100))
            ns=[g*(i+1) for i in range(100)]
            ref=a.run(ns,'scalar');self.assertEqual(a.run(ns),ref)
        self.assertEqual(a.run([0,1000003,2000006]),a.run([0,1000003,2000006],'scalar'))
