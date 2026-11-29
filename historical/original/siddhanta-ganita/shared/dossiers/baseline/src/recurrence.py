"""Research-only unrounded recurrence reconstruction (SS 2.15–16; AB 2.12).

The cumulative quotient rule is interpreted as J0=0, d1=J1=225,
then d[n+1]=d[n]−J[n]/225 and J[n+1]=J[n]+d[n+1]. No intermediate
rounding, endpoint adjustment or fitted coefficient is performed. This
specific interpretation ends at ~3375.407295, not the explicit 3438.
It must never overwrite or masquerade as the canonical textual profile.
"""
from fractions import Fraction as F
from .units import STEP


def recurrence_exact(count: int = 24):
    """Return count+1 exact cumulative nodes; count must be integer 1..24.

    Output is an experimental sequence rather than a TableProfile; the
    endpoint fails the canonical 3438 contract by design.
    """
    if type(count) is not int or not 1 <= count <= 24:
        raise ValueError('count must be an integer in [1,24]')
    j = [F(0),F(STEP)]
    d = F(STEP)
    for n in range(1,count):
        d -= j[n]/STEP
        j.append(j[n]+d)
    return tuple(j)
