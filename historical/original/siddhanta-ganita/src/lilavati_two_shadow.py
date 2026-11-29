"""Līlāvatī 239: same-ray, two-shadow lamp geometry.

Exact arithmetic implementation of the two successive proportional
calculations in LIL-239; no external trigonometry or approximation.
Inputs must be positive lengths expressed in the same unit, on level
terrain, with a vertical common gnomon and a fixed higher lamp. Shadow
tip separation is not the distance between the gnomon positions.
Returns (lamp height, distances from lamp base to tips, distances from
lamp base to gnomon positions). Equal shadows are underdetermined.
Integrated in the accessible v1 software snapshot. Historical gate
reconciliation remains pending; see the archived worker evidence.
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


def shadow_pair(shadow_difference, hypotenuse_difference, gnomon=12):
    """LIL-232–233: recover two shadows from their differences and hypotenuses.

    The source fixes a 12-अङ्गुल gnomon, hence 576=4*12². Supplying another
    gnomon is an explicitly derived extension. Require d>e>0, h>0 and an
    exact rational root; reject negative shadows. Return (smaller shadow,
    larger shadow, smaller hypotenuse, larger hypotenuse). Use the native
    वर्गमूल implementation for the exact rational root, not the independent
    isqrt checker retained in the archived manual report.
    """
    from .karani import rational_root
    d,e,h=map(F,(shadow_difference,hypotenuse_difference,gnomon))
    if not d>e>0 or h<=0:
        raise ValueError('require shadow difference > hypotenuse difference > 0 and positive gnomon')
    root=rational_root(1+4*h*h/(d*d-e*e))
    if root is None:
        raise ValueError('irrational root outside exact rational profile')
    s=e*root
    a,b=(s-d)/2,(s+d)/2
    if a<0:
        raise ValueError('negative shadow')
    ksum=s*d/e
    return a,b,(ksum-e)/2,(ksum+e)/2
