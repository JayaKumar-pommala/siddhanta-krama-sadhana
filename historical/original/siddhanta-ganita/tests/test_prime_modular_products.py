"""Exact residue, cutoff, composite-modulus and factor recovery checks."""
import unittest
from math import prod, gcd, isqrt
from src.prime_modular_products import *
from src.prime_group_products import group_product
from src.prime_square_screen import RESIDUES
from tools.benchmark_prime_constructions import sieve

class ModularProducts(unittest.TestCase):
    def test_residues(self):
        for m in (1,2,3,8,16):
            for k in range(12):
                actual=group_product(k,m)
                for n in (2,7,30,49,77,341,999983,10**12+39):
                    self.assertEqual(modular_group_product(k,m,n),actual%n)
        self.assertEqual(modular_group_product(0,1,77),0)
    def test_rows(self):
        for m in (1,2,4,8):
            for n in (7,30,49,77,341,1000003):
                for k in (0,17):
                    expected=[group_product(k+j*m,m)%n for j in range(8*m+5)]
                    self.assertEqual(list(modular_group_row(k,m,len(expected),n)),expected)
                    self.assertEqual(list(modular_group_row_differences(k,m,len(expected),n)),expected)
    def test_interval_cutoffs(self):
        for b in range(400):
            p=prod(d for d in range(1,b+1) if gcd(d,30)==1)
            for n in (7,49,77,341,1009):
                for m in (1,3,8):self.assertEqual(modular_interval_product(b,n,m),p%n)
    def test_full_small_range(self):
        ref=sieve(20000)
        for n in range(2,20001):
            for m,batch in ((1,1),(8,4),(16,16)):
                f=streaming_factor(n,m,batch)
                self.assertEqual(f is None,bool(ref[n]),n)
                if f is not None:self.assertTrue(1<f<n and n%f==0)
    def test_least_and_squares(self):
        for n in range(2,3001):
            expected=next((d for d in range(2,isqrt(n)+1) if n%d==0),None)
            self.assertEqual(streaming_factor(n,3,4,least=True),expected)
        self.assertEqual(streaming_factor(77,1,1,least=True),7)
        self.assertEqual(streaming_factor(49),7)
        self.assertEqual(streaming_factor(49*121,least=True),7)
        self.assertIsNone(streaming_factor(7,16,64))
    def test_invalid(self):
        for args in ((1,),(-1,), (10,0), (10,1,0)):
            with self.assertRaises(ValueError):streaming_factor(*args)
        with self.assertRaises(ValueError):modular_group_product(0,1,1)
        with self.assertRaises(ValueError):modular_group_product(-1,1,9)
        with self.assertRaises(ValueError):modular_interval_product(-1,9)
        with self.assertRaises(ValueError):list(modular_group_row_differences(0,1,-1,9))
