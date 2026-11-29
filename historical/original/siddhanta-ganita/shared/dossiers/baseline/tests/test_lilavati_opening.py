"""Reproduce opening Līlāvatī problems and audit native arithmetic domains."""
import unittest
from fractions import Fraction as F
from src.lilavati_arithmetic import *
from src.lilavati_procedures import reverse_operations,ishta_scale,square_shift
from src.arithmetic import fraction_add,fraction_multiply,fraction_divide

class OpeningExamples(unittest.TestCase):
    def test_13(self):
        s=sum((2,5,32,193,18,10,100)); self.assertEqual((s,10000-s),(360,9640))
    def test_17_18(self):
        self.assertEqual(multiply_by_places(135,12),(1620,(270,1350)))
        for parts in [(4,8),(10,2),(20,-8)]: self.assertEqual(multiply_by_parts(135,parts),1620)
        self.assertEqual(multiply_by_factor_split(135,12,3),1620)
        for a,b in [(1620,12),(540,4),(405,3)]: self.assertEqual(divide_by_places(a,b)[:2],(135,0))
    def test_21_23(self):
        for n,s in [(9,81),(14,196),(297,88209),(10005,100100025)]:
            self.assertEqual(square_shift(n,3),s); self.assertEqual(square_root(s).root,n)
        for n,s in [(4,2),(9,3)]: self.assertEqual(square_root(n).root,s)
    def test_27_29(self):
        for n,c in [(9,729),(27,19683),(125,1953125)]:
            self.assertEqual(n*n*n,c); self.assertEqual(cube_root(c).root,n)
    def test_31_33(self):
        self.assertEqual(F(3)+F(1,5)+F(1,3),F(53,15))
        self.assertEqual(common_denominator(1,63,1,14,7),(2,9,126))
        self.assertEqual(F(1,14)-F(1,63),F(1,18))
        self.assertEqual(fraction_chain([F(1,2),F(2,3),F(3,4),F(1,5),F(1,16),F(1,4)]),F(1,1280))
        self.assertEqual(1280*F(1,1280),1)
    def test_35_36(self):
        self.assertEqual((2+F(1,4),3-F(1,4)),(F(9,4),F(11,4)))
        self.assertEqual(self_share_chain(F(1,4),[F(1,3),F(1,2)]),F(1,2))
        self.assertEqual(self_share_chain(F(2,3),[-F(1,8),-F(3,7)]),F(1,3))
        self.assertEqual(self_share_chain(F(1,2),[-F(1,8),F(9,7)]),1)
    def test_38_44(self):
        v=sum([F(1,5),F(1,4),F(1,3),F(1,2),F(1,6)]); self.assertEqual((v,3-v),(F(29,20),F(31,20)))
        self.assertEqual(F(7,3)*F(15,7),5); self.assertEqual(F(1,2)*F(1,3),F(1,6))
        self.assertEqual(5/F(7,3),F(15,7)); self.assertEqual(F(1,6)/F(1,3),F(1,2))
        for power,expected in [(2,F(49,4)),(3,F(343,8))]:
            self.assertEqual(F(7,2)**power,expected);self.assertEqual(rational_power_root(expected,power),F(7,2))
    def test_47_ordinary_cases(self):
        self.assertEqual(0+5,5); self.assertEqual(square_root(0).root,0);self.assertEqual(cube_root(0).root,0)
        self.assertEqual((0**2,0**3,5*0),(0,0,0))
        # Textual special cancellation only; never evaluate 10/0 in rational arithmetic.
        self.assertEqual(F(63)/(3*(1+F(1,2))),14)
    def test_50_54(self):
        ops=[('multiply',3),('self_share',F(3,4)),('divide',7),('self_share',-F(1,3)),('square',None),('subtract',52),('root',None),('add',8),('divide',10)]
        self.assertEqual(reverse_operations(2,ops),28)
        self.assertEqual(ishta_scale(3,F(17,4),68),48)
        self.assertEqual(6/(1-F(1,3)-F(1,5)-F(1,6)-F(1,4)),120)
        self.assertEqual(initial_from_remainder(63,[F(1,2),F(2,9),F(1,4),F(6,10)]),540)
    def test_175_trapezium(self):
        self.assertEqual(F(11+22,2)*12,198)
        self.assertEqual(F(5*12,2)+6*12+F(16*12,2),198)
        self.assertEqual((5**2+12**2,16**2+12**2),(13**2,20**2))
    def test_layout_properties(self):
        for a in range(101):
            for b in range(1,51):
                self.assertEqual(multiply_by_places(a,b)[0],a*b)
                self.assertEqual(divide_by_places(a,b)[:2],divmod(a,b))
        with self.assertRaises(ValueError): rational_power_root(2,2)
        with self.assertRaises(ValueError): initial_from_remainder(0,[1])

if __name__=='__main__': unittest.main()
