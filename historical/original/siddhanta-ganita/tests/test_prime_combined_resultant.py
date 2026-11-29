"""Independent direct products, gcd witnesses and exact classification."""
import unittest,random,math
from src.prime_combined_resultant import (polynomial_resultant,combined_group_product,
    aggregate_shared_factor,resultant_factor)
from src.prime_multipoint_products import shared_group_residues,_linear_product

class Cycle15(unittest.TestCase):
    def test_monic_root_products(self):
        rng=random.Random(1501)
        for n in (2,6,77,341,1009,999983,10**12+39):
            for la,lb in ((1,1),(2,4),(4,2),(8,9),(15,16),(32,31)):
                aa=[rng.randrange(n) for _ in range(la)];bb=[rng.randrange(n) for _ in range(lb)]
                expected=math.prod((a-b)%n for a in aa for b in bb)%n
                out=polynomial_resultant(_linear_product(aa,n),_linear_product(bb,n),n)
                if out.factor is None:self.assertEqual(out.residue,expected)
                else:self.assertTrue(1<out.factor<n and n%out.factor==0)
    def test_general_resultant(self):
        # Res(aX+b,cX+d)=ad-bc, including negative signs.
        for n in (7,77,341,1009):
            for a,b,c,d in ((2,3,5,6),(1,2,1,4),(2,0,7,3),(5,1,11,3),(1,2,1,2)):
                out=polynomial_resultant([b,a],[d,c],n)
                if c%n==0:continue # formal degree changes on reduction
                if out.factor is None:self.assertEqual(out.residue,(a*d-b*c)%n)
                else:self.assertTrue(1<out.factor<n and n%out.factor==0)
        self.assertEqual(polynomial_resultant([4],[2,1,1],77).residue,16)
        self.assertEqual(polynomial_resultant([2,1,1],[4],77).residue,16)
    def test_group_products(self):
        for n in (2,6,77,341,1009,999983,10**12+39):
            for start in (0,13):
                for m in (1,2,8,17):
                    for count in (0,1,7,49):
                        out=combined_group_product(start,m,count,n)
                        exp=math.prod(shared_group_residues(start,m,count,n))%n
                        if out.factor is None:self.assertEqual(out.residue,exp)
                        else:self.assertTrue(1<out.factor<n and n%out.factor==0)
    def test_nonunit_and_zero(self):
        r=polynomial_resultant([1,0,1],[1,7],77)
        self.assertEqual(r.factor,7);self.assertIsNone(r.residue)
        r=polynomial_resultant([1,1],[1,1],77)
        self.assertEqual(r.residue,0);self.assertIsNone(r.factor)
    def test_exact_and_least(self):
        for n in range(2,10001):
            p=next((d for d in range(2,math.isqrt(n)+1) if n%d==0),None)
            for fn in (aggregate_shared_factor,resultant_factor):
                f=fn(n);self.assertEqual(f is None,p is None)
                if f is not None:self.assertTrue(1<f<n and n%f==0)
                self.assertEqual(fn(n,least=True),p)
    def test_boundaries(self):
        for n in (7,29,31,49,77,341,1001,999983,1000003**2,1000003*1000033):
            p=next((d for d in range(2,math.isqrt(n)+1) if n%d==0),None)
            for fn in (aggregate_shared_factor,resultant_factor):
                self.assertEqual(fn(n,least=True),p)
    def test_invalid(self):
        for fn,args in ((polynomial_resultant,([],[],7)),(polynomial_resultant,([1],[2],1)),(combined_group_product,(-1,2,4,7)),(resultant_factor,(1,)),(aggregate_shared_factor,(17,0))):
            with self.assertRaises(ValueError):fn(*args)
