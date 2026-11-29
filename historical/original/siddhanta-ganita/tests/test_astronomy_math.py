"""Native algebraic and source-defined boundary tests; no external model."""
import unittest
from fractions import Fraction as F
from src.astronomy_math import *

class ExpandedMilestones(unittest.TestCase):
    def test_shadow_triangle(self):
        self.assertEqual(shadow_triangle(12,9),15)
        with self.assertRaises(ValueError): shadow_triangle(0,9)
    def test_latitude(self):
        a,j,k=equinox_latitude(12,9)
        self.assertEqual((j,k),(F(3*3438,5),F(4*3438,5)))
        self.assertEqual(equinox_latitude(12,-9)[0],-a)
        self.assertEqual(equinox_latitude(12,0)[0],0)
    def test_noon(self):
        self.assertEqual(noon_shadow(1440,1440),(0,12))
        self.assertEqual(noon_shadow(-1800,0)[0],-noon_shadow(1800,0)[0])
        with self.assertRaises(ValueError): noon_shadow(5400,0)
    def test_day_circle(self):
        self.assertEqual(day_circle(0),3438)
        self.assertEqual(day_circle(5400),0)
    def test_day_night(self):
        self.assertEqual(day_night(1800,0).day,10800)
        for p in range(-4800,4801,300):
            for d in range(-1440,1441,240):
                a,b=day_night(p,d),day_night(-p,d)
                self.assertEqual(a.day+a.night,21600)
                self.assertEqual(a.day,b.night)
                self.assertGreaterEqual(a.day,0)
        self.assertEqual(day_night(4800,1440).state,'continuous_day')
        self.assertEqual(day_night(4800,-1440).state,'continuous_night')
    def test_rising(self):
        p=rising_periods((0,0,0))
        self.assertEqual(p[:3],(1670,1795,1935))
        p=rising_periods((100,75,25))
        self.assertEqual(sum(p),21600)
        self.assertEqual(p,(1570,1720,1910,1960,1870,1770,1770,1870,1960,1910,1720,1570))
        self.assertEqual(p[:6],p[6:][::-1])
        for a in range(0,21600,225):
            for t in (-21601,-1,0,1,2000,21601):
                self.assertEqual(rising_advance(rising_advance(a,t,p),-t,p),a)
        self.assertEqual(rising_advance(0,p[0],p),1800)
    def test_eclipse_geometry(self):
        a=eclipse_geometry(30,50,0,720)
        self.assertEqual((a.state,a.grasp,a.outer_half_nadi,a.inner_half_nadi),('total',30,F(10,3),F(5,6)))
        self.assertEqual(eclipse_geometry(50,30,0,720).state,'contained_smaller')
        self.assertEqual(eclipse_geometry(30,50,41,720).state,'none')
        self.assertEqual(eclipse_geometry(30,50,40,720).state,'external_tangent')
        self.assertEqual(eclipse_geometry(30,50,24,720).outer_half_nadi,F(8,3))
    def test_nati(self):
        self.assertEqual(solar_nati(0,720),(0,0,0))
        self.assertEqual(solar_nati(3438,720),(48,F(1719,35),49))
    def test_planet_mean(self):
        self.assertEqual(YUGA_SAVANA_DAYS,1577917828)
        for b in YUGA_REVOLUTIONS:
            self.assertEqual(mean_position(b,YUGA_SAVANA_DAYS,123),123)
        self.assertEqual(mean_position('sun',0,500),500)
        self.assertGreater(mean_position('moon_node',1),21000)
    def test_manda(self):
        self.assertEqual(manda_magnitude(0,14,13),0)
        self.assertEqual(manda_magnitude(5400,360,360),5400)
        self.assertEqual(manda_magnitude(2700,14,13),manda_magnitude(8100,14,13))
    def test_instrument(self):
        self.assertEqual(water_clock_nadi(60),60)
        with self.assertRaises(ValueError): water_clock_nadi(-1)
    def test_projection(self):
        self.assertEqual(projection_circles(30,50,F(1,2)),(49,20,F(15,2)))
        with self.assertRaises(ValueError): projection_circles(0,50)

    def test_local_rising(self):
        self.assertEqual(local_rising_periods(0),rising_periods((0,0,0)))
        p=local_rising_periods(1800)
        self.assertEqual(sum(p),21600)
        self.assertEqual(p[:6],p[6:][::-1])
        self.assertLess(p[0],1670)
    def test_visibility(self):
        self.assertEqual(visibility_threshold('mars'),1020)
        self.assertEqual(visibility_by_kalamsa('jupiter',660),'boundary')
        self.assertEqual(visibility_by_kalamsa('venus',500,'larger'),'above')
        self.assertEqual(visibility_by_kalamsa('venus',500,'smaller'),'below')
        with self.assertRaises(ValueError): visibility_threshold('venus')
    def test_three_points(self):
        self.assertEqual(three_point_circle([(0,1),(1,0),(0,-1)]),(0,0,1))
        with self.assertRaises(ValueError): three_point_circle([(0,0),(1,1),(2,2)])
