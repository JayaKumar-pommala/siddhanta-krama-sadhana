import unittest
from math import comb, prod, isqrt
from src.prime_factor_constructions import *

class TestPrimeFactorConstructions(unittest.TestCase):
    def test_tree_exact_small_bounds(self):
        for top in (2,5,48,49,121,999,10000):
            t=build_candidate_tree(top)
            for n in range(2,top+1):
                p=next((d for d in range(2,isqrt(n)+1) if n%d==0),None)
                self.assertEqual(tree_factor(n,t,least=True),p)
                f=tree_factor(n,t)
                self.assertEqual(f is None,p is None)
                if f:self.assertTrue(1<f<n and n%f==0)
    def test_tree_complete_factorization(self):
        t=build_candidate_tree(10000)
        for n in range(2,10001):
            fs=tree_factorization(n,t)
            self.assertEqual(prod(fs),n)
            self.assertTrue(all(tree_factor(p,t) is None for p in fs))
        self.assertEqual(tree_factorization(360,t),(2,2,2,3,3,5))
    def test_selection_shortcut(self):
        t=build_candidate_tree(2000)
        for n in range(2,2001):
            expected=next(((k,comb(n,k)%n) for k in range(1,isqrt(n)+1) if comb(n,k)%n),None)
            self.assertEqual(selection_failure(n,t),expected)
    def test_square_search(self):
        self.assertEqual(near_square_factor(341,3)[0],11)
        self.assertEqual(near_square_factor(1000036000099,1)[0],1000003)
        self.assertEqual(near_square_factor(999983,64)[0],None)
        for n in range(3,10000,2):
            start=isqrt(n)+(isqrt(n)**2!=n)
            expected=None
            for a in range(start,start+8):
                b=isqrt(a*a-n)
                if b*b==a*a-n:
                    expected=a-b if a-b>1 else None;break
            self.assertEqual(near_square_factor(n,8)[0],expected)
    def test_cyclic_states(self):
        final,state,*_=cyclic_factor_evidence(21)
        self.assertEqual(final,3)
        for n in (7,15,21,35,77,91,143,221):
            for f in cyclic_factor_evidence(n)[:2]:
                if f is not None:self.assertTrue(1<f<n and n%f==0)
    def test_invalid(self):
        t=build_candidate_tree(100)
        for n in (1,101,2.5):
            with self.assertRaises(ValueError):tree_factor(n,t)
        with self.assertRaises(ValueError):near_square_factor(5,0)
        with self.assertRaises(ValueError):cyclic_factor_evidence(49)
