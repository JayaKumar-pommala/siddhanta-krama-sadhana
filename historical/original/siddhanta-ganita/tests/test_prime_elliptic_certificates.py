"""Cycle 22 arithmetic, exact proof boundaries and mutation checks."""
import unittest
from dataclasses import replace
from math import gcd
from src.prime_classification import primes_through,is_prime_bounded
from src.prime_elliptic_certificates import (EllipticCertificate, elliptic_add,
    elliptic_mul, elliptic_order_bound, verify_elliptic_certificate,
    cm_candidate_orders, cm_prime_certificate, CM_J, _curves, _sqrt_assuming_prime)

class EllipticTests(unittest.TestCase):
    def test_small_known_certificate(self):
        c=EllipticCertificate(101,1,3,4,24,29)
        self.assertTrue(verify_elliptic_certificate(c))
        self.assertIsNone(elliptic_mul(29,(4,24),1,101))
        self.assertFalse(verify_elliptic_certificate(replace(c,q=31)))
        self.assertFalse(verify_elliptic_certificate(replace(c,q=25)))
        self.assertFalse(verify_elliptic_certificate(replace(c,y=25)))
        self.assertFalse(verify_elliptic_certificate(replace(c,child=c)))
        self.assertFalse(verify_elliptic_certificate(replace(c,n=105)))
    def test_nonunit(self):
        # Both are on y^2=x^3+x+1 mod 35? Arithmetic guard independent
        # of curve membership: denominator 5 must never be inverted.
        with self.assertRaises(ValueError):elliptic_add((1,2),(6,3),1,35)
        with self.assertRaises(ValueError):elliptic_add((2,5),(2,5),1,35)
    def test_exact_bound(self):
        for n in range(1,2000):
            b=elliptic_order_bound(n);self.assertGreaterEqual(b,(n**.25+1)**2-1e-10)
        self.assertEqual(elliptic_order_bound(100**4),101**2)
    def test_square_roots(self):
        for p in primes_through(200):
            if p<5:continue
            squares={x*x%p for x in range(p)}
            for a in range(p):
                r=_sqrt_assuming_prime(a,p)
                self.assertEqual(r is not None,a in squares)
                if r is not None:self.assertEqual(r*r%p,a)
    def test_curve_order_candidates(self):
        # Count points by enumeration independent of the CM search.
        for p in primes_through(200):
            if p<11:continue
            squares={x*x%p for x in range(1,p)}
            for D,j in CM_J:
                orders=cm_candidate_orders(p,D)
                if not orders or p%abs(D)==0 or j%p in (0,1728%p) and D not in (-3,-4):continue
                for A,B in _curves(p,D):
                    if gcd(4*A**3+27*B**2,p)!=1:continue
                    m=1+sum(1 if (a:=(x**3+A*x+B)%p)==0 else 2 if a in squares else 0 for x in range(p))
                    self.assertIn(m,orders,(p,D,A,B,m,orders))
    def test_small_composite_adversarial(self):
        # Enumerate small composite curves and finite points. No certificate
        # may accept even when the claimed point order is itself prime.
        tested=0
        for n in (25,35,49,55,65,77,85,91,121,143):
            qs=[q for q in primes_through(n-1) if q>elliptic_order_bound(n)]
            for A,B in ((1,1),(1,3),(2,3),(3,4),(0,1),(1,0)):
                if gcd(4*A**3+27*B**2,n)!=1:continue
                for x in range(n):
                    for y in range(n):
                        if (y*y-x**3-A*x-B)%n:continue
                        for q in qs:
                            self.assertFalse(verify_elliptic_certificate(EllipticCertificate(n,A,B,x,y,q)));tested+=1
        self.assertGreater(tested,5000)
    def test_large_proof_and_budget(self):
        n=3564709057769235019330224731840047492457
        c,stats=cm_prime_certificate(n,max_nodes=48)
        self.assertTrue(verify_elliptic_certificate(c));self.assertGreater(stats['nodes'],0)
        self.assertFalse(verify_elliptic_certificate(replace(c,q=c.q-1)))
        c2,_=cm_prime_certificate(n,max_nodes=1)
        if c2 is not None:self.assertTrue(verify_elliptic_certificate(c2))
        self.assertIsNone(cm_prime_certificate(n*n,max_nodes=1)[0])
