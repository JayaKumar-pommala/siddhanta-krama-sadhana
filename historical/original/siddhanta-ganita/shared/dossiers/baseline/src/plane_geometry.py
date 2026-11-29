"""क्षेत्रगणित: शुल्बसूत्र and Brahmasphutasiddhanta geometric procedures.

All lengths share one caller-selected unit, areas its square. Return exact
rational radicands where a length or area requires a root. This preserves
the distinction between an exact squared quantity and a numerical root
approximation. See research/PLANE_GEOMETRY.md. No modern trigonometry.
"""
from fractions import Fraction


def _positive(*sides):
    s=tuple(map(Fraction,sides))
    if any(x<=0 for x in s): raise ValueError('positive lengths required')
    return s


def diagonal_squared(a,b):
    """Baudhayana online numbering 0.12: diagonal produces the two side areas."""
    a,b=_positive(a,b)
    return a*a+b*b


def double_square_side(side):
    """Baudhayana 1.12 / Apastamba 1.6: finite दीर्घकरणी approximation.

    Increase the side by one third, then one fourth of that third less
    one thirty-fourth of that fourth. Returns exact rational 577/408 times
    the side, not an exact diagonal. Source numbering is witness-specific.
    """
    s,=_positive(side)
    third=s/3; fourth=third/4
    return s+third+fourth-fourth/34


def joined_square_side_squared(a,b):
    """Baudhayana 1.1: combine two square areas using a rectangle diagonal."""
    return diagonal_squared(a,b)


def triangle_area_squared(a,b,c):
    """BSS 12.21: three-sided case of the semiperimeter product.

    Returns s(s-a)(s-b)(s-c); rejects degenerate/impossible triangles.
    The fourth side is zero in the algebraic specialization, not a
    literal instruction to construct a degenerate quadrilateral.
    """
    a,b,c=_positive(a,b,c); s=(a+b+c)/2
    if max(a,b,c)>=s: raise ValueError('nondegenerate triangle required')
    return s*(s-a)*(s-b)*(s-c)


def cyclic_quadrilateral_area_squared(a,b,c,d,*,cyclic):
    """BSS 12.21: four-factor product under explicit cyclic restriction.

    Four sides alone do not determine an arbitrary quadrilateral's area.
    Cyclicity is a domain guard of the mathematical realization, not a
    word silently added to the cited verse. Caller must assert cyclic=True.
    Returns the area squared; reject impossible or degenerate lengths.
    """
    if cyclic is not True: raise ValueError('cyclic configuration required')
    a,b,c,d=_positive(a,b,c,d); s=(a+b+c+d)/2
    if max(a,b,c,d)>=s: raise ValueError('nondegenerate quadrilateral required')
    return (s-a)*(s-b)*(s-c)*(s-d)
