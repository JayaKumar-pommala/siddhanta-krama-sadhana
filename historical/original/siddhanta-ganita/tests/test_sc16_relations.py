import unittest
from collections import defaultdict
from src.siddhanta_cakra.relations import RelationCurveSearch,PointRelations,D_KERNELS,FAMILIES
from src.siddhanta_cakra.native_search import NativeCurveSearch
from src.siddhanta_cakra.sc16_search import relational_prime
from src.siddhanta_cakra.hybrid import verify_hybrid
from src.prime_expanded_elliptic import ProjectiveBackend,DISCRIMINANTS
from src.prime_classification import primes_through
class TestSC16(unittest.TestCase):
    def test_families(self):
        self.assertEqual(len(FAMILIES),27)
        self.assertEqual(sum(len(v) for v in FAMILIES.values()),42)
        for s,rows in FAMILIES.items():
            for f,D in rows:self.assertEqual(-D,s*f*f)
    def test_orders(self):
        try:be=ProjectiveBackend()
        except OSError:self.skipTest('native unavailable')
        a=NativeCurveSearch(be);st=defaultdict(int);b=RelationCurveSearch(be,st)
        for n in primes_through(20000):
            if n<=427:continue
            for D in DISCRIMINANTS:self.assertEqual(a.orders(n,D),b.orders(n,D),(n,D))
        self.assertGreater(st['family_propagations'],0)
    def test_point_transport(self):
        st=defaultdict(int);p=PointRelations(st)
        def root(a,n):return next((r for r in range(n) if r*r%n==a%n),None)
        for n in (101,103,107,109):
            for x in range(1,13):
                y=p.point(n,1,0,x,root);z=p.point(n,16,0,x*4,root)
                self.assertEqual(z,None if y is None else y*8%n)
                self.assertEqual(z is None,root((x*4)**3+16*(x*4),n) is None)
        self.assertEqual(st['point_transports'],48)
    def test_proof(self):
        try:be=ProjectiveBackend()
        except OSError:self.skipTest('native unavailable')
        n=3564709057769235019330224731840047492457
        for kw in ({},{'family':False},{'point_reuse':False}):
            s,c,_=relational_prime(n,trial_limit=10000,rho_evaluations=0,backend=be,native_search=True,**kw)
            self.assertEqual(s,'prime');self.assertTrue(verify_hybrid(c))
