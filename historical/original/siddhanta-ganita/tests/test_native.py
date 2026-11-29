"""Acceptance tests for textual data, exact arithmetic and explicit boundaries.

Run from repo root: python -m unittest discover -s tests -v.
The exhaustive grid establishes round-trip behavior of the interpolant,
not physical accuracy. Modern numerical comparison is a separate script.
"""
import unittest
from fractions import Fraction as F
from decimal import Decimal
from src import *
from src.profiles import SS_JYA, SS_VERSED, AB_DIFF, AB_JYA
from src.numerals import AB_WORDS, decode_ab_word
from src.jya import quadrant_versed_lookup
from src.prana import seconds_to_prana, prana_to_time_degrees, rotation_kala_to_sidereal_prana
from src.recurrence import recurrence_exact
from src.geometry import geometric_table, jya_from_sagitta, sagitta_from_jya, half_angle_jya, rotate_components


class NativeTests(unittest.TestCase):
    """Verify the canonical profiles independently of modern trigonometry."""
    def test_decoded_tables(self):
        self.assertEqual(tuple(map(decode_ab_word, AB_WORDS)), AB_DIFF)
        self.assertEqual(AB_JYA, SS_JYA)
        self.assertEqual(SS.versed, SS_VERSED)
        self.assertEqual(sum(AB_DIFF), R)
        self.assertNotEqual(SS.identifier, AB.identifier)

    def test_nodes(self):
        for profile in (SS,AB):
            for n in range(25):
                a = n*STEP
                self.assertEqual(jya(a,profile),SS_JYA[n])
                self.assertEqual(inverse_jya(SS_JYA[n],profile),a)
                self.assertEqual(utkrama_jya(a,profile),SS_VERSED[n])

    def test_exhaustive_quadrant(self):
        for profile in (SS,AB):
            for a in range(QUADRANT+1):
                y = jya(a,profile)
                self.assertEqual(inverse_jya(y,profile),a)
                self.assertEqual(utkrama_jya(a,profile),quadrant_versed_lookup(a,profile))
                self.assertEqual(jya(a+TURN,profile),y)
                self.assertEqual(jya(-a,profile),-y)

    def test_signed_and_fractional(self):
        for a,y,k in [(0,0,R),(5400,R,0),(10800,0,-R),(16200,-R,0),(21600,0,R),(-1800,-1719,2978)]:
            self.assertEqual(jya(a),y)
            self.assertEqual(koti_jya(a),k)
        self.assertEqual(utkrama_jya(10800),2*R)
        self.assertEqual(inverse_jya(jya('1440.125')),F('1440.125'))
        self.assertEqual(inverse_jya('-698.5'),-inverse_jya('698.5'))
        self.assertEqual(degrees_to_kala('3.75'),225)
        self.assertEqual(kala_to_degrees(225),F(15,4))

    def test_declination(self):
        self.assertEqual(jya(1440),1397)
        self.assertEqual(declination_ss(5400),1440)
        self.assertEqual(declination_ss(16200),-1440)
        self.assertEqual(declination_ss(1800),F(675)+F(225)*F('27.5')/219)
        self.assertEqual(declination_ss(10800),0)

    def test_time(self):
        self.assertEqual(prana_to_seconds(3438,86400),13752)
        self.assertEqual(prana_to_time_degrees(360),6)
        self.assertEqual(rotation_kala_to_sidereal_prana(sidereal_prana_to_rotation_kala(-225)),-225)
        for model in (86400,'86164.0905'):
            self.assertEqual(seconds_to_prana(prana_to_seconds('3438.1',model),model),F('3438.1'))

    def test_geometry(self):
        g=geometric_table()
        self.assertEqual(len(g),25)
        self.assertTrue(all(a<b for a,b in zip(g,g[1:])))
        self.assertLess(abs(g[-1]-Decimal(R)),Decimal('1e-44'))
        self.assertLess(abs(g[8]-Decimal(1719)),Decimal('1e-44'))
        self.assertEqual(jya_from_sagitta(R),R)
        self.assertEqual(sagitta_from_jya(0),0)
        self.assertEqual(sagitta_from_jya(0,major=True),2*R)
        self.assertEqual(half_angle_jya(-R),R)
        self.assertEqual(rotate_components(R,0,R,0),(0,-R))
        self.assertEqual(1719**2+2978**2-R**2,3601)

    def test_recurrence(self):
        self.assertEqual(recurrence_exact(2),(0,225,449))
        self.assertAlmostEqual(float(recurrence_exact()[-1]),3375.407295,places=6)
        self.assertNotEqual(recurrence_exact()[-1],R)

    def test_invalid_inputs(self):
        for call in (lambda: jya(1.1),lambda: jya(True),lambda: jya('nan'),lambda: quadrant_lookup(-1),lambda: quadrant_lookup(5401),lambda: inverse_jya(3439),lambda: prana_to_seconds(1,0),lambda: seconds_to_prana(1,-1),lambda: recurrence_exact(0),lambda: recurrence_exact(2.0),lambda: sagitta_from_jya(3439),lambda: jya_from_sagitta(-1),lambda: geometric_table(2),lambda: decode_ab_word('का'),lambda: TableProfile('x','x',(0,1,3438)),lambda: TableProfile('x','x',(0,)*24+(3438,))):
            with self.assertRaises((TypeError,ValueError)):
                call()


if __name__ == '__main__':
    unittest.main()
