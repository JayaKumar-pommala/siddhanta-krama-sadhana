"""Independent arithmetic/coordinate checks of the native cycle-05 kernels."""
import unittest
from fractions import Fraction as F
from src.lilavati_proportion_and_geometry import *
from src.lilavati_procedures import compound_proportion,inverse_proportion,allocate_proportion

class Cycle05(unittest.TestCase):
    def test_original_proportions(self):
        self.assertEqual([inverse_proportion(*x) for x in [(16,32,20),(2,4,6),(10,1,15),(7,100,5)]],[F(128,5),F(4,3),F(2,3),140])
        self.assertEqual(compound_proportion(5,[(1,12),(100,16)]),F(48,5))
        self.assertEqual(compound_proportion(F(26,5),[(F(4,3),F(16,5)),(100,F(125,2))]),F(39,5))
        self.assertEqual(compound_proportion(100,[(3,F(1,2)),(8,F(7,2)),(8,1)]),F(175,192))
        pairs=[(12,8),(16,12),(14,10),(30,14)]
        self.assertEqual(compound_proportion(100,pairs),F(50,3))
        self.assertEqual(compound_proportion(8,pairs+[(1,6)]),8)
        self.assertEqual(exchanged_quantity(10,16,300,1,30),16)
        self.assertEqual(allocate_proportion(300,[51,68,85]),(75,100,125))
    def test_inverse_examples(self):
        # LIL-083 recovers elapsed months and capital via inverse roles.
        self.assertEqual(F(48,5)*100/(5*16),12)
        self.assertEqual(F(48,5)*100/(5*12),16)
    def test_original_interest(self):
        self.assertEqual(split_principal_interest(1000,100,1,5,12),(625,375))
        self.assertEqual(equal_interest_allocation(94,[(100,1,5,7),(100,1,3,10),(100,1,4,5)]),((24,28,42),F(42,5)))
    def test_accrual_grid(self):
        for p in range(1,11):
            for i in range(1,11):
                for t in range(0,11):
                    original=F(13,7); interest=original*i*t/p
                    self.assertEqual(split_principal_interest(original+interest,p,1,i,t),(original,interest))
    def test_equal_interest_grid(self):
        for i in range(1,9):
            for j in range(1,9):
                for t in range(1,9):
                    terms=[(100,1,i,t),(100,1,j,9-t)]
                    shares,f=equal_interest_allocation(94,terms)
                    self.assertEqual(sum(shares),94)
                    self.assertEqual(shares[0]*i*t/100,f)
                    self.assertEqual(shares[1]*j*(9-t)/100,f)
    def test_exchange_grid(self):
        for a in range(1,10):
            for b in range(1,10):
                for p in range(1,10):
                    self.assertEqual(exchanged_quantity(7,p,a,3,b)*F(3,b),F(7*p,a))
    def test_original_geometry(self):
        self.assertEqual(triangle_components(75,68,77),(F(144,5),F(308,5)**2))
        self.assertEqual(quadrilateral_diagonal_exact(77,68,75,51,40),(32,45,60,24,7225,3234))
        self.assertEqual(parallel_side_geometry(60,25,52,39),(F(172,5),F(38016,25),5049,2176,F(85,2)**2*F(38016,25)))
    def test_geometry_grid(self):
        # Triangle with height rational by right-triangle integer pairs; use
        # scaled original two-triangle construction.
        for scale in range(1,51):
            p,q,h,k,d2,area=quadrilateral_diagonal_exact(77*scale,68*scale,75*scale,51*scale,40*scale)
            self.assertEqual((p,q,h,k,d2,area),(32*scale,45*scale,60*scale,24*scale,7225*scale**2,3234*scale**2))
    def test_invalid(self):
        for call,args in [(exchanged_quantity,(1,1,0,1,1)),(equal_interest_allocation,(1,[(1,1,0,1)])),(split_principal_interest,(1,0,1,1,1)),(triangle_components,(1,1,3)),(parallel_side_geometry,(2,2,1,1))]:
            with self.assertRaises(ValueError):call(*args)
