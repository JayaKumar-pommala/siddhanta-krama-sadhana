"""Independent validation only: built-in pow and exhaustive reference checks."""
import unittest
from src.prime_research import modular_power,residue_evidence,exact_wheel,exact_hybrid,prime_product_index,prime_product_factor,prime_product_factor_at_bound

class TestPrimeResearch(unittest.TestCase):
    def test_modular_power(self):
        for n in range(1,35):
            for b in range(-5,12):
                for e in range(40):self.assertEqual(modular_power(b,e,n),pow(b,e,n))
    def test_341(self):
        r=residue_evidence(341)
        self.assertEqual(r.residues,(32,1));self.assertEqual(r.status,'COMPOSITE')
        self.assertEqual(r.factor,31)
    def test_survivor(self):
        self.assertEqual(residue_evidence(2047).status,'INCONCLUSIVE')
        self.assertFalse(exact_hybrid(2047).prime)
    def test_exact(self):
        for n in range(2,10001):
            p=all(n%d for d in range(2,n) if d*d<=n) if n<100 else all(n%d for d in range(2,101) if d*d<=n)
            for r in (exact_wheel(n),exact_hybrid(n),exact_hybrid(n,recover_factor=True)):
                self.assertEqual(p,r.prime,n)
                if r.factor is not None:self.assertTrue(1<r.factor<n and n%r.factor==0)
            if not p:self.assertIsNotNone(exact_hybrid(n,recover_factor=True).factor)
    def test_domains(self):
        for args in ((2,-1,7),(2,3,0),(2,1.5,7)):
            with self.assertRaises(ValueError):modular_power(*args)
        with self.assertRaises(ValueError):residue_evidence(4)
        with self.assertRaises(ValueError):exact_hybrid(1)

    def test_product_factor(self):
        index=prime_product_index(10000)
        self.assertEqual(index[5],30)
        self.assertEqual(prime_product_factor(30,index),2)
        self.assertEqual(prime_product_factor(210,index),2)
        for n in range(2,10001):
            f=prime_product_factor(n,index)
            self.assertEqual(f is None,exact_wheel(n).prime)
            if f is not None:self.assertTrue(1<f<n and n%f==0)
        with self.assertRaises(ValueError):prime_product_factor_at_bound(30,index,4)
        with self.assertRaises(ValueError):prime_product_factor(20000,index)
