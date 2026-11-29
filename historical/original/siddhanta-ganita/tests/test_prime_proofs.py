import unittest
from dataclasses import replace
from math import prod
from src.prime_proofs import *
from src.prime_proofs import _bound_proves
from src.prime_classification import primes_through

class TestPrimeProofs(unittest.TestCase):
    def test_segments_small(self):
        expected=list(primes_through(500))
        for lo in range(-2,35):
            for hi in range(max(lo,0),100,7):
                for size in (1,7,32):
                    self.assertEqual(list(segmented_primes(lo,hi,segment_odds=size)),[p for p in expected if lo<=p<=hi])
    def test_segment_boundaries(self):
        self.assertEqual(segmented_prime_count(1,1000000),78498)
        self.assertEqual(list(segmented_primes(47,49,segment_odds=1)),[47])
        self.assertEqual(list(segmented_primes(2,2)),[2])
        with self.assertRaises(ValueError):list(segmented_primes(9,1))
        with self.assertRaises(ValueError):list(segmented_primes(1,9,segment_odds=0))
    def test_cubic_bound(self):
        # A composite with both factors 1 mod F cannot pass quadratic exclusion.
        self.assertFalse(_bound_proves(7*13,6))
        self.assertFalse(_bound_proves(11*21,10))
        c=recursive_prime_certificate(337)
        self.assertTrue(verify_recursive_certificate(c))
        f=prod(q**e for q,e,_,_ in c.factors)
        self.assertLessEqual(f*f,c.n);self.assertGreater(f**3,c.n)
    def test_recursive_40digit(self):
        n=10**40-17
        status,_,c=classify_prime_extended(n)
        self.assertEqual(status,'prime');self.assertTrue(verify_recursive_certificate(c))
        self.assertTrue(any(child is not None for _,_,_,child in c.factors))
        rows=tuple((q,e,a,None) for q,e,a,child in c.factors)
        self.assertFalse(verify_recursive_certificate(replace(c,factors=rows)))
        self.assertFalse(verify_recursive_certificate(replace(c,n=c.n+2)))
    def test_bad_witness(self):
        c=recursive_prime_certificate(101)
        self.assertTrue(verify_recursive_certificate(c))
        q,e,a,child=c.factors[0]
        self.assertFalse(verify_recursive_certificate(replace(c,factors=((q,e,1,child),)+c.factors[1:])))
        self.assertFalse(verify_recursive_certificate(RecursiveCertificate(91,((4,1,2,None),))))
    def test_small_proofs(self):
        p=set(primes_through(1000))
        for n in range(3,1001):
            c=recursive_prime_certificate(n,trial_limit=40,rho_steps=100)
            self.assertEqual(c is not None,n in p)
            if c:self.assertTrue(verify_recursive_certificate(c))
    def test_no_false_proof(self):
        self.assertEqual(classify_prime_extended(10**60-161,rho_steps=0)[0],'inconclusive')
        self.assertEqual(classify_prime_extended((10**40-17)**2)[0],'composite')
        self.assertEqual(classify_prime_extended(2**127-1)[0],'prime')
        self.assertEqual(classify_prime_extended(1)[0],'neither')
    def test_structured_generation(self):
        p=recursive_prime_certificate(10**40-17)
        c=extend_certified_prime(p,60)
        self.assertTrue(verify_recursive_certificate(c));self.assertEqual(len(str(c.n)),60)
        d=extend_certified_prime(c,100)
        self.assertTrue(verify_recursive_certificate(d));self.assertEqual(len(str(d.n)),100)
        with self.assertRaises(ValueError):extend_certified_prime(p,100)
