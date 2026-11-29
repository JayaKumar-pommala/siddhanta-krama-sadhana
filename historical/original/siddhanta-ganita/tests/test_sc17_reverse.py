import unittest
from math import isqrt
from src.siddhanta_cakra.reverse import order_multiples,reverse_candidates
from src.siddhanta_cakra.rotation import D_KERNELS
from src.siddhanta_cakra.native_search import NativeCurveSearch
from src.siddhanta_cakra.sc17_search import reverse_prime
from src.siddhanta_cakra.combined import ChartOptions
from src.siddhanta_cakra.hybrid import verify_hybrid
from src.prime_expanded_elliptic import ProjectiveBackend,DISCRIMINANTS,elliptic_order_bound
from src.prime_classification import primes_through
class TestSC17(unittest.TestCase):
    def test_multiples(self):
        for n in range(5,500):
            for q in range(elliptic_order_bound(n)+1,n):
                a=order_multiples(n,q);h=isqrt(4*n)
                self.assertEqual(a,tuple(m for m in range(n+1-h,n+2+h) if m%q==0));self.assertLessEqual(len(a),4)
        self.assertEqual(order_multiples(1009,2),())
    def test_reverse_norm(self):
        for n in primes_through(600):
            if n<5:continue
            for q in primes_through(n-1):
                if q<=elliptic_order_bound(n):continue
                expected=set()
                for m in order_multiples(n,q):
                    t=abs(n+1-m);z=4*n-t*t
                    for D in DISCRIMINANTS:
                        if z%(-D) or (D%4==0 and t%2):continue
                        v=isqrt(z//(-D))
                        if (-D)*v*v==z:expected.add((q,m,D))
                self.assertEqual(set(reverse_candidates(n,q)),expected)
    def test_forward_intersection(self):
        try:be=ProjectiveBackend()
        except OSError:self.skipTest('native unavailable')
        a=NativeCurveSearch(be);ps=tuple(primes_through(2200));checks=0
        for n in primes_through(2000):
            if n<=427:continue
            for D in DISCRIMINANTS:
                for m in a.orders(n,D):
                    for q in ps:
                        if q>=n:break
                        if q>elliptic_order_bound(n) and m%q==0:
                            self.assertIn((q,m,D),reverse_candidates(n,q));checks+=1
        self.assertGreater(checks,1000)
    def test_full_proof(self):
        try:be=ProjectiveBackend()
        except OSError:self.skipTest('native unavailable')
        n=3564709057769235019330224731840047492457
        for mode in ('off','early','all','targeted'):
            s,c,_=reverse_prime(n,trial_limit=10000,rho_evaluations=0,backend=be,native_search=True,options=ChartOptions(),stage_size=14,feedback=True,reverse_mode=mode)
            self.assertEqual(s,'prime');self.assertTrue(verify_hybrid(c))
