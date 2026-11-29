"""Līlāvatī 239: same-ray, two-shadow lamp geometry.

Exact arithmetic implementation of the two successive proportional
calculations in LIL-239; no external trigonometry or approximation.
Inputs must be positive lengths expressed in the same unit, on level
terrain, with a vertical common gnomon and a fixed higher lamp. Shadow
tip separation is not the distance between the gnomon positions.
Returns (lamp height, distances from lamp base to tips, distances from
lamp base to gnomon positions). Equal shadows are underdetermined.
This patch is proposed, not merged into the current master library.
"""
from fractions import Fraction as F

def two_shadow_height(gnomon, shadow1, shadow2, tip_separation):
    """Perform the stated two proportions; reject inconsistent geometry."""
    g,s1,s2,t=map(F,(gnomon,shadow1,shadow2,tip_separation))
    if min(g,s1,s2,t)<=0 or s1==s2:
        raise ValueError('positive unequal shadows and positive lengths required')
    d=abs(s2-s1)
    T1,T2=t*s1/d,t*s2/d
    H=T1*g/s1
    if H<=g:
        raise ValueError('lamp must be higher than the gnomon')
    assert H==T2*g/s2
    return H,(T1,T2),(T1-s1,T2-s2)
