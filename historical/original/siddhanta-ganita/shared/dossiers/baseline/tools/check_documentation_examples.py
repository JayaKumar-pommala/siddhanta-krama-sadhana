"""Check examples in the expanded research Markdown; not an observational test.

Expected values are supplied explicitly from the arithmetic documented in
research/NUMERICAL_EXAMPLES.md. Run from repo root. Decimal square roots
are tested with a declared finite tolerance. This utility does not alter
native source or canonical table files.
"""
from fractions import Fraction as F
from decimal import Decimal
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.jya import jya,koti_jya,utkrama_jya,inverse_jya
from src.geometry import jya_from_sagitta
from src.numerals import decode_ab_word
from src.profiles import SS,AB,AB_DIFF
from src.recurrence import recurrence_exact
from src.declination import declination_ss
from src.prana import sidereal_prana_to_rotation_kala,prana_to_time_degrees
from src.astronomy_math import (shadow_triangle,equinox_latitude,noon_shadow,day_circle,day_night,rising_periods,local_rising_periods,rising_advance,eclipse_geometry,solar_nati,mean_position,manda_magnitude,visibility_by_kalamsa,projection_circles,three_point_circle,water_clock_nadi,YUGA_SAVANA_DAYS)

records=[]
def exact(label,actual,expected):
    if actual!=expected: raise AssertionError(f'{label}: {actual!r} != {expected!r}')
    records.append({'case':label,'result':str(actual),'expected':str(expected),'status':'PASS'})
def near(label,actual,expected,tolerance):
    if abs(float(actual)-expected)>tolerance: raise AssertionError(label)
    records.append({'case':label,'result':str(actual),'expected':str(expected),'absolute_tolerance':tolerance,'status':'PASS'})

def main():
    exact('turn subdivisions',60*30*12,21600)
    exact('time hierarchy',6*60*60,21600)
    exact('AB numeral 16',decode_ab_word('धकि'),119)
    exact('AB sum',sum(AB_DIFF),3438)
    exact('SS and AB nodes',SS.values,AB.values)
    exact('verse 2.24 numeric complement',3438-2728,710)
    exact('first sine difference',jya(450)-jya(225),224)
    exact('forward 1440',jya(1440),1397)
    exact('inverse 1397',inverse_jya(1397),1440)
    exact('forward 1000',jya(1000),F(8870,9))
    exact('versed 1000',utkrama_jya(1000),F(1313,9))
    exact('inverse 8870/9',inverse_jya(F(8870,9)),1000)
    exact('quadrant II',(jya(7200),koti_jya(7200)),(2978,-1719))
    exact('rounded closure residual',1719**2+2978**2-3438**2,3601)
    near('geometry 1719',jya_from_sagitta(1719),2977.395338,1e-6)
    near('radius proportional approximation',F(216000000,62832),3437.738732,1e-6)
    near('recurrence last',recurrence_exact()[-1],3375.407295,1e-6)
    exact('rotation duration',sidereal_prana_to_rotation_kala(1080),1080)
    exact('time degrees',prana_to_time_degrees(720),12)
    exact('terrestrial cycle days',YUGA_SAVANA_DAYS,1577917828)
    exact('intercalary months',57753336-4320000-12*4320000,1593336)
    exact('tithi count difference',30*(57753336-4320000)-YUGA_SAVANA_DAYS,25082252)
    exact('declination at 1800',declination_ss(1800),F(102675,146))
    exact('declination maximum',declination_ss(5400),1440)
    exact('day circle',day_circle(1800),2978)
    d=day_night(1800,1440)
    exact('day/night total',d.day+d.night,21600)
    exact('day/night symmetry',day_night(1800,-1440).day,d.night)
    exact('shadow hypotenuse',shadow_triangle(12,9),15)
    exact('latitude and components',equinox_latitude(12,9),(F(134985,61),F(10314,5),F(13752,5)))
    exact('noon shadow and hypotenuse',noon_shadow(1800,0),(F(10314,1489),F(20628,1489)))
    p=rising_periods((100,80,20)); exact('rising example',p,(1570,1715,1915,1955,1875,1770,1770,1875,1955,1915,1715,1570))
    exact('local durations total',sum(local_rising_periods(1800)),21600)
    exact('sign traversal',rising_advance(0,1670,rising_periods((0,0,0))),1800)
    exact('lagna threshold boundary',visibility_by_kalamsa('jupiter',660),'boundary')
    e=eclipse_geometry(30,50,0,720)
    exact('central contact halves',(e.outer_half_nadi,e.inner_half_nadi),(F(10,3),F(5,6)))
    exact('offset contact inner',eclipse_geometry(30,50,6,720).inner_half_nadi,F(2,3))
    exact('linear partial grasp',eclipse_geometry(30,50,15,720).grasp,25)
    exact('nati alternatives',solar_nati(1719,720),(24,F(1719,70),F(49,2)))
    exact('one day mean Sun',mean_position('sun',1),F(23328000000,394479457))
    exact('mean node closure',mean_position('moon_node',YUGA_SAVANA_DAYS,123),123)
    exact('manda magnitude',manda_magnitude(1800,30,40),F(1337,8))
    exact('five sinkings',water_clock_nadi(5),5)
    exact('three radii default',projection_circles(30,50),(49,40,15))
    exact('three radii scale 2',projection_circles(30,50,2),(49,80,30))
    exact('three points',three_point_circle([(0,1),(1,0),(0,-1)]),(0,0,1))
    report={'checks':len(records),'passed':len(records),'scope':'documentation arithmetic, not historical or observational certification','records':records}
    (ROOT/'data'/'research_example_checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'{len(records)} documentation example checks passed.')
if __name__=='__main__': main()
