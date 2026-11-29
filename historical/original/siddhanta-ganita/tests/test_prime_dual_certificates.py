import unittest
from dataclasses import replace
from math import gcd, isqrt, lcm
from src.prime_dual_certificates import *
from src.prime_classification import is_prime_bounded

class TestDualCertificates(unittest.TestCase):
    def test_pair_power(self):
        for n in range(2,20):
            for D in (2,3,5):
                for a,b in ((0,1),(1,1),(2,3),(4,0)):
                    x,y=1,0
                    for e in range(10):
                        self.assertEqual(quadratic_power((a,b),e,D,n),(x,y))
                        x,y=(a*x+D*b*y)%n,(a*y+b*x)%n
    def test_norm_composition(self):
        for n in range(3,30):
            for D in (2,5):
                for e in range(8):
                    x,y=quadratic_power((3,4),e,D,n)
                    self.assertEqual((x*x-D*y*y)%n,pow(9-16*D,e,n))
    def test_classes(self):
        for a in range(1,25):
            for b in range(1,25):
                M,rs=residue_classes(a,b)
                self.assertEqual(M,lcm(a,b))
                self.assertEqual(rs,tuple(x for x in range(M) if (x-1)%a==0 and ((x-1)%b==0 or (x+1)%b==0)))
    def test_combination(self):
        cert=dual_prime_certificate(1009)
        cert=replace(cert,minus=tuple(r for r in cert.minus if r[0]==2),plus=tuple(r for r in cert.plus if r[0] in (2,5)),max_checks=0)
        self.assertTrue(verify_dual_certificate(cert))
        self.assertEqual(residue_classes(16,10),(80,(1,49)))
        self.assertFalse(excluded_divisor_classes(1009,16,1,0))
        self.assertFalse(excluded_divisor_classes(1009,1,10,0))
        self.assertFalse(verify_dual_certificate(replace(cert,minus=())))
    def test_bad_proofs(self):
        c=dual_prime_certificate(1009)
        self.assertFalse(verify_dual_certificate(replace(c,n=1009*1009)))
        self.assertFalse(verify_dual_certificate(replace(c,D=0)))
        self.assertFalse(verify_dual_certificate(replace(c,plus=())))
        q,e,x,y,ch=c.plus[0]
        self.assertFalse(verify_dual_certificate(replace(c,plus=((q,e,1,0,ch),)+c.plus[1:])))
        self.assertFalse(verify_dual_certificate(replace(c,plus=c.plus+(c.plus[0],))))
        self.assertFalse(verify_dual_certificate(replace(c,max_checks=4097)))
    def test_small_coverage(self):
        for n in range(3,2000,2):
            c=dual_prime_certificate(n,trial_limit=100,rho_steps=100)
            if c:self.assertTrue(is_prime_bounded(n) and verify_dual_certificate(c))
            if not is_prime_bounded(n):self.assertIsNone(c)
    def test_budgets(self):
        self.assertFalse(excluded_divisor_classes(77,1,1,0))
        self.assertFalse(excluded_divisor_classes(77,1,1,100))
        self.assertTrue(excluded_divisor_classes(79,1,1,100))
        self.assertIsNone(dual_prime_certificate(9))
