import unittest
from math import isqrt
from src.prime_square_screen import *
class SquareScreenTests(unittest.TestCase):
    def test_table(self):
        s,d=square_table(10000)
        self.assertEqual(s,tuple(k*k for k in range(101)))
        self.assertEqual(d[49],7)
    def test_residues(self):
        self.assertEqual(square_residue_classes(30),(1,19))
        self.assertEqual(square_residue_classes(120),(1,49))
    def test_full_small(self):
        prep=build_square_screen(20000)
        for n in range(2,20001):
            prime=all(n%k for k in range(2,isqrt(n)+1))
            for m in ('wheel','square','residue_square','difference'):
                f=screened_factor(n,prep,m)
                self.assertEqual(f is None,prime)
                if f is not None:self.assertTrue(1<f<n and n%f==0)
    def test_domain(self):
        p=build_square_screen(100)
        for n in (1,101):
            with self.assertRaises(ValueError):screened_factor(n,p)
        with self.assertRaises(ValueError):screened_factor(7,p,'bad')
    def test_square_blocks(self):
        from math import prod
        for M in (2,49,841,900,961,10000,20000,90001):
            tree=build_square_block_tree(M)
            self.assertEqual(tree.levels[-1][0],prod(k for k in range(1,isqrt(M)+1) if not SMALL[k%30]))
        tree=build_square_block_tree(20000)
        for n in range(2,20001):
            p=next((k for k in range(2,isqrt(n)+1) if n%k==0),None)
            self.assertEqual(square_block_factor(n,tree,least=True),p)
            f=square_block_factor(n,tree)
            self.assertEqual(f is None,p is None)
            if f:self.assertTrue(1<f<n and n%f==0)
