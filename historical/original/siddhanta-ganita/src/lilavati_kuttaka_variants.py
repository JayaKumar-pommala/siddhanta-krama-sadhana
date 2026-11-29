"""Native variants of कुट्टक from लीलावती continuous loci 248–257.

All solve a*x+c=b*y, with integer x (गुण), y (लब्धि), positive a,b.
The existing quotient-ladder implementation remains the base method.
These separate procedures reproduce source alternatives rather than
silently substituting a different solver. Output pairs are normalized to
0<=x<reduced b; y may be negative. An optional positive-quotient shift is
separate from the source's signed result. No external solver is used.
"""
from .kuttaka import kuttaka, mutual_divisor


def _reduced(a,b,c):
    if type(c) is not int:
        raise ValueError('integer offset required')
    g=mutual_divisor(a,b)
    if c%g:
        raise ValueError('दुष्ट उद्दिष्ट: incompatible common divisor')
    return a//g,b//g,c//g


def _normalize(A,B,x,y):
    """LIL-252,256: subtract/add equal counts of respective periods."""
    q=x//B
    return x-q*B,y-q*A


def pair_cancel(a,b,c,method='both'):
    """LIL-248–249: after common cancellation, cancel dividend and offset,
    divisor and offset, or both; restore quotient and multiplier respectively.
    Select greatest available divisor as an explicit implementation choice;
    the text does not require the greatest. Works also for zero offset.
    Return normalized (multiplier, quotient).
    """
    A,B,C=_reduced(a,b,c)
    if method not in ('dividend','divisor','both'):
        raise ValueError('unknown cancellation profile')
    d=1; e=1
    if method in ('dividend','both'):
        d=mutual_divisor(A,abs(C)) if C else A
        A0,C0=A//d,C//d
    else:
        A0,C0=A,C
    if method in ('divisor','both'):
        e=mutual_divisor(B,abs(C0)) if C0 else B
    r=kuttaka(A0,B//e,C0//e)
    return _normalize(A,B,e*r.multiplier,d*r.quotient)


def complement_subtraction(a,b,c):
    """LIL-250: from positive offset c solve the negative offset -c by
    subtracting both quantities from respective periods, then normalize.
    c>=0. Keep signed quotient if necessary; use shift_family separately.
    """
    if c<0:
        raise ValueError('nonnegative offset magnitude required')
    A,B,C=_reduced(a,b,c)
    r=kuttaka(A,B,C)
    return _normalize(A,B,B-r.multiplier,A-r.quotient)


def offset_reduction(a,b,c):
    """LIL-252–255: divide magnitude of offset by divisor, solve smaller
    remainder, restore the quotient of offset division with its sign.
    No separate independent normalization of quotient and multiplier.
    """
    A,B,C=_reduced(a,b,c)
    sign=1 if C>=0 else -1
    q,r=divmod(abs(C),B)
    small=kuttaka(A,B,sign*r)
    return small.multiplier,small.quotient+sign*q


def fixed_unit(a,b,c):
    """LIL-257: solve unit addition/subtraction once on reduced coefficients;
    multiply both solutions by absolute reduced offset and subtract equal
    period counts. This is the स्थिरकुट्टक method, not a new base solver.
    """
    A,B,C=_reduced(a,b,c)
    unit=kuttaka(A,B,1 if C>=0 else -1)
    return _normalize(A,B,abs(C)*unit.multiplier,abs(C)*unit.quotient)


def shift_family(a,b,x,y,t):
    """LIL-256: add chosen integer multiple of each respective period.
    This shifts a given solution while preserving its offset. Input must
    already be a solution; no offset is supplied or inferred as authority.
    """
    if any(type(v) is not int for v in (x,y,t)):
        raise ValueError('integer solution and chosen shift required')
    g=mutual_divisor(a,b)
    return x+t*(b//g),y+t*(a//g)
