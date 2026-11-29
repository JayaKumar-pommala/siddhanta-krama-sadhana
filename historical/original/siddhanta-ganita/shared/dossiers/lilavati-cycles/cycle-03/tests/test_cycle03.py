"""Source-example and independent bounded exact-arithmetic checks."""
import unittest
from fractions import Fraction as F
from src.kuttaka import kuttaka, mutual_divisor
from src.lilavati_procedures import ishta_scale, square_difference_pair
from src.lilavati_kuttaka_variants import (pair_cancel, complement_subtraction,
    offset_reduction, fixed_unit, shift_family)
from src.lilavati_square_constructions import (square_pair_first,
    square_pair_second,square_pair_third)
from src.karani import rational_root

class Cycle03(unittest.TestCase):
    def test_original_trial_examples(self):
        self.assertEqual(ishta_scale(3,F(17,4),68),48)
        self.assertEqual(ishta_scale(1,1-sum(map(F,('1/3','1/5','1/6','1/4'))),6),120)
        self.assertEqual(ishta_scale(1,F(7,60),63),540)
        self.assertEqual(ishta_scale(1,1-F(1,5)-F(1,3)-3*(F(1,3)-F(1,5)),1),15)
        self.assertEqual(((101+25)//2,(101-25)//2),(63,38))
        self.assertEqual(square_difference_pair(400,8),(29,21))
    def test_square_examples(self):
        for t,pair in [(F(1,2),(1,F(3,2))),(1,(F(7,2),F(57,8))),(2,(F(31,4),F(993,32)))]:
            self.assertEqual(square_pair_first(t),pair)
        for t,pair in [(1,(1,F(3,2))),(2,(1,F(9,4))),(3,(1,F(19,6))),(F(1,3),(1,F(11,6)))]:
            self.assertEqual(square_pair_second(t),pair)
        for t,pair in [(F(1,2),(1,F(3,2))),(1,(8,9)),(2,(64,129)),(3,(216,649))]:
            self.assertEqual(square_pair_third(t),pair)
    def test_square_identity_grid(self):
        for p in range(1,31):
            for q in range(1,21):
                t=F(p,q)
                methods=[square_pair_second,square_pair_third]
                if 8*t*t>1: methods.append(square_pair_first)
                for f in methods:
                    a,b=f(t)
                    self.assertTrue(0<a<=b)
                    self.assertIsNotNone(rational_root(a*a+b*b-1))
                    self.assertIsNotNone(rational_root(b*b-a*a-1))
    def test_original_kuttaka_examples(self):
        for method in ('dividend','divisor','both'):
            self.assertEqual(pair_cancel(100,63,90,method),(18,30))
        self.assertEqual(complement_subtraction(100,63,90),(45,70))
        self.assertEqual(offset_reduction(60,13,16),(11,52))
        self.assertEqual(complement_subtraction(60,13,16),(2,8))
        self.assertEqual(offset_reduction(5,3,23),(2,11))
        self.assertEqual(offset_reduction(5,3,-23),(1,-6))
        self.assertEqual(shift_family(5,3,1,-6,2),(7,4))
        self.assertEqual(offset_reduction(5,13,0),(0,0))
        self.assertEqual(offset_reduction(5,13,65),(0,5))
        self.assertEqual(shift_family(5,13,0,5,2),(26,15))
        self.assertEqual(fixed_unit(17,15,5),(5,6))
        self.assertEqual(fixed_unit(17,15,-5),(10,11))
    def test_kuttaka_grid(self):
        # Independent enumeration in reduced x period; verify all variants.
        for a in range(1,21):
            for b in range(1,21):
                for c in range(-30,31):
                    g=mutual_divisor(a,b)
                    valid=[(x,(a*x+c)//b) for x in range(b//g) if (a*x+c)%b==0]
                    funcs=[lambda: pair_cancel(a,b,c,'dividend'),lambda: pair_cancel(a,b,c,'divisor'),lambda: pair_cancel(a,b,c,'both'),lambda: offset_reduction(a,b,c),lambda: fixed_unit(a,b,c)]
                    if c<=0: funcs.append(lambda: complement_subtraction(a,b,-c))
                    for func in funcs:
                        if valid: self.assertEqual(func(),valid[0])
                        else:
                            with self.assertRaises(ValueError): func()
    def test_boundaries(self):
        for func in (square_pair_first,square_pair_second,square_pair_third):
            with self.assertRaises(ValueError): func(0)
        with self.assertRaises(ValueError): square_pair_first(F(1,4))
        with self.assertRaises(ValueError): pair_cancel(6,9,1)
        with self.assertRaises(ValueError): complement_subtraction(5,3,-1)
