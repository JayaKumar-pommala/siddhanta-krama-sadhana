"""Independent checks for Cycle 23's bounded modern proof search."""
import unittest
from dataclasses import replace
from math import gcd
from random import Random
from src.prime_expanded_elliptic import (ProjectiveBackend,expanded_cm_certificate,expanded_orders,expanded_curves,cm_j_roots,CM1,CM2,DISCRIMINANTS)
from src.prime_elliptic_certificates import elliptic_mul,verify_elliptic_certificate,EllipticCertificate,_sqrt_assuming_prime,CM_J
from src.prime_classification import primes_through

class ExpandedEllipticTests(unittest.TestCase):
    def test_class_polynomial_roots(self):
        self.assertEqual(len(DISCRIMINANTS),42)
        for p in primes_through(200):
            if p<5:continue
            for d,a,b in CM2:
                self.assertEqual(set(cm_j_roots(p,d)),{j for j in range(p) if (j*j+a*j+b)%p==0})
    def test_norm_orders(self):
        checks=0
        for p in primes_through(200):
            if p<11:continue
            squares={x*x%p for x in range(1,p)}
            for d in DISCRIMINANTS:
                if d in dict(CM_J) or p%abs(d)==0:continue
                orders=expanded_orders(p,d)
                if not orders:continue
                for A,B in expanded_curves(p,d):
                    if gcd(4*A**3+27*B**2,p)!=1:continue
                    m=1+sum(1 if (a:=(x**3+A*x+B)%p)==0 else 2 if a in squares else 0 for x in range(p))
                    # Exceptional reductions of j to 0/1728 are excluded in generator.
                    self.assertIn(m,orders,(p,d,A,B,m,orders));checks+=1
        self.assertGreater(checks,100)
    def test_projective_matches_affine(self):
        try:b=ProjectiveBackend()
        except (OSError,AttributeError):self.skipTest('optional GMP kernel not built')
        rng=Random(23);count=0
        for p in tuple(primes_through(200))[2:]+(1000000007,2**127-1):
            for _ in range(12):
                A,B=rng.randrange(p),rng.randrange(p)
                if gcd(4*A**3+27*B**2,p)!=1:continue
                x=rng.randrange(p);y=_sqrt_assuming_prime(x**3+A*x+B,p)
                if y is None:continue
                for k in (0,1,2,3,rng.randrange(2*p)):
                    expected=elliptic_mul(k,(x,y),A,p)
                    self.assertEqual(b.mul(k,(x,y),A,p),expected)
                    self.assertEqual(b.affine_mul(k,(x,y),A,p),expected);count+=1
        self.assertGreater(count,1000)
    def test_unresolved_case(self):
        n=375920815963646766688545743317304966394859163370872237413319
        try:b=ProjectiveBackend()
        except (OSError,AttributeError):self.skipTest('optional GMP kernel not built')
        c,s=expanded_cm_certificate(n,backend=b,trial_limit=100000,max_nodes=128,rho_evaluations=1000000)
        self.assertTrue(verify_elliptic_certificate(c));self.assertLessEqual(s['rho_evaluations'],1000000)
        self.assertFalse(verify_elliptic_certificate(replace(c,y=(c.y+1)%n)))
    def test_composite_and_bounds(self):
        p=1000000007;q=2**127-1
        self.assertIsNone(expanded_cm_certificate(p*q)[0])
        with self.assertRaises(ValueError):expanded_cm_certificate(q,rho_evaluations=-1)
        self.assertIsNone(expanded_cm_certificate(q,max_depth=1,max_nodes=1)[0])
