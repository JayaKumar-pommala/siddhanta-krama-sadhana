import unittest
from dataclasses import replace
from src.prime_classification import *
from tools.benchmark_prime_constructions import sieve

class TestPrimeClassification(unittest.TestCase):
    def test_small_range(self):
        a=sieve(100000)
        for n in range(100001):self.assertEqual(is_prime_bounded(n),bool(a[n]))
    def test_sieve(self):
        for n in range(201):
            self.assertEqual(list(primes_through(n)),[i for i,v in enumerate(sieve(max(2,n))) if v and i<=n])
        self.assertEqual(sum(odd_prime_flags(1000000))+1,78498)
    def test_boundary_and_pseudoprimes(self):
        for n in (341,561,2047,1373653,25326001,3215031751,4759123141,341550071728321,3825123056546413051,LIMIT12):self.assertFalse(is_prime_bounded(n))
        with self.assertRaises(ValueError):is_prime_bounded(EXACT_LIMIT)
        self.assertEqual(classify_prime(EXACT_LIMIT,trial_limit=2).status,'inconclusive')
    def test_large_bounded(self):
        for n in (999999999999999989,99999999999999999989,999999999999999999999743):
            self.assertTrue(is_prime_bounded(n));self.assertEqual(classify_prime(n*43).status,'composite')
    def test_certificate(self):
        n=9999999999999999999999877
        c=pocklington_certificate(n)
        self.assertIsNotNone(c);self.assertTrue(verify_pocklington(c))
        self.assertFalse(verify_pocklington(replace(c,n=n+2)))
        self.assertFalse(verify_pocklington(PocklingtonCertificate(n,((4,20,2),))))
        self.assertEqual(classify_prime(n).status,'prime')
    def test_mersenne(self):
        for p in (2,3,5,7,13,17,19,31,61,89,107,127):self.assertTrue(mersenne_is_prime(p))
        for p in (4,9,11,23,29,37,67,83):self.assertFalse(mersenne_is_prime(p))
        self.assertEqual(classify_prime(2**127-1).method,'Lucas–Lehmer')
    def test_unknown_and_composite(self):
        self.assertEqual(classify_prime(-1).status,'neither')
        self.assertEqual(classify_prime(9999999999999999999999877*9999999999999999999999877).status,'composite')
        with self.assertRaises(TypeError):is_prime_bounded(3.0)

    def test_shared_boolean(self):
        a=sieve(10000)
        for n in range(10001):self.assertEqual(shared_is_prime(n),bool(a[n]))
