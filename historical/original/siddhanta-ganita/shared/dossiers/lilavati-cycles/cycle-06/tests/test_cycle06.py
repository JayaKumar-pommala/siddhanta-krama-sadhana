"""Exact examples and independent invariants for cycle 06."""
import unittest
from fractions import Fraction as F
from src.lilavati_mixtures_and_constructions import *

class Cycle06(unittest.TestCase):
    def test_distribution(self):
        self.assertEqual(proportional_shares(300,[51,68,85]),(75,100,125))
    def test_bundle(self):
        self.assertEqual(commodity_bundle(F(13,64),[(1,F(7,2),2),(1,8,1)]),((F(7,12),F(7,24)),(F(1,6),F(7,192))))
        self.assertEqual(commodity_bundle(16,[(32,1,1),(F(1,8),1,16),(F(1,8),F(1,2),8)]),((F(4,9),F(64,9),F(32,9)),(F(128,9),F(8,9),F(8,9))))
    def test_gems(self):
        self.assertEqual(equal_gem_values([8,10,100,5],1,96),((24,16,1,96),233))
        self.assertEqual(equal_gem_values([8,10,100,5]),((576,384,24,2304),5592))
    def test_gold(self):
        lots=[(10,13),(4,12),(2,11),(4,10)]
        self.assertEqual(gold_grade(lots),(20,12,240))
        self.assertEqual(refined_gold(lots,mass=16),15)
        self.assertEqual(refined_gold(lots,grade=16),15)
        self.assertEqual(unknown_gold_grade([(8,10),(2,11)],6,12),15)
        self.assertEqual(unknown_gold_mass([(3,10),(1,14)],16,12),1)
        self.assertEqual(two_gold_weights(10,16,12),(4,2))
    def test_diagonals(self):
        self.assertEqual(prescribed_diagonal_squares([25,39,60,52]),(3136,3969))
        self.assertEqual(constructed_quad_from_right_triangles((3,4,5),(5,12,13)),((25,39,60,52),(56,63),65))
        self.assertEqual(commentary_circumradius_squared([25,39,60,52]),F(4225,4))
    def test_suchi(self):
        args=(300,(189,224),(195,260),(315,280),(48,132))
        self.assertEqual(sandhi_segments(*args),((252,168),(64,99),(80,165)))
        self.assertEqual(diagonal_crossing(300,(189,224),(48,132)),((225,400),144,(108,192)))
        self.assertEqual(suchi_extension(300,(189,224),(48,132),(195,260)),((F(1536,17),F(3564,17)),F(6048,17),(F(6240,17),F(7020,17))))
    def test_parameter_grids(self):
        for a in range(1,11):
            for b in range(1,11):
                for k in range(1,11):
                    vals,total=equal_gem_values([a+3,b+3,k+3],1)
                    counts=[a+3,b+3,k+3]
                    self.assertTrue(all((n-2)*vals[i]+sum(v for j,v in enumerate(vals) if j!=i)==total for i,n in enumerate(counts)))
                    t=gold_grade([(a,4),(b,8),(k,12)])[1]
                    self.assertEqual(unknown_gold_grade([(a,4),(b,8)],k,t),12)
        for m in range(1,16):
            for n in range(1,16):
                sides,diags,_=constructed_quad_from_right_triangles((3*m,4*m,5*m),(5*n,12*n,13*n))
                self.assertEqual(prescribed_diagonal_squares(sides),tuple(x*x for x in diags))
                self.assertEqual(commentary_circumradius_squared(sides),F((65*m*n)**2,4))
    def test_domain(self):
        for fn,args in [(equal_gem_values,([3,3,3],)),(unknown_gold_mass,([(1,10)],12,12)),(prescribed_diagonal_squares,([1,1,1,3],)),(two_gold_weights,(10,16,17))]:
            with self.assertRaises(ValueError):fn(*args)
