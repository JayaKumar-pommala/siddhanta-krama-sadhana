"""Cycle 08: original cases and independent exact-arithmetic comparisons."""
from fractions import Fraction as F
from itertools import product
import unittest
from src.lilavati_progression_and_solids import (progression_count, metre_class_counts,
    right_side_root, pointed_excavation, brick_course_measure)
from src.lilavati_math import progression_increment, geometric_sum, geometric_power, circle_measures, brick_count
from src.lilavati_root_and_remainder import source_unit_parts
from src.lilavati_procedures import excavation_volume
from src.lilavati_series_and_circle import sampled_excavation_volume
from src.karani import rational_root

class TestCycle08(unittest.TestCase):
    def test_original_progression(self):
        self.assertEqual(progression_increment(80,7,2), F(22,7))
        self.assertEqual(2+6*F(22,7), F(146,7))
        self.assertEqual(progression_count(360,3,2),18)
    def test_inverse_grid(self):
        for a,d,n in product(range(1,11),range(1,11),range(1,31)):
            first,inc=F(a,3),F(d,7)
            total=sum(first+i*inc for i in range(n))
            self.assertEqual(progression_count(total,first,inc),n)
    def test_inverse_rejects(self):
        for args in ((1,2,1),(2,1,1),(0,2,1),(2,1,0),(6,1,-1)):
            with self.assertRaises(ValueError): progression_count(*args)
    def test_geometric_and_currency(self):
        self.assertEqual(geometric_sum(2,2,30),2147483646)
        self.assertEqual(source_unit_parts(F(2147483646,20480),(16,16,4,20)),((104857,9,9,2,6),F(0)))
        self.assertEqual(geometric_sum(2,3,7),2186)
        for r,n in product(range(1,11),range(1,26)):
            self.assertEqual(geometric_power(r,n),r**n)
            self.assertEqual(geometric_sum(2,r,n),sum(2*r**i for i in range(n)))
    def test_metre_original(self):
        self.assertEqual(metre_class_counts(8),(256,65280,4294901760))
        self.assertEqual(sum(metre_class_counts(8)),4294967296)
    def test_metre_enumeration(self):
        for n in range(1,5):
            m=2**n; counts=[0,0,0]
            for a,b,c,d in product(range(m),repeat=4):
                counts[0 if a==b==c==d else 1 if a==c and b==d else 2]+=1
            self.assertEqual(tuple(counts),metre_class_counts(n))
        with self.assertRaises(ValueError): metre_class_counts(0)
    def test_right_triangle(self):
        self.assertEqual(rational_root(right_side_root(3,4).radicand),5)
        self.assertEqual(rational_root(right_side_root(3,5,'koti').radicand),4)
        self.assertEqual(rational_root(right_side_root(4,5,'bhuja').radicand),3)
        for a,b in product(range(1,26),repeat=2):
            self.assertEqual(right_side_root(a,b).radicand,a*a+b*b)
        with self.assertRaises(ValueError): right_side_root(5,3,'koti')
    def test_original_excavations(self):
        self.assertEqual(sampled_excavation_volume([10,11,12],[6,5,7],[2,4,3]),198)
        self.assertEqual(excavation_volume(10,12,5,6,7),490)
        self.assertEqual(pointed_excavation(144,9),(1296,432))
        for profile,expected in [('sukshma',(F(3927,10),F(1309,10))),('sthula',(F(2750,7),F(2750,21)))]:
            self.assertEqual(pointed_excavation(circle_measures(10,profile)[1],5),expected)
    def test_solid_grid(self):
        for l,w,h in product(range(1,11),range(1,11),range(1,6)):
            uniform,pointed=pointed_excavation(l*w,h)
            self.assertEqual(uniform,l*w*h)
            self.assertEqual(pointed,excavation_volume(l,w,0,0,h))
        with self.assertRaises(ValueError): pointed_excavation(-1,2)
    def test_original_brick(self):
        self.assertEqual(brick_course_measure(8,5,3,18,12,3),(120,F(3,64),2560,24))
        self.assertEqual(brick_count(40,3,F(3,64)),2560)
    def test_brick_grid(self):
        for l,w,h in product(range(1,11),range(1,11),range(1,6)):
            v,b,n,c=brick_course_measure(l,w,h,18,12,3)
            self.assertEqual(n*b,l*w*h)
            self.assertEqual(c*F(3,24),h)
        self.assertEqual(brick_course_measure(1,1,F(1,7),18,12,3)[3],F(8,7))
        with self.assertRaises(ValueError): brick_course_measure(1,1,1,1,1,0)
