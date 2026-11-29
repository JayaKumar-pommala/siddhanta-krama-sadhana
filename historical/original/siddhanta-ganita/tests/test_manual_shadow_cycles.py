"""Independent exact checks of the two integrated manual shadow procedures."""
from fractions import Fraction as F
import unittest
from src.lilavati_two_shadow import shadow_pair, two_shadow_height
from src.lilavati_procedures import lamp_shadow

class TestManualShadowCycles(unittest.TestCase):
    def test_original_pair(self):
        self.assertEqual(shadow_pair(19,13),(F(7,2),F(45,2),F(25,2),F(51,2)))
    def test_rational_shadow_pairs(self):
        for t in range(12,61):
            for u in range(t+1,62):
                a,b=(F(t)-F(144,t))/2,(F(u)-F(144,u))/2
                k,l=(F(t)+F(144,t))/2,(F(u)+F(144,u))/2
                self.assertEqual(shadow_pair(b-a,l-k),(a,b,k,l))
    def test_lamp_original(self):
        self.assertEqual(two_shadow_height(12,8,12,52),(156,(104,156),(96,144)))
    def test_lamp_configurations(self):
        for g in range(1,5):
            for extra in range(1,11):
                H=g+extra
                for b in range(1,11):
                    for move in range(1,5):
                        s1,s2=lamp_shadow(g,H,b),lamp_shadow(g,H,b+move)
                        t=move+s2-s1
                        self.assertEqual(two_shadow_height(g,s1,s2,t),(H,(b+s1,b+move+s2),(b,b+move)))
    def test_invalid_geometry(self):
        for args in [(12,8,8,52),(12,8,12,4),(0,8,12,52)]:
            with self.assertRaises(ValueError): two_shadow_height(*args)
        for args in [(1,1),(2,3),(3,1,-1)]:
            with self.assertRaises(ValueError): shadow_pair(*args)
