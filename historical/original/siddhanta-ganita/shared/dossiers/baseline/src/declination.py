"""सूर्यसिद्धान्त 2.28: ecliptic-point declination (क्रान्ति).

The Sanskrit numerical expression सप्तरन्ध्रगुणेन्दवः encodes 1397.
This is a literal source constant, not an epoch-dependent modern
obliquity. Input longitude is referred to the equinoctial origin; a
sidereal longitude requires a separate coordinate transformation. Bodies
with nonzero ecliptic latitude require additional source-specific rules.
This is not a complete planetary, sunrise or eclipse model.
"""
from fractions import Fraction
from .units import R, Number
from .jya import jya, inverse_jya
from .profiles import SS

MAX_DECLINATION_JYA = 1397


def declination_ss(equinoctial_longitude_kala: Number):
    """Return δ=J⁻¹(1397*J(λ)/3438) in signed कला, SS profile only.

    Uses exact fractions and the canonical SS interpolant, so λ=5400
    returns 1440 kala (24°) and λ=16200 returns −1440. At λ=1800,
    the intermediate ordinate is 1397/2, not a rounded integer.
    """
    return inverse_jya(Fraction(MAX_DECLINATION_JYA,R)*jya(equinoctial_longitude_kala,SS),SS)
