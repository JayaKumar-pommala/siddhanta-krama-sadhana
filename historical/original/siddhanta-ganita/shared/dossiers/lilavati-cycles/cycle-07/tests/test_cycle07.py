"""Independent arithmetic and native-to-native tests for cycle 07."""
from fractions import Fraction as F
from itertools import product
import unittest
from src.lilavati_series_and_circle import *
from src.lilavati_math import circle_measures, full_chord, diameter_from_chord, progression_first, progression_increment
from src.lilavati_procedures import approximate_chord
from src.karani import rational_root
from src.series import progression_sum, square_sum, cube_sum

class TestCycle07(unittest.TestCase):
    def test_selection(self):
        for n in range(13):
            counts=[0]*(n+1)
            for bits in product((0,1), repeat=n):
                counts[sum(bits)]+=1
            self.assertEqual(selection_row(n),tuple(counts))
        self.assertEqual(sum(selection_row(24)),16777216)
        self.assertEqual(sum(selection_row(8)[1:]),255)
        self.assertEqual(sum(selection_row(6)[1:]),63)

    def test_accumulation(self):
        for n in range(301):
            s,t=accumulated_sums(n)
            self.assertEqual(s,sum(range(1,n+1)))
            self.assertEqual(t,sum(sum(range(1,i+1)) for i in range(1,n+1)))
            self.assertEqual(square_sum(n),sum(i*i for i in range(1,n+1)))
            self.assertEqual(cube_sum(n),sum(i**3 for i in range(1,n+1)))

    def test_progression(self):
        self.assertEqual(progression_sum(4,5,15),585)
        self.assertEqual(progression_sum(7,5,8),196)
        self.assertEqual(progression_first(105,7,3),6)
        self.assertEqual(progression_increment(80,7,2),F(22,7))
        for a,d,n in product(range(1,11),range(1,11),range(2,21)):
            s=sum(a+i*d for i in range(n))
            self.assertEqual(progression_sum(a,d,n),s)
            self.assertEqual(progression_first(s,n,d),a)
            self.assertEqual(progression_increment(s,n,a),d)

    def test_circle_profiles(self):
        self.assertEqual(circle_measures(7),(F(27489,1250),F(192423,5000),F(192423,1250),F(448987,2500)))
        for d in range(1,101):
            for profile in ('sukshma','sthula'):
                area,rough_v=alternate_area_and_volume(d,profile)
                self.assertEqual(area,circle_measures(d,profile)[1])
                self.assertEqual(rough_v,circle_measures(d,'sthula')[3])

    def test_sagitta(self):
        self.assertEqual(minor_sagitta(10,6)[0]-rational_root(minor_sagitta(10,6)[1].radicand),1)
        for d in range(1,51):
            for j in range(d+1):
                r,k=minor_sagitta(d,j)
                self.assertEqual(k.radicand,r*r-F(j*j,4))
                root=rational_root(k.radicand)
                if root is not None and r-root>0:
                    self.assertEqual(full_chord(d,r-root).radicand,j*j)
                    self.assertEqual(diameter_from_chord(j,r-root),d)

    def test_polygon(self):
        self.assertEqual(tuple(polygon_side(2000,i) for i in range(3,10)),
                         tuple(F(x,60) for x in (103923,84853,70534,60000,52055,45922,41031)))
        for d in range(1,101):
            vals=[polygon_side(d,i) for i in range(3,10)]
            self.assertEqual(vals[3],F(d,2))
            self.assertTrue(all(a>b for a,b in zip(vals,vals[1:])))

    def test_inverse(self):
        for d,c in product((1,7,240,3438),range(2,61)):
            for a in range(c//2+1):
                j=approximate_chord(d,c,a)
                h,k=approximate_minor_arc(d,c,j)
                self.assertEqual(h-rational_root(k.radicand),a)
                self.assertEqual(approximate_chord(d,c,c-a),j)
        source=(42,82,120,154,184,208,226,236,240)
        # Rounded source inverse verified without a floating root: a lies
        # in the rounding interval of radius 1/2 about the target integer.
        for a,j in enumerate(source,1):
            h,k=approximate_minor_arc(240,18,j)
            lower=max(F(0),h-a-F(1,2)); upper=h-a+F(1,2)
            self.assertTrue(lower**2<=k.radicand<=upper**2)
        normalized=tuple(round(approximate_chord(240,18,a)) for a in range(1,10))
        self.assertEqual(normalized,(42,82,120,154,184,208,225,236,240))

    def test_excavation(self):
        self.assertEqual(sampled_excavation_volume([10,11,12],[6,5,7],[2,4,3]),198)
        for l,w,d in product(range(2,12),repeat=3):
            self.assertEqual(sampled_excavation_volume([l-1,l+1],[w-1,w,w+1],[d-1,d+1]),l*w*d)

    def test_domains(self):
        for fn,args in ((selection_row,(-1,)),(accumulated_sums,(1.2,)),(polygon_side,(1,10)),(minor_sagitta,(10,11)),(approximate_minor_arc,(1,18,2)),(sampled_excavation_volume,([], [1],[1])),(alternate_area_and_volume,(1,'unknown'))):
            with self.assertRaises(ValueError): fn(*args)
