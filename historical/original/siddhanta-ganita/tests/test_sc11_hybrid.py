import unittest,json
from dataclasses import replace
from math import prod
from pathlib import Path
from src.siddhanta_cakra.hybrid import HybridCertificate,verify_hybrid,hybrid_prime,_support,_small_factors
from src.siddhanta_cakra.native_search import NativeCurveSearch
from src.prime_expanded_elliptic import ProjectiveBackend,expanded_orders,DISCRIMINANTS
from src.prime_classification import primes_through,is_prime_bounded,EXACT_LIMIT
R=Path(__file__).resolve().parents[1]

def decode(d):
    """Read the serialized hybrid tree without relying on search state."""
    def conv(x):
        if isinstance(x,dict):return decode(x)
        if isinstance(x,list):return tuple(conv(y) for y in x)
        return x
    return HybridCertificate(d['n'],d['kind'],conv(d['data']))

class TestHybrid(unittest.TestCase):
    def test_bounded(self):
        for n in range(-5,1000):
            s,c,_=hybrid_prime(n)
            self.assertEqual(s,'neither' if n<2 else 'prime' if is_prime_bounded(n) else 'composite')
            if c:self.assertTrue(verify_hybrid(c))
    def test_small_factors(self):
        levels=_support(97)
        for n in range(1,3000):
            a,r=_small_factors(n,levels)
            self.assertEqual(prod(q**e for q,e in a)*r,n)
            self.assertTrue(all(r%q for q in levels[0]))
    def test_special_forms(self):
        for p in [127,521]:
            n=(1<<p)-1;s,c,_=hybrid_prime(n);self.assertEqual(s,'prime');self.assertTrue(verify_hybrid(c));self.assertFalse(verify_hybrid(replace(c,n=n+2)))
        self.assertEqual(hybrid_prime((1<<129)-1)[0],'composite')
        # Prime Proth candidate with explicit witness, independent of generation.
        self.assertTrue(verify_hybrid(HybridCertificate(13,'proth',(2,))))
        self.assertFalse(verify_hybrid(HybridCertificate(15,'proth',(2,))))
    def test_malformed(self):
        self.assertFalse(verify_hybrid(HybridCertificate(EXACT_LIMIT,'bounded',())))
        self.assertFalse(verify_hybrid(HybridCertificate(341,'bounded',())))
        self.assertFalse(verify_hybrid(HybridCertificate(1009,'minus',((2,4,1,HybridCertificate(2,'bounded',())),))))
        self.assertFalse(verify_hybrid(HybridCertificate(1009,'elliptic',(0,0,0,0,53,HybridCertificate(53,'bounded',())))))
        self.assertFalse(verify_hybrid(HybridCertificate(1009,'dual',(5,(),(),64))))
    def test_archived_mixed(self):
        j=json.loads((R/'shared/dossiers/siddhanta-cakra/cycle-11/benchmark.json').read_text());n=0;kinds=set()
        def collect(c):
            if isinstance(c,HybridCertificate):kinds.add(c.kind);collect(c.data)
            elif isinstance(c,tuple):
                for v in c:collect(v)
        for row in j['sample']:
            c=decode(row['sc11_native']['certificate']);self.assertEqual(c.n,int(row['n']));self.assertTrue(verify_hybrid(c));collect(c);n+=1
            self.assertFalse(verify_hybrid(replace(c,n=c.n+2)))
        self.assertEqual(n,18);self.assertTrue({'bounded','elliptic','minus','dual'}<=kinds)
    def test_native_orders(self):
        try:s=NativeCurveSearch(ProjectiveBackend())
        except (OSError,AttributeError):self.skipTest('optional GMP backend not built')
        for n in primes_through(2000):
            if n<7:continue
            for D in DISCRIMINANTS:self.assertEqual(s.orders(n,D),expanded_orders(n,D))
    def test_native_roots(self):
        try:s=NativeCurveSearch(ProjectiveBackend())
        except (OSError,AttributeError):self.skipTest('optional GMP backend not built')
        for n in range(3,150,2):
            for a in range(n):
                r=s.sqrt(a,n)
                if r is not None:self.assertEqual(r*r%n,a)
                elif is_prime_bounded(n):self.assertNotIn(a,{x*x%n for x in range(n)})
    def test_budget_failure(self):
        s,c,_=hybrid_prime(10**100+267,max_nodes=1,trial_limit=10,rho_evaluations=0,discriminants=())
        self.assertEqual(s,'inconclusive');self.assertIsNone(c)
