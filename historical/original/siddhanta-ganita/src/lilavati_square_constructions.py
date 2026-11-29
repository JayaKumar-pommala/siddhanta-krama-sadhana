"""लीलावती 60–63: वर्गकर्म, three constructions of two root quantities.

References use continuous Āpaṭe/Śarma locus numbers. The arithmetic below
is an exact reconstruction of the given prescriptions, with domain checks
added for this API. No modern root formula or external solver is used.
The returned pair is ordered (smaller, larger), not necessarily the order
of the two quantities in the original example. Each construction makes
both the sum and the positive difference of their squares, diminished by
one, perfect rational squares. It does not enumerate all possible pairs.
"""
from fractions import Fraction as F


def square_pair_first(chosen):
    """LIL-060: multiply the chosen square by eight, subtract one,
    halve, divide by the chosen quantity to obtain a. Square a,
    halve and increase by one to obtain b. Require a positive first
    quantity: t>0 and 8*t*t>1. Example t=1/2 -> (1, 3/2).
    """
    t = F(chosen)
    if t <= 0 or 8*t*t <= 1:
        raise ValueError('choose positive t with 8*t*t > 1')
    a = (8*t*t-1)/(2*t)
    return a, a*a/2+1


def square_pair_second(chosen):
    """LIL-061: add the reciprocal of twice t to t; the other is one.
    Positive rational chosen quantity. Example t=2 -> (1, 9/4).
    """
    t = F(chosen)
    if t <= 0:
        raise ValueError('positive chosen quantity required')
    return F(1), t+1/(2*t)


def square_pair_third(chosen):
    """LIL-063: multiply fourth power and cube by eight; add one to
    the fourth-power quantity. Example t=1 -> (8, 9).
    The text gives rational as well as integral choices; require t>0.
    """
    t = F(chosen)
    if t <= 0:
        raise ValueError('positive chosen quantity required')
    return 8*t**3, 8*t**4+1
