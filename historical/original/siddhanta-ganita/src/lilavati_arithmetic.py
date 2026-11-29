"""Source-led Līlāvatī arithmetic, continuous loci 14–18, 30–46, 54.

See research/lilavati/OPENING_LOCUS_AUDIT.md for the textual crosswalk.
The digit layouts below are explicit arithmetic realizations of the source,
not claims about the original manuscript's exact written alignment. Inputs
are nonnegative integers unless specified; Fraction is an exact storage type.
No modern mathematical model is required for these procedures.
"""
from fractions import Fraction as F
from .roots import square_root, cube_root


def multiply_by_places(a, b):
    """LIL 14–15: multiply by each positional digit, adding shifted products.

    Returns (product, partial_products); the first partial is the units place.
    For 135×12, partial products are 270 and 1350.
    """
    if type(a) is not int or type(b) is not int or min(a,b)<0:
        raise ValueError('nonnegative integers required')
    parts=tuple(a*int(d)*10**i for i,d in enumerate(reversed(str(b))))
    return sum(parts),parts


def multiply_by_parts(a, parts):
    """LIL 14–16: split the multiplier into additive, possibly signed parts.

    Returns the sum of individual products. Offset multiplication
    is represented by parts (chosen larger multiplier, negative offset).
    """
    return sum(a*p for p in parts)


def multiply_by_factor_split(a, b, divisor):
    """LIL 15: divide multiplier by an exact divisor and multiply in stages."""
    if type(divisor) is not int or divisor<=0 or b%divisor:
        raise ValueError('positive exact divisor required')
    return a*(b//divisor)*divisor


def divide_by_places(n, d):
    """LIL 18: choose each quotient digit by repeated subtraction.

    Returns quotient, remainder, and per-place (available, digit, remainder)
    trace. Restricts divisor to positive integers and dividend to nonnegative
    integers. This is a derived layout, not a facsimile of a manuscript.
    """
    if type(n) is not int or type(d) is not int or n<0 or d<=0:
        raise ValueError('nonnegative dividend and positive divisor required')
    q=r=0; trace=[]
    for c in str(n):
        v=10*r+int(c); r=v; digit=0
        while r>=d: r-=d; digit+=1
        q=10*q+digit; trace.append((v,digit,r))
    return q,r,tuple(trace)


def common_denominator(a,b,c,d, cancel=1):
    """LIL 30: cross-multiply denominators, optionally remove common factor.

    cancel must divide both denominators; return numerator1, numerator2,
    common denominator. No automatic choice of reduction is implied.
    """
    if min(b,d,cancel)<=0 or b%cancel or d%cancel:
        raise ValueError('positive denominators and common divisor required')
    return a*(d//cancel),c*(b//cancel),b*(d//cancel)


def fraction_chain(parts):
    """LIL 32: nested portions; multiply numerators and denominators separately.

    Return the exact product, without forcing intermediate rounding.
    """
    p=F(1)
    for x in parts: p*=F(x)
    return p


def self_share_chain(initial, signed_shares):
    """LIL 34–36: each signed share is taken of the current quantity."""
    v=F(initial)
    for s in signed_shares: v*=1+F(s)
    return v


def rational_power_root(value,power):
    """LIL 43–44: extract roots of numerator and denominator separately.

    Only nonnegative perfect rational powers are supported; otherwise fail
    explicitly, not by approximating or assuming a root is rational.
    """
    if power not in (2,3): raise ValueError('square or cube only')
    v=F(value)
    if v<0: raise ValueError('nonnegative magnitude required')
    root=square_root if power==2 else cube_root
    a,b=root(v.numerator),root(v.denominator)
    if a.remainder or b.remainder: raise ValueError('not a perfect rational power')
    return F(a.root,b.root)


def initial_from_remainder(final, removed_shares):
    """LIL 54: successive shares removed from what remains, not initial total.

    A fraction of one destroys information and is excluded. Compute surviving
    proportion then divide the observed remainder by it; exact arithmetic.
    """
    shares=tuple(map(F,removed_shares))
    if any(not 0<=s<1 for s in shares): raise ValueError('shares must be in [0,1)')
    return F(final)/self_share_chain(1,(-s for s in shares))
