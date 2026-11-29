"""Separate square-root geometry profile, derived from AB 2.9, 2.11, 2.17.

For half-angle θ, half-chord J, complementary length K, sagitta V and
radius R: J²+K²=R², V=R−K, J²=V(2R−V). Unlike rounded textual nodes,
these identities describe exact geometry. Square roots are evaluated with
Decimal at caller-selected precision; irrational results are approximate.
The canonical integer table is not adjusted to enforce geometric closure.
No sine/cosine functions are used, even for geometric reconstruction.
"""
from decimal import Decimal, localcontext
from .units import R, Number, rational


def _decimal(value):
    q = rational(value)
    return Decimal(q.numerator)/Decimal(q.denominator)


def _precision(precision):
    if type(precision) is not int or precision < 16:
        raise ValueError('precision must be an integer >=16')
    return precision


def jya_from_sagitta(sagitta: Number, precision=50):
    """Compute nonnegative J=sqrt(V*(2R−V)); accepts 0≤V≤2R.

    Minor and major arcs may share a half-chord; no angular branch inferred.
    Decimal precision controls evaluation, not historical table rounding.
    """
    v = rational(sagitta)
    if not 0 <= v <= 2*R:
        raise ValueError('sagitta outside [0,6876]')
    with localcontext() as ctx:
        ctx.prec = _precision(precision)
        return _decimal(v*(2*R-v)).sqrt()


def sagitta_from_jya(ordinate: Number, *, major=False, precision=50):
    """Return R−sqrt(R²−J²) (minor) or R+sqrt(...) (major), |J|≤R.

    The minor expression is rationalized to avoid cancellation near zero.
    `major=True` explicitly selects the other sagitta; signs of J are lost.
    """
    j = rational(ordinate)
    if not -R <= j <= R:
        raise ValueError('ordinate outside [-3438,3438]')
    with localcontext() as ctx:
        ctx.prec = _precision(precision)
        k = _decimal(R*R-j*j).sqrt()
        return Decimal(R)+k if major else _decimal(j*j)/(Decimal(R)+k)


def half_angle_jya(koti: Number, precision=50):
    """Derived J(θ/2)=sqrt(R*(R−K(θ))/2), assuming θ in [0°,180°].

    Caller supplies the complementary ordinate K, not an angle. A rounded
    tabular input propagates its error; use geometric components instead.
    """
    k = rational(koti)
    if not -R <= k <= R:
        raise ValueError('complementary ordinate outside [-3438,3438]')
    with localcontext() as ctx:
        ctx.prec = _precision(precision)
        return _decimal(R*(R-k)/2).sqrt()


def rotate_components(j_a: Number,k_a: Number,j_b: Number,k_b: Number):
    """Derived plane rotation: (Ja*Kb+Ka*Jb, Ka*Kb−Ja*Jb)/R.

    Return exact fractions for the given inputs. This is not quoted as a
    separate Sanskrit algorithm; if the inputs are rounded, exact rational
    arithmetic does not restore their original geometric accuracy.
    """
    ja,ka,jb,kb = map(rational,(j_a,k_a,j_b,k_b))
    return (ja*kb+ka*jb)/R, (ka*kb-ja*jb)/R


def geometric_table(precision=50):
    """Generate 25 geometric nodes without modern trig (research only).

    Start at J(30°)=R/2 from the 60° full chord. Halve 30° three times
    using square roots to obtain the 3°45′ step. Iterate the rotation
    formulas through 90°. Extra working digits reduce cumulative error;
    return Decimal nodes rounded to requested precision, never integers
    fitted to the source table. Zero and radius are exact mathematical
    boundaries, not evidence of historical construction method.
    """
    p = _precision(precision)
    with localcontext() as ctx:
        ctx.prec = p+12
        radius = Decimal(R)
        j = radius/2
        for _ in range(3):
            k = (radius*radius-j*j).sqrt()
            j = (radius*(radius-k)/2).sqrt()
        k = (radius*radius-j*j).sqrt()
        a,b = Decimal(0),radius
        result = [a]
        for _ in range(24):
            a,b = (a*k+b*j)/radius,(b*k-a*j)/radius
            result.append(a)
        ctx.prec = p
        return tuple(+v for v in result)
