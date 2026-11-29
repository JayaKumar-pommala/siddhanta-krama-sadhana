"""Selected source-led astronomical kernels beyond the original ज्या library.

The Sanskrit rule map, translations and worked cases are in
research/ASTRONOMICAL_MATHEMATICS.md. This module uses the existing canonical
ज्या interpolant, exact rational arithmetic and Decimal square roots only.
No ephemeris, modern trigonometric function, civil-date epoch or modern
coordinate transform is used. These are bounded mathematical operations,
not a complete predictive astronomy system. Signed coordinates and explicit
input domains are engineering conventions. Each function states its locus.
"""
from decimal import Decimal, localcontext
from fractions import Fraction
from dataclasses import dataclass
from .units import R, TURN, QUADRANT, rational
from .jya import jya, koti_jya, inverse_jya


def _sqrt(value):
    """Return an exact Fraction for rational perfect squares, else a 40-digit Decimal."""
    from math import isqrt
    f = rational(value)
    if f < 0:
        raise ValueError('negative square-root argument')
    a, b = isqrt(f.numerator), isqrt(f.denominator)
    if a*a == f.numerator and b*b == f.denominator:
        return Fraction(a, b)
    with localcontext() as ctx:
        ctx.prec = 40
        return (Decimal(f.numerator)/Decimal(f.denominator)).sqrt()


def shadow_triangle(gnomon, shadow):
    """SS 3.8: कर्ण = square root of शङ्कु² + छाया².

    Both lengths must use the same arbitrary unit, conventionally अङ्गुल.
    Positive gnomon, nonnegative shadow. Returns exact/decimal length.
    Does not account for instrument tilt, terrain or observational error.
    """
    g, s = rational(gnomon), rational(shadow)
    if g <= 0 or s < 0:
        raise ValueError('positive gnomon and nonnegative shadow required')
    return _sqrt(g*g+s*s)


def equinox_latitude(gnomon, signed_shadow):
    """SS 3.12–14: equinoctial noon shadow yields अक्षज्या and लम्बज्या.

    Positive signed shadow denotes northward shadow, hence northern अक्ष.
    Returns (latitude in कला, अक्षज्या, लम्बज्या), with exact or finite
    decimal-derived Fraction ordinates. Use equinoctial noon only.
    No geographical datum or external coordinate system is assumed.
    """
    g, s = rational(gnomon), rational(signed_shadow)
    h = rational(shadow_triangle(g, abs(s)))
    a, l = R*s/h, R*g/h
    return inverse_jya(a), a, l


def noon_shadow(latitude, declination, gnomon=12):
    """SS 3.20–22: noon नत = अक्ष−क्रान्ति with signed directions.

    Returns (signed shadow, positive hypotenuse) in gnomon units. Uses
    scaled ज्या and कोटिज्या: S=g J(z)/K(z), H=g R/K(z).
    Rejects a noon Sun on or below the horizon; no observation predicted.
    """
    p, d, g = map(rational, (latitude, declination, gnomon))
    if abs(p) > QUADRANT or abs(d) > QUADRANT or g <= 0:
        raise ValueError('invalid latitude, declination or gnomon')
    z = p-d
    if abs(z) >= QUADRANT:
        raise ValueError('no finite illuminated noon shadow')
    k = koti_jya(z)
    return g*jya(z)/k, g*R/k


def day_circle(declination):
    """SS 2.60: day-circle radius = त्रिज्या−उत्क्रमज्या(क्रान्ति)."""
    d = rational(declination)
    if abs(d) > QUADRANT:
        raise ValueError('declination outside quadrant')
    return koti_jya(d)


@dataclass(frozen=True)
class DayNight:
    """Duration in प्राण; state labels distinguish ordinary and polar regimes."""
    day: Fraction
    night: Fraction
    state: str


def day_night(latitude, declination, ahoratra=21600):
    """SS 2.60–63: चर via क्षितिज्या and day-circle radius.

    Signed northern latitude/declination positive. With equinoctial shadow
    B=12 J(अक्ष)/K(अक्ष), X=J(क्रान्ति) B/12, char=J^-1(R X/K(क्रान्ति)).
    Add/subtract twice the चर arc (as प्राण) to the supplied half-day. The default 21600 is a fixed-cycle
    test, not a complete moving-body अहोरात्र calculation (SS 2.59).
    Polar saturation is a documented derived boundary convention; a point
    lying continuously on the horizon is rejected as indeterminate.
    """
    p,d,t=map(rational,(latitude,declination,ahoratra))
    if abs(p)>QUADRANT or abs(d)>QUADRANT or t<=0:
        raise ValueError('invalid inputs')
    numerator = jya(p)*jya(d)
    denominator = koti_jya(p)*day_circle(d)
    if denominator == 0:
        if numerator == 0:
            raise ValueError('indeterminate horizon boundary')
        q = R if numerator>0 else -R
    else:
        q = R*numerator/denominator
    if q>=R:
        return DayNight(t,Fraction(0),'continuous_day')
    if q<=-R:
        return DayNight(Fraction(0),t,'continuous_night')
    c=inverse_jya(q)
    if abs(2*c)>t/2:
        raise ValueError('inconsistent supplied अहोरात्र and चर')
    return DayNight(t/2+2*c,t/2-2*c,'ordinary')


def rising_periods(char_quadrants):
    """SS 3.43–45: local उदयासवः from three successive चरखण्ड.

    Inputs are three signed increments C(30), C(60)−C(30), C(90)−C(60)
    in प्राण, supplied by caller. Textual लङ्कोदय 1670,1795,1935. Return
    12 durations from मेष to मीन, summing to 21600. Reject nonpositive
    durations: this linear scheme is not valid in polar non-rising cases.
    """
    c=tuple(map(rational,char_quadrants))
    if len(c)!=3:
        raise ValueError('three चर increments required')
    e=(1670,1795,1935)
    first=tuple(x-y for x,y in zip(e,c))
    plus=tuple(x+y for x,y in zip(e,c))
    result=first+plus[::-1]+plus+first[::-1]
    if min(result)<=0:
        raise ValueError('nonpositive rising period')
    return result


def rising_advance(start, elapsed_prana, periods):
    """SS 3.46–48: consume remaining राशि rising times, interpolate final arc.

    start is a longitude in कला; elapsed is signed प्राण measured relative
    to that rising point. periods must contain 12 positive durations whose
    sum is 21600. Negative motion is handled by inverting a cumulative
    time-coordinate (derived engineering extension of the stated rule).
    Returns normalized longitude; no sunrise or civil-date calculation.
    """
    p=tuple(map(rational,periods))
    if len(p)!=12 or min(p)<=0 or sum(p)!=TURN:
        raise ValueError('12 positive periods totaling 21600 required')
    a=rational(start)%TURN
    i=int(a//1800)
    t=(sum(p[:i])+p[i]*(a-i*1800)/1800+rational(elapsed_prana))%TURN
    for i,period in enumerate(p):
        if t<period:
            return i*1800+1800*t/period
        t-=period
    raise AssertionError('invalid normalized time')


@dataclass(frozen=True)
class EclipseGeometry:
    """Fixed-geometry ग्रहण: linear obscuration, not an obscured area fraction."""
    state: str
    grasp: Fraction
    outer_half_nadi: object
    inner_half_nadi: object


def eclipse_geometry(grahya, grahaka, viksepa, relative_daily_motion):
    """SS 4.10–13: ग्रहण eligibility, ग्रास and half-durations.

    Inputs: positive apparent diameters in कला, signed विक्षेप in कला,
    positive relative daily motion in कला/day. The outer and inner
    distances are sqrt(((D1±D2)/2)^2−b^2); time = distance*60/motion
    in नाडी. Fixed supplied geometry only: no iteration (4.14–15),
    conjunction search, size calculation, or local solar correction.
    Grasp is a linear extent clipped to the obscured body's diameter.
    Inner duration may be None for partial; containment is distinguished
    from totality when the obscuring disc is smaller.
    """
    a,b,x,v=map(rational,(grahya,grahaka,viksepa,relative_daily_motion))
    x=abs(x)
    if min(a,b,v)<=0:
        raise ValueError('positive diameters and relative motion required')
    outer,inner=(a+b)/2,abs(a-b)/2
    if x>outer:
        return EclipseGeometry('none',Fraction(0),None,None)
    if x==outer:
        return EclipseGeometry('external_tangent',Fraction(0),Fraction(0),None)
    half=rational(_sqrt(outer*outer-x*x))*60/v
    state='partial'
    inner_time=None
    if x<=inner:
        state='total' if b>=a else 'contained_smaller'
        inner_time=rational(_sqrt(inner*inner-x*x))*60/v
    return EclipseGeometry(state,min(a,outer-x),half,inner_time)


def solar_nati(drkksepa, mean_relative_daily_motion):
    """SS 5.10–11: magnitude of अवनति in कला, three stated alternatives.

    Signed direction is NOT inferred here (SS 5.12 requires middle-ज्या
    direction). Inputs: दृक्क्षेप scaled ordinate, mean daily difference in
    कला/day. Returns ordered tuple (primary, /70 approximation, *49/R).
    Alternatives are deliberately not averaged or silently reconciled.
    """
    x,v=map(rational,(drkksepa,mean_relative_daily_motion))
    if not 0<=x<=R or v<=0:
        raise ValueError('invalid ordinate or relative motion')
    return x*v/(15*R), x/70, x*49/R


# SS 1.29–34, 1.39: one युग parameter set. बुध and शुक्र mean bodies
# and शीघ्रोच्च are distinct; negative sign for lunar पात (1.54).
YUGA_REVOLUTIONS={'sun':4320000,'moon':57753336,'mars':2296832,
                  'mercury_mean':4320000,'mercury_sighra':17937060,
                  'jupiter':364220,'venus_mean':4320000,'venus_sighra':7022376,
                  'saturn':146568,'moon_apogee':488203,'moon_node':-232238}
YUGA_SAVANA_DAYS=1582237828-4320000


def mean_position(body, elapsed_days, origin=0):
    """SS 1.53–54: स्वभगण × द्युगण / कुवासर, converted to कला.

    Elapsed days are counted from the caller's declared model origin; the
    origin in कला is explicit. No civil epoch or absolute historic date is
    provided. Return mean position modulo 21600. Not a corrected ग्रह.
    """
    return (rational(origin)+rational(elapsed_days)*YUGA_REVOLUTIONS[body]*TURN/YUGA_SAVANA_DAYS)%TURN


def manda_magnitude(anomaly, even_periphery, odd_periphery):
    """SS 2.38–39: periphery interpolation and मान्द correction magnitude.

    Peripheries are in भाग out of 360. Caller supplies witness-specific
    values; no silent profile selection. Use folded भुजज्या magnitude to
    interpolate from even endpoint to odd endpoint. The inverse ज्या
    yields the arc in कला. Sign, sequence and epoch are separate tasks.
    """
    e,o=map(rational,(even_periphery,odd_periphery))
    if not (0<=e<=360 and 0<=o<=360):
        raise ValueError('periphery outside [0,360]')
    j=abs(jya(anomaly))
    p=e+(o-e)*j/R
    return inverse_jya(j*p/360)


def water_clock_nadi(sink_count):
    """SS 13.23: 60 sinkings per अहोरात्र; one sinking = one नाडी.

    Ideal calibrated instrument, count only; no hydraulic construction,
    vessel aperture size, or physical calibration asserted.
    """
    count=rational(sink_count)
    if count<0:
        raise ValueError('negative sink count')
    return count


def projection_circles(grahya, grahaka, scale=1):
    """SS 6.2–3: वलन, समास, ग्राह्य drawing circle radii.

    The fixed वलन drawing radius is 7² = 49 अङ्गुल. scale converts
    angular diameter units to drawing lengths, applied to the other two
    radii only. Returns (49, समास radius, ग्राह्य radius). This is the
    initial geometric construction, not a completed directional परिलेख.
    """
    a,b,s=map(rational,(grahya,grahaka,scale))
    if min(a,b,s)<=0:
        raise ValueError('positive diameters and scale required')
    return Fraction(49),(a+b)*s/2,a*s/2


def local_rising_periods(latitude):
    """SS 2.60–63 + 3.43–45: derive three चर increments from the native
    declinations of 30, 60, 90 भाग, then compute local राशि durations.
    Uses the fixed 21600 cycle and rejects non-rising/polar boundaries.
    Composition of two textual procedures, not an extra quoted formula.
    """
    from .declination import declination_ss
    p=rational(latitude)
    c=[Fraction(0)]
    for a in (1800,3600,5400):
        dn=day_night(p,declination_ss(a))
        if dn.state!='ordinary':
            raise ValueError('polar boundary outside rising-table scope')
        c.append((dn.day-10800)/2)
    return rising_periods([c[i+1]-c[i] for i in range(3)])


def visibility_threshold(body, branch=None):
    """SS 9.6–8: textual कालांश thresholds, returned in कला.

    Venus: 8 for western setting/eastern rising (larger apparent body),
    10 for eastern setting/western rising (smaller). Mercury: 12 for
    retrograde, 14 for swift/direct. These are rule thresholds, NOT a
    physical naked-eye visibility forecast. Unknown branch is rejected.
    """
    if body in ('jupiter','saturn','mars') and branch is None:
        return 60*{'jupiter':11,'saturn':15,'mars':17}[body]
    if body=='venus' and branch in ('larger','smaller'):
        return 60*{'larger':8,'smaller':10}[branch]
    if body=='mercury' and branch in ('retrograde','swift'):
        return 60*{'retrograde':12,'swift':14}[branch]
    raise ValueError('unknown body or missing visibility branch')


def visibility_by_kalamsa(body, interval_prana, branch=None):
    """SS 9.5–9: compare magnitude of supplied लग्नान्तरप्राण.

    The numerical correspondence gives कला equal to interval प्राण;
    source कालांश is that interval divided by 60. Equality is recorded
    as boundary instead of inventing a visible/not-visible decision.
    The upstream दृक्कर्म and sunrise/sunset lagna are NOT calculated.
    """
    interval=abs(rational(interval_prana))
    lim=visibility_threshold(body,branch)
    return 'above' if interval>lim else ('below' if interval<lim else 'boundary')


def three_point_circle(points):
    """SS 6.14–16: three marked विक्षेप points, intersect two मत्स्य lines.

    Algebraic realization of the perpendicular-bisector construction,
    not a verbatim coordinate formula. Inputs three planar drawing points
    (same length units); returns center x, y, and squared radius, exact
    Fractions. Collinear/coincident points have no unique finite circle.
    Does not decide contact orientation or physical eclipse conditions.
    """
    p=tuple(tuple(map(rational,q)) for q in points)
    if len(p)!=3 or any(len(q)!=2 for q in p):
        raise ValueError('three planar points required')
    (x,y),(u,v),(a,b)=p
    A,B=2*(u-x),2*(v-y)
    C,D=2*(a-u),2*(b-v)
    E=u*u+v*v-x*x-y*y
    F=a*a+b*b-u*u-v*v
    det=A*D-B*C
    if det==0:
        raise ValueError('collinear or coincident points')
    cx,cy=(E*D-B*F)/det,(A*F-E*C)/det
    return cx,cy,(cx-x)**2+(cy-y)**2
