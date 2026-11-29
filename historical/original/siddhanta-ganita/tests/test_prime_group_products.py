import unittest
from math import gcd, prod, isqrt
from src.prime_group_products import *
class TestGroupProducts(unittest.TestCase):
    def test_group_identity(self):
        for m in (1,2,3,4,8,16):
            self.assertEqual(len(group_offset_squares(m)),4*m)
            for k in range(0,61,3):
                ref=prod(d for d in range(30*k+1,30*(k+m)) if gcd(d,30)==1)
                for method in ('paired','horner'):
                    self.assertEqual(group_product(k,m,method),ref)
    def test_recurrence(self):
        for m in (1,2,3,4,8):
            a=group_product_row(m,150,'paired')
            self.assertEqual(a,group_product_row(m,150,'horner'))
            self.assertEqual(a,group_product_row(m,150,'differences'))
            self.assertEqual(a,tuple(group_product(m*k,m) for k in range(150)))
        self.assertEqual(group_product_row(4,0,'differences'),())
    def test_clipped_tree(self):
        for b in (1,2,6,7,29,30,31,59,60,61,119,120,121,239,240,241,999):
            ref=prod(k for k in range(1,b+1) if gcd(k,30)==1)
            for m in (1,2,3,4,8,16):
                for method in ('paired','horner','differences'):
                    self.assertEqual(build_group_product_tree(b*b if b>1 else 2,m,method).levels[-1][0],ref)
    def test_exact_factors(self):
        trees=[build_group_product_tree(20000,m) for m in (1,2,3,4,8,16)]
        for n in range(2,20001):
            p=next((k for k in range(2,isqrt(n)+1) if n%k==0),None)
            for tr in trees:
                self.assertEqual(grouped_factor(n,tr,least=True),p)
                f=grouped_factor(n,tr)
                self.assertEqual(f is None,p is None)
                if f:self.assertTrue(1<f<n and n%f==0)
    def test_domains(self):
        for fn,args in [(group_offset_squares,(0,)),(group_product,(-1,1)),(group_product_row,(1,-1)),(group_product_row,(1,1,'bad')),(build_group_product_tree,(1,))]:
            with self.assertRaises(ValueError):fn(*args)
        with self.assertRaises(ValueError):grouped_factor(101,build_group_product_tree(100))
