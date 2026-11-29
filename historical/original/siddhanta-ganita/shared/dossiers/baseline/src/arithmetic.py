"""अङ्कगणित / संख्या / भिन्नगणित: source-led elementary arithmetic.

Aryabhatiya (AB) 2.2 supplies decimal positional scaling; AB 2.3 defines
square and cube. Brahmasphutasiddhanta (BSS) 12.2–4 supplies the product
of denominators and cross-multiplication rules for fractions. BSS 18.30–35
supplies signed arithmetic (धन, ऋण, ख). See research/GENERAL_MATHEMATICS.md
for original Sanskrit, independent translations and witness qualifications.

Python integers and Fraction are representations, not historical claims.
Inputs to the raw fraction operations are integer pairs with positive
nonzero denominators. Results intentionally retain the source's unreduced
product denominator; reduce with Fraction only when the caller chooses.
Zero-denominator statements in BSS 18.34–35 are documented separately and
are not coerced into executable ordinary rational arithmetic.
"""
from fractions import Fraction


def place_value(digits):
    """AB 2.2: fold a nonempty sequence of decimal digits, most significant first.

    Each new place multiplies the preceding value by ten. E.g. [3,0,7] -> 307.
    Reject noninteger digits, including bool, and values outside 0..9.
    """
    result = 0
    seen = False
    for digit in digits:
        if type(digit) is not int or not 0 <= digit <= 9:
            raise ValueError('decimal digit required')
        result = 10 * result + digit
        seen = True
    if not seen:
        raise ValueError('empty digit sequence')
    return result


def square(n):
    """AB 2.3: सदृशद्वयस्य संवर्गः, product of two equal quantities."""
    return n * n


def cube(n):
    """AB 2.3: सदृशत्रयसंवर्गः, product of three equal quantities."""
    return n * n * n


def _pair(pair):
    a, b = pair
    if type(a) is not int or type(b) is not int or b <= 0:
        raise ValueError('integer numerator and positive denominator required')
    return a, b


def fraction_add(left, right, subtract=False):
    """BSS 12.2: cross-multiply, then add or subtract numerators.

    Returns (ad ± bc, bd) for a/b and c/d, without cancelling factors.
    Example: (1,3) + (1,4) -> (7,12). Negative numerators extend the
    representation using the separate signed-number rules.
    """
    a,b = _pair(left); c,d = _pair(right)
    return (a*d - c*b if subtract else a*d + c*b, b*d)


def fraction_multiply(left, right):
    """BSS 12.3: multiply numerators and denominators separately."""
    a,b = _pair(left); c,d = _pair(right)
    return a*c, b*d


def fraction_divide(left, right):
    """BSS 12.4: invert divisor, then multiply; positive denominator invariant.

    Division by zero is outside this executable rational domain. Example:
    (2,3)/(4,5) -> (10,12), not automatically reduced to (5,6).
    """
    a,b = _pair(left); c,d = _pair(right)
    if c == 0:
        raise ZeroDivisionError('zero divisor outside rational domain')
    return (a*d if c>0 else -a*d, b*abs(c))


def signed_operation(a, b, op):
    """BSS 18.30–34: धन/ऋण/ख operations in the nonzero-divisor domain.

    Accept integers or Fraction. Addition/subtraction preserve sign; product
    sign follows the source rules. Division returns an exact Fraction and
    raises for divisor zero, a software-domain guard rather than emendation.
    """
    if any(type(x) not in (int, Fraction) for x in (a,b)):
        raise TypeError('integer or Fraction required')
    if op == '+': return a+b
    if op == '-': return a-b
    if op == '*': return a*b
    if op == '/': return Fraction(a)/Fraction(b)
    raise ValueError('unknown operation')
