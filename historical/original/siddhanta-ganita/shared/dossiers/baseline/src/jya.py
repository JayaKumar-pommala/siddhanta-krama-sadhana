"""Exact piecewise-linear native trigonometry (SS 2.29–33).

Input: angular कला, not radians or degrees. Output: Fraction scaled
ordinates on radius R=3438, not dimensionless sines. The textual table is
fixed independently of modern sine. Linear interpolation and symmetry
extend it to signed full-circle arguments, including multiple turns.
No rounding is applied. This makes inverse round-trips exact for the
interpolant, not for the physical sine. Near the maximum the inverse is
ill-conditioned relative to physical measurements.
"""
from bisect import bisect_right
from .units import R, STEP, QUADRANT, HALF, TURN, rational, normalize_kala, Number
from .profiles import SS, TableProfile


def _lookup(a, table):
    """Internal lookup for a previously validated table and quadrant input."""
    if not 0 <= a <= QUADRANT:
        raise ValueError('quadrantal arc must be in [0, 5400]')
    if a == QUADRANT:
        return rational(table[-1])
    n = int(a // STEP)
    remainder = a - n * STEP
    return table[n] + remainder * (table[n+1] - table[n]) / STEP


def quadrant_lookup(arc_kala: Number, profile: TableProfile = SS):
    """SS 2.31–32: J[n] + r*(J[n+1]−J[n])/225, n=floor(A/225).

    Valid domain is 0≤A≤5400. The last node is handled separately to avoid
    reading past the table. Example: A=1440 gives 1315+90*205/225=1397.
    """
    return _lookup(rational(arc_kala), profile.values)


def jya(arc_kala: Number, profile: TableProfile = SS):
    """Signed full-circle ज्या using quadrant folding; periodic in 21600 kala.

    [0,5400]: +J(A); (5400,10800]: +J(10800−A);
    (10800,16200]: −J(A−10800); (16200,21600): −J(21600−A).
    This engine sign convention must not replace source-specific signs of
    planetary corrections. Example: jya(-1800) == -1719.
    """
    a = normalize_kala(arc_kala)
    if a <= QUADRANT:
        return quadrant_lookup(a, profile)
    if a <= HALF:
        return quadrant_lookup(HALF-a, profile)
    if a <= HALF+QUADRANT:
        return -quadrant_lookup(a-HALF, profile)
    return -quadrant_lookup(TURN-a, profile)


def koti_jya(arc_kala: Number, profile: TableProfile = SS):
    """Complementary signed sine K(A)=J(5400−A), SS 2.29–30."""
    return jya(QUADRANT-rational(arc_kala), profile)


def utkrama_jya(arc_kala: Number, profile: TableProfile = SS):
    """Versed sine V(A)=R−K(A), range [0,6876]; SS 2.22–27, 2.32.

    The full-circle extension is an explicit engine convention. The
    original table covers only the quadrant. At 180° the value is 6876.
    """
    return R-koti_jya(arc_kala, profile)


def quadrant_versed_lookup(arc_kala: Number, profile: TableProfile = SS):
    """Independently interpolate the complementary versed table (SS 2.32)."""
    return _lookup(rational(arc_kala), profile.versed)


def inverse_jya(value: Number, profile: TableProfile = SS):
    """SS 2.33: recover principal arc in [-5400,5400] kala.

    Find n with J[n]≤|y|<J[n+1] by binary search, then compute
    A=225*n+225*(|y|−J[n])/(J[n+1]−J[n]). Apply sign of y.
    Reject out-of-range input rather than clipping; ±3438 are explicit
    endpoints. Other arcs with the same sine require quadrant context.
    """
    y = rational(value)
    if not -R <= y <= R:
        raise ValueError('ordinate must be in [-3438, 3438]')
    if y < 0:
        return -inverse_jya(-y, profile)
    if y == R:
        return rational(QUADRANT)
    t = profile.values
    n = bisect_right(t,y)-1
    return n*STEP + STEP*(y-t[n])/(t[n+1]-t[n])
