"""Source-led worked cases and independent arithmetic invariants."""
import unittest
from fractions import Fraction as F
from src.arithmetic import *
from src.roots import square_root,cube_root
from src.series import *
from src.plane_geometry import *
from src.algebra import *

class GeneralMathTests(unittest.TestCase):
    def test_places(self):
        self.assertEqual(place_value([3,0,7]),307)
        self.assertEqual(place_value([0,0,4]),4)
        for v in ([],[10],[-1],[True]):
            with self.assertRaises(ValueError): place_value(v)
    def test_powers(self):
        self.assertEqual(square(-6),36); self.assertEqual(cube(5),125)
    def test_fractions(self):
        self.assertEqual(fraction_add((1,3),(1,4)),(7,12))
        self.assertEqual(fraction_add((1,3),(1,4),True),(1,12))
        self.assertEqual(fraction_multiply((3,2),(2,5)),(6,10))
        self.assertEqual(fraction_divide((2,3),(4,5)),(10,12))
        self.assertEqual(fraction_divide((2,3),(-4,5)),(-10,12))
        with self.assertRaises(ZeroDivisionError): fraction_divide((2,3),(0,5))
        with self.assertRaises(ValueError): fraction_add((1,0),(1,4))
    def test_signed(self):
        for a in range(-5,6):
            for b in range(-5,6):
                for op,result in [('+',a+b),('-',a-b),('*',a*b)]: self.assertEqual(signed_operation(a,b,op),result)
                if b: self.assertEqual(signed_operation(a,b,'/'),F(a,b))
                else:
                    with self.assertRaises(ZeroDivisionError): signed_operation(a,b,'/')
    def test_root_examples(self):
        for fn,n in [(square_root,15625),(cube_root,1953125)]:
            result=fn(n); self.assertEqual(result.root,125);self.assertEqual(result.remainder,0)
            self.assertEqual([x.digit for x in result.steps],[1,2,5])
    def test_root_invariants(self):
        for n in list(range(10001))+[10**60-1,10**60,10**60+1]:
            for fn,power in [(square_root,2),(cube_root,3)]:
                z=fn(n);self.assertEqual(z.root**power+z.remainder,n)
                self.assertLess(n,(z.root+1)**power);self.assertGreaterEqual(z.remainder,0)
        for fn in [square_root,cube_root]:
            with self.assertRaises(ValueError):fn(-1)
    def test_series(self):
        for n in range(101):
            self.assertEqual(progression_sum(3,4,n),sum(3+4*i for i in range(n)))
            self.assertEqual(square_sum(n),sum(i*i for i in range(1,n+1)))
            self.assertEqual(cube_sum(n),sum(i**3 for i in range(1,n+1)))
        self.assertEqual(pair_product_sum([2,3,4]),26)
        self.assertEqual(pair_product_sum([]),0)
    def test_ropes(self):
        self.assertEqual(diagonal_squared(3,4),25)
        self.assertEqual(joined_square_side_squared(5,12),169)
        self.assertEqual(double_square_side(408),577)
        self.assertEqual(double_square_side(408)**2-2*408**2,1)
        self.assertEqual(double_square_side(12)**2-2*12**2,F(1,1156))
    def test_areas(self):
        self.assertEqual(triangle_area_squared(3,4,5),36)
        self.assertEqual(cyclic_quadrilateral_area_squared(3,4,3,4,cyclic=True),144)
        with self.assertRaises(ValueError): triangle_area_squared(1,2,3)
        with self.assertRaises(ValueError): cyclic_quadrilateral_area_squared(3,4,3,4,cyclic=False)
    def test_equations(self):
        self.assertEqual(rule_of_three(5,12,8),F(96,5))
        self.assertEqual(sum_difference(14,2),(8,6))
        self.assertEqual(product_difference(48,2),(8,6))
        self.assertEqual(linear_equal(3,2,1,10),4)
        self.assertEqual(product_difference(F(3,4),1),(F(3,2),F(1,2)))
        with self.assertRaises(ValueError): product_difference(2,0)
        for d in [2,3]:
            with self.assertRaises(ValueError):linear_equal(1,2,1,d)
