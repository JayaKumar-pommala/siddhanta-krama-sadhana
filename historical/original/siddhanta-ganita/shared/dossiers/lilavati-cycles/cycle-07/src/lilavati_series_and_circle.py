"""Native गणित kernels from continuous Līlāvatī 112–126 and 201–214.

The continuous numbering follows the Hayashi electronic root witness.
Read the accompanying A/B/S reports for source links, proof and caveats.
Fractions retain exact intermediate values; textual integer approximations
are never silently imposed. Existing choice, series and chord APIs are not
modified. Modern comparison is outside the production functions.
"""
from fractions import Fraction as F
from .karani import Karani

POLYGON_NUMERATORS = (103923, 84853, 70534, 60000, 52055, 45922, 41031)
POLYGON_DENOMINATOR = 120000


def selection_row(n):
    """LIL-112–116: divide descending counts by ascending counts and
    successively multiply the quotients. Include one empty choice at index 0
    (the all-light pattern of 115). For nonempty selections sum row[1:].
    The same operation is used for guru counts, architectural alternatives
    and taste combinations; it does not count orderings or multiplicities.
    """
    if type(n) is not int or n < 0:
        raise ValueError('nonnegative integer count required')
    row = [1]
    for r in range(1, n+1):
        v = F(row[-1]*(n-r+1), r)
        assert v.denominator == 1
        row.append(v.numerator)
    return tuple(row)


def accumulated_sums(n):
    """LIL-117: संकलित, then संकलितैक्य, for 1 through n.
    Return (sum of integers, sum of the successive cumulative sums).
    n=0 is an explicitly supported empty-sum software boundary.
    """
    if type(n) is not int or n < 0:
        raise ValueError('nonnegative integer count required')
    s = n*(n+1)//2
    return s, s*(n+2)//3


def alternate_area_and_volume(diameter, profile='sukshma'):
    """LIL-203: direct circle area and separate rough globe volume.
    Area coefficient 3927/5000 (सूक्ष्म) or 11/14 (स्थूल).
    Globe volume = half the cubed diameter increased by its 1/21.
    Volume is explicitly the rough rule regardless of selected area profile.
    Return (plane area, rough volume), not a unified constant profile.
    """
    d = F(diameter)
    if d < 0:
        raise ValueError('nonnegative diameter required')
    if profile not in ('sukshma', 'sthula'):
        raise ValueError('unknown textual profile')
    a = d*d*({'sukshma': F(3927,5000), 'sthula': F(11,14)}[profile])
    half_cube = d**3/2
    return a, half_cube+half_cube/21


def minor_sagitta(diameter, chord):
    """LIL-204: return exact expression (D/2, Karani((D²-J²)/4))
    to be read as rational part MINUS root. J is the full chord.
    This selects the smaller of the two possible sagittas. The major sagitta
    D minus minor is a derived companion, not the stated source branch.
    Keeping the radicand permits nonrational outputs without floating roots.
    """
    d,j=map(F,(diameter,chord))
    if d<=0 or not 0<=j<=d:
        raise ValueError('positive diameter and chord within diameter required')
    return d/2, Karani((d+j)*(d-j)/4)


def polygon_side(diameter, sides):
    """LIL-206–209: source numerical profile for regular inscribed polygons
    with 3 through 9 sides. Multiply diameter by the recorded numerator,
    divide by 120000. Do not substitute modern trigonometric values or
    invent coefficients for additional polygons. Output is a full chord.
    """
    d=F(diameter)
    if d<=0 or type(sides) is not int or not 3<=sides<=9:
        raise ValueError('positive diameter and integer side count 3..9 required')
    return d*POLYGON_NUMERATORS[sides-3]/POLYGON_DENOMINATOR


def approximate_minor_arc(diameter, circumference, chord):
    """LIL-212: inverse of the LIL-210 स्थूलजीवा rule.
    Set P=(5*C*C/4)*J/(4*D+J); return (C/2, Karani(C²/4-P)),
    an exact representation of C/2 minus the root, the minor arc.
    The complementary arc is C minus that result. Inputs share length units;
    C may be scaled independently if arc output uses the same scale as C.
    Rounded chords need not recover exact original arcs; no hidden rounding.
    This inverts the native approximate model, not the exact physical circle.
    """
    d,c,j=map(F,(diameter,circumference,chord))
    if min(d,c)<=0 or not 0<=j<=d:
        raise ValueError('positive diameter/circumference and valid full chord required')
    p=F(5,4)*c*c*j/(4*d+j)
    return c/2, Karani(c*c/4-p)


def sampled_excavation_volume(lengths, widths, depths):
    """LIL-214: arithmetic means of measured lengths, widths and depths,
    multiplied together. Equal-interval sampling is supported by
    Paramēśvara p.97. Accept separate nonempty positive sample sets;
    return a native estimated volume, not exact volume of arbitrary terrain.
    The original question spans LIL-215–216.
    """
    def mean(samples):
        samples=tuple(map(F,samples))
        if not samples or min(samples)<=0:
            raise ValueError('nonempty positive measurements required')
        return sum(samples,F(0))/len(samples)
    return mean(lengths)*mean(widths)*mean(depths)
