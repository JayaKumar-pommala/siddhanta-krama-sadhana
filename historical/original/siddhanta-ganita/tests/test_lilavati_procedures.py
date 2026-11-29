"""Exact examples and boundary/invariant checks for the new LIL profile."""
import unittest
from fractions import Fraction as F
from src.lilavati_procedures import *

class LilavatiTests(unittest.TestCase):
    def test_square(self):
        for n in range(-20,21):
            for e in range(-10,11): self.assertEqual(square_shift(n,e),n*n)
    def test_fraction(self):
        self.assertEqual(fraction_adjust(F(1,4),F(1,3)),F(1,3))
        self.assertEqual(fraction_adjust(F(1,3),F(1,2)),F(1,2))
    def test_reverse(self):
        ops=[('multiply',3),('add',2),('square',None)]
        self.assertEqual(reverse_operations(289,ops),5)
        self.assertEqual(reverse_operations(8,[('self_share',F(-1,3))]),12)
        with self.assertRaises(ValueError): reverse_operations(2,[('square',None)])
    def test_ishta(self): self.assertEqual(ishta_scale(6,15,35),14)
    def test_square_difference(self):
        for a in range(1,20):
            for b in range(a): self.assertEqual(square_difference_pair(a*a-b*b,a-b),(a,b))
    def test_root_quantity(self):
        self.assertEqual(root_quantity_solutions(1240,9),(961,))
        self.assertEqual(root_quantity_solutions(-6,-5),(4,9))
        self.assertEqual(root_quantity_solutions(-100,1),())
    def test_proportions(self):
        self.assertEqual(inverse_proportion(7,100,5),140)
        self.assertEqual(compound_proportion(5,[(100,16),(1,12)]),F(48,5))
    def test_allocation(self):
        self.assertEqual(allocate_proportion(300,[51,68,85]),(75,100,125))
        self.assertEqual(alloy_ratio(10,16,12),(4,2))
        self.assertEqual(allocate_proportion(30,alloy_ratio(10,16,12)),(20,10))
    def test_fill(self): self.assertEqual(filling_time([1,F(1,2),F(1,3),F(1,6)]),F(1,12))
    def test_accumulated(self):
        for n in range(101): self.assertEqual(accumulated_sums(n),sum(i*(i+1)//2 for i in range(1,n+1)))
    def test_right_triangle(self):
        for p in range(2,40):
            for q in range(1,p):
                a,b,c=right_triangle(p,q); self.assertEqual(a*a+b*b,c*c)
    def test_triangle(self):
        x,y,h,a=triangle_measure(14,13,15)
        self.assertEqual((x,y,h.radicand,a.radicand),(5,9,144,7056))
        self.assertLess(triangle_measure(9,10,17)[0],0)
        with self.assertRaises(ValueError): triangle_measure(1,2,3)
    def test_chord(self):
        self.assertEqual(approximate_chord(240,18,1),F(4080,97))
        self.assertEqual(approximate_chord(240,18,9),240)
        self.assertEqual(approximate_chord(240,18,0),0)
        for a in range(19): self.assertEqual(approximate_chord(240,18,a),approximate_chord(240,18,18-a))
    def test_excavation(self):
        self.assertEqual(excavation_volume(10,12,5,6,7),490)
        self.assertEqual(excavation_volume(12,12,0,0,9),432)
        self.assertEqual(excavation_volume(3,4,3,4,5),60)
    def test_lamp(self):
        for h in range(1,10):
            for H in range(h+1,20):
                s=lamp_shadow(h,H,12); self.assertEqual(lamp_height(h,12,s),H)
if __name__=='__main__': unittest.main()
