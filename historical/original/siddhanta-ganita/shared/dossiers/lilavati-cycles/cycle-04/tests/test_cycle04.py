"""Exact original numerical checks; independent bounded enumerations.
Modern library enumeration is deliberately confined to tests, not production.
"""
import unittest
from fractions import Fraction as F
from itertools import product, permutations
from src.lilavati_root_and_remainder import scaled_root_quantity, source_unit_parts, merged_remainder_candidates, remainder_unfold
from src.lilavati_procedures import inverse_proportion
from src.combinatorics import fixed_digit_count, fixed_digit_sum, arrangement_count, positive_digit_sum_count

class TestCycle04(unittest.TestCase):
    def test_original_roots(self):
        cases=[(2,-F(7,2),1,16),(1240,9,1,961),(6,-10,F(7,8),144),(10,-4,F(1,2),100),(1,-F(1,2),F(1,9),36),(1200,18,F(4,3),576)]
        for v,c,s,n in cases:
            self.assertIn(n,scaled_root_quantity(v,c,s))
        self.assertEqual(2*scaled_root_quantity(1,-F(1,2),F(1,9))[0],72)
    def test_rational_root_grid(self):
        for s in (F(1,9),F(1,2),F(7,8),F(1),F(4,3)):
            for c in range(-10,11):
                for u in range(31):
                    v=s*u*u+c*u
                    solutions=scaled_root_quantity(v,c,s)
                    self.assertIn(u*u,solutions)
    def test_proportional_layouts(self):
        self.assertEqual(F(5,2)*9/F(3,7),F(105,2))
        self.assertEqual(source_unit_parts(F(105,2),(4,)),((52,2),F(0)))
        self.assertEqual(source_unit_parts(F(182,9),(16,16,4,20)),((20,3,8,3,11),F(1,9)))
        self.assertEqual(source_unit_parts(F(315,128),(16,4,4)),((2,7,1,2),F(0)))
        self.assertEqual(inverse_proportion(7,100,5),140)
    def test_combined_original(self):
        self.assertEqual(merged_remainder_candidates(5,10,63,7,14),(14,21,(14,)))
    def test_combined_exhaustive(self):
        for m in range(1,13):
            for a,b in product(range(1,9),repeat=2):
                for r,s in product(range(m),repeat=2):
                    _,_,actual=merged_remainder_candidates(a,b,m,r,s)
                    expected=tuple(x for x in range(m) if a*x%m==r and b*x%m==s)
                    self.assertEqual(actual,expected)
    def test_remainder_ladder(self):
        z=remainder_unfold(7,13,[60,60,30,12]); r=7
        for f,t in zip([60,60,30,12],z):
            self.assertEqual(f*t.multiplier-r,13*t.quotient); r=t.multiplier
    def test_arrangement_originals(self):
        for ds,n,s in [([2,8],2,110),([3,9,8],6,4440),(list(range(2,10)),40320,2463999975360),([2,2,1,1],6,9999),([4,8,5,5,5],20,1199988)]:
            self.assertEqual(fixed_digit_count(ds),n); self.assertEqual(fixed_digit_sum(ds),s)
            vals={int(''.join(map(str,p))) for p in permutations(ds)}
            self.assertEqual((len(vals),sum(vals)),(n,s))
        self.assertEqual(arrangement_count(9,6),60480)
        self.assertEqual(arrangement_count(10,10),3628800)
        self.assertEqual(arrangement_count(4,4),24)
    def test_digit_sum_bound(self):
        for k in range(1,6):
            counts={}
            for ds in product(range(1,10),repeat=k):
                s=sum(ds); counts[s]=counts.get(s,0)+1
            for s in range(k,k+9): self.assertEqual(positive_digit_sum_count(s,k),counts.get(s,0))
            with self.assertRaises(ValueError): positive_digit_sum_count(k+9,k)
        self.assertEqual(positive_digit_sum_count(13,5),495)
        self.assertEqual(sum(sum(ds)==14 for ds in product(range(1,10),repeat=5)),710)

if __name__=='__main__': unittest.main()
