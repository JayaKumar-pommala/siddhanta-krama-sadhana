"""लीलावती 128, 133, 136, 217–222: inverse accumulation, metre counts,
perpendicular geometry and solid measurement.

Continuous numbering follows the Āpaṭe/Śarma-indexed electronic text;
research/lilavati/LILAVATI_CYCLE_08.md supplies the Sanskrit witness locators.
Exact rational arithmetic and existing native वर्गमूल and गुणक–वर्ग operations
are used throughout. Editorial admissibility checks do not change the textual
formula; the functions do not assert a physical model beyond their domain.
"""
from fractions import Fraction as F
from .karani import Karani, rational_root
from .lilavati_math import geometric_power


def progression_count(total, first, increment):
    """LIL-128: recover गच्छ from सर्वधन, मुख and positive चय.

    Multiply the total by twice the increment; add the square of the
    difference between half the increment and the first term. Extract its
    root, remove the first term, restore half the increment, divide by the
    increment. Return the exact positive integer count. The positive first
    term, increment and total restrictions and integer-result check are
    explicit software domain guards. Constant/decreasing progressions and
    irrational or fractional counts are not supported by this profile.
    Example: progression_count(360, 3, 2) == 18.
    """
    s, a, d = map(F, (total, first, increment))
    if min(s, a, d) <= 0:
        raise ValueError('positive total, first term and increment required')
    half = d / 2
    r = rational_root(2*d*s + (half-a)**2)
    if r is None:
        raise ValueError('no exact rational root in progression count')
    n = (r-a+half)/d
    if n <= 0 or n.denominator != 1:
        raise ValueError('no positive integral term count')
    return n.numerator


def metre_class_counts(positions):
    """LIL-133–134: सम, अर्धसम and विषम counts in the four-pāda model.

    Obtain the गुण-वर्ग result with multiplier 2 for the stated number of
    syllabic positions, using the earlier odd/even operation procedure.
    Let m denote the resulting number of possible pāda patterns. Return
    (m, m*m-m, m**4-m*m). Four equal-length pādas and two alternatives
    per position are the textual model; lexical/metrical validity is not
    tested. Zero positions is excluded from this source profile.
    Example: metre_class_counts(8) == (256,65280,4294901760).
    """
    if type(positions) is not int or positions < 1:
        raise ValueError('positive integer pāda length required')
    m = int(geometric_power(2, positions))
    square = m*m
    return m, square-m, square*square-square


def right_side_root(first, second, missing='karna'):
    """LIL-135–136: भुजा, कोटि, कर्ण from two perpendicular quantities.

    With missing='karna', first and second are the two perpendicular legs.
    With missing='koti' or 'bhuja', first is the known leg and second is
    the hypotenuse. All lengths must be positive, with hypotenuse > leg.
    Return the exact positive Karani, even if no rational root exists.
    Does not apply to arbitrary nonperpendicular triangles.
    """
    a,b = map(F, (first,second))
    if min(a,b)<=0:
        raise ValueError('positive lengths required')
    if missing=='karna':
        return Karani(a*a+b*b)
    if missing not in ('bhuja','koti') or b<=a:
        raise ValueError('invalid missing side or hypotenuse')
    return Karani(b*b-a*a)


def pointed_excavation(base_area, depth):
    """LIL-217 and 219: सूचीखात = one third of the corresponding समखात.

    Input an already calculated mouth area in squared length units and
    depth in the same length unit. Return (uniform prism volume, pointed
    volume). The model assumes a pointed solid with similar parallel
    sections decreasing linearly toward its apex; arbitrary irregular
    excavations cannot be recovered from these two values alone.
    Example: pointed_excavation(144,9) == (1296,432).
    """
    a,h=map(F,(base_area,depth))
    if min(a,h)<0:
        raise ValueError('nonnegative area and depth required')
    uniform=a*h
    return uniform, uniform/3


def brick_course_measure(length, width, height, brick_length, brick_width,
                         brick_height, angula_per_hasta=24):
    """LIL-220–222: चिति volume, इष्टका volume, number and courses (स्तर).

    Construction dimensions are supplied in हस्त; brick dimensions in
    अङ्गुल. Convert each brick dimension before multiplying. Return
    (construction_volume, brick_volume, brick_count, courses), all exact
    fractions. The default 24 comes from LIL-5–8 measurement definitions.
    This is volume-based arithmetic, not an exact tiling or mortar model;
    fractional counts/courses are retained without rounding. Changing the
    conversion factor is an explicit caller-controlled profile extension.
    Example: (8,5,3,18,12,3) -> (120,3/64,2560,24).
    """
    l,w,h,bl,bw,bh,k=map(F,(length,width,height,brick_length,brick_width,
                            brick_height,angula_per_hasta))
    if min(l,w,h,bl,bw,bh,k)<=0:
        raise ValueError('positive dimensions and unit ratio required')
    construction=l*w*h
    brick=bl*bw*bh/k**3
    return construction, brick, construction/brick, h*k/bh
