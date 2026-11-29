import unittest,random
from src.siddhanta_cakra.mula import Mula
from src.siddhanta_cakra.gati import Gati
from src.prime_classification import is_prime_bounded
class SC28Tests(unittest.TestCase):
    def test_structured_order(self):
        m=Mula();self.addCleanup(m.close);r=random.Random(28)
        for sign in [-1,1]:
            ns=[(r.randrange(1,2**(64-k))|1)*2**k+sign for k in range(28,61) for _ in range(200)]
            ns=[n for n in ns if n<2**64];b=m.pack(ns);ref=m.run_buffer(b,'direct');got,c=m.run_buffer(b,'order',True)
            self.assertGreater(c['power_exact' if sign==1 else 'trace_exact'],0)
            self.assertEqual([x in (1,2) for x in got],[x in (1,2) for x in ref])
            for n,x in zip(ns,got):self.assertEqual(x in (1,2),is_prime_bounded(n))
    def test_random_and_boundaries(self):
        m=Mula();self.addCleanup(m.close);r=random.Random(2801)
        ns=list(range(10000))+list(range(99999900,100000200))+[2**64-1,2**64-59,4294967291**2]+[r.getrandbits(64) for _ in range(100000)]
        a=m.run(ns,'direct');b=m.run(ns,'order')
        self.assertEqual([x in (1,2) for x in a],[x in (1,2) for x in b]);self.assertTrue(all(x==y or (x==2 and y==1) for x,y in zip(a,b)))
    def test_power_ablation(self):
        m=Mula();self.addCleanup(m.close)
        from pathlib import Path
        import json
        d=Path(__file__).resolve().parents[1]/'shared/dossiers/siddhanta-cakra/cycle-19/final_benchmark.json'
        rows=json.loads(d.read_text())['results']['fresh_carmichael']['inputs'];ns=[int(x['n']) for x in rows if 0<=int(x['n'])<2**64]
        self.assertTrue(any(x in (1,2) for x in m.run(ns,'power_audit')))
        self.assertTrue(all(x==0 for x in m.run(ns,'order')))
    def test_trace_ablation(self):
        m=Mula();self.addCleanup(m.close)
        pairs=[(647,191861),(1187,152993),(1607,110813)]
        ns=[p*q for p,q in pairs]
        self.assertEqual(m.run(ns,'trace_audit'),bytes([2]*3))
        self.assertEqual(m.run(ns,'power_audit'),bytes([0]*3))
        self.assertEqual(m.run(ns,'order'),bytes([0]*3))
    def test_joint_equivalence(self):
        m=Mula();self.addCleanup(m.close);r=random.Random(2828)
        ns=[r.getrandbits(64)|1 for _ in range(200000)]+[647*191861,1187*152993,1607*110813]
        a=m.run(ns,'direct');b,c=m.run(ns,'joint',True)
        self.assertEqual(a,b);self.assertGreater(c['joint_calls'],1000)
        self.assertEqual([x in (1,2) for x in a],[x in (1,2) for x in m.run(ns,'joint_order')])
