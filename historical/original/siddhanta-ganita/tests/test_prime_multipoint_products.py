"""Cycle 14: independent Horner, direct product, trial division and edge checks."""
import unittest,random,math
from src.prime_multipoint_products import (polynomial_values,balanced_group_blocks,
    shared_group_residues,shared_interval_product,shared_factor,_mul,_monic_rem)
from src.prime_modular_products import modular_group_row,modular_interval_product

class Cycle14(unittest.TestCase):
    def test_convolution(self):
        rng=random.Random(14)
        for n in [2,6,77,341,10**12+39,2**127-1]:
            for la,lb in [(1,1),(8,27),(9,9),(13,31),(64,63),(129,145)]:
                a=[rng.randrange(n) for _ in range(la)];b=[rng.randrange(n) for _ in range(lb)]
                expected=[sum(a[j]*b[i-j] for j in range(la) if 0<=i-j<lb)%n for i in range(la+lb-1)]
                self.assertEqual(_mul(a,b,n),expected)
    def test_values(self):
        rng=random.Random(1401)
        for n in [2,4,6,77,341,999983,10**12+39]:
            for degree,count in [(0,1),(7,5),(40,17),(80,81),(200,77),(128,200)]:
                a=[rng.randrange(n) for _ in range(degree+1)]; pts=[rng.randrange(n) for _ in range(count)]
                expected=[]
                for x in pts:
                    y=0
                    for c in a[::-1]:y=(y*x+c)%n
                    expected.append(y)
                self.assertEqual(polynomial_values(a,pts,n),tuple(expected))
        self.assertEqual(polynomial_values([0,0,0],[2,2,3],6),(0,0,0))
        self.assertEqual(polynomial_values([1],[],6),())
    def test_groups(self):
        for n in [2,30,77,341,999983,10**12+39]:
            for m in [1,2,8,17,64]:
                for count in [0,1,7,49]:
                    self.assertEqual(shared_group_residues(13,m,count,n),tuple(modular_group_row(13,m,count,n)))
    def test_clipped_products(self):
        for n in [2,77,341,1001,999983]:
            for b in [0,1,6,7,29,30,31,59,60,61,239,240,241,1001,3210]:
                expected=modular_interval_product(b,n)
                for m in [1,3,8,None]:self.assertEqual(shared_interval_product(b,n,m),expected)
    def test_factor_small(self):
        for n in range(2,10001):
            p=next((d for d in range(2,math.isqrt(n)+1) if n%d==0),None)
            f=shared_factor(n)
            self.assertEqual(p is None,f is None)
            if f is not None:self.assertTrue(1<f<n and n%f==0)
            self.assertEqual(shared_factor(n,least=True),p)
    def test_factor_selected(self):
        for n,p in [(77,7),(1001,7),(49,7),(1000003**2,1000003),(1000003*1000033,1000003),(9999999967,None)]:
            self.assertEqual(shared_factor(n,least=True),p)
    def test_invalid(self):
        for fn,args in [(polynomial_values,([],[],7)),(polynomial_values,([1],[2],1)),(shared_group_residues,(-1,2,3,7)),(shared_interval_product,(-1,7)),(shared_factor,(1,)),(shared_factor,(17,0)),(balanced_group_blocks,(-1,))]:
            with self.assertRaises(ValueError):fn(*args)
    def test_adaptive(self):
        from src.prime_multipoint_products import adaptive_shared_factor
        for n in range(2,10001):
            p=next((d for d in range(2,math.isqrt(n)+1) if n%d==0),None)
            f=adaptive_shared_factor(n,cutoff_bound=0)
            self.assertEqual(f is None,p is None)
            if f is not None:self.assertTrue(1<f<n and n%f==0)
            self.assertEqual(adaptive_shared_factor(n,least=True,cutoff_bound=0),p)
        self.assertEqual(adaptive_shared_factor(1000003*1000033),1000003)
