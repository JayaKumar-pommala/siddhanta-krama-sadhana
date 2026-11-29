"""वर्गमूल and घनमूल — decimal digit extraction (AB 2.4–5).

The text distinguishes square/non-square and cube/non-cube places. The
implementation below is a transparent arithmetic reconstruction of the
place-wise procedure, not an assertion that the compact verses specify
Python control flow. It selects the next digit by testing 9 down to 0,
using the expanded square or cube increment. No modern root function is
used. See research/ROOT_EXTRACTION.md for derivation, trace and limits.

Domain: nonnegative integers, no floating point; returns floor root and
remainder, along with a trace. For nonperfect powers the remainder is
explicit. Decimal extension is a separate derived scaling operation.
"""
from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class RootStep:
    """One digit group: brought-down group, base root, remainder before/after."""
    group: int
    base: int
    available: int
    digit: int
    decrement: int
    remainder: int

@dataclass(frozen=True)
class RootResult:
    """Integer root, leftover, and immutable extraction trace."""
    root: int
    remainder: int
    steps: Tuple[RootStep, ...]


def _extract(n, power):
    if type(n) is not int or n < 0:
        raise ValueError('nonnegative integer required')
    s=str(n); width=len(s)%power or power
    groups=[int(s[:width])]+[int(s[i:i+power]) for i in range(width,len(s),power)]
    r=rem=0; steps=[]
    for g in groups:
        b=10*r; available=rem*10**power+g
        for d in range(9,-1,-1):
            # Expanded increment: the terms described by AB 2.4 and 2.5.
            cost=2*b*d+d*d if power==2 else 3*b*b*d+3*b*d*d+d*d*d
            if cost<=available: break
        rem=available-cost; r=b+d
        steps.append(RootStep(g,b,available,d,cost,rem))
    return RootResult(r,rem,tuple(steps))


def square_root(n):
    """AB 2.4: two-place groups, double the accumulated root, subtract square.

    Example square_root(15625).root == 125; invariant n = root² + remainder.
    The selected digit is maximal so remainder < 2*root+1.
    """
    return _extract(n,2)


def cube_root(n):
    """AB 2.5: three-place groups; subtract 3b²d, 3bd² and d³.

    Example cube_root(1953125).root == 125; n = root³ + remainder.
    The remainder is less than (root+1)³-root³. No negative input is
    accepted by this particular magnitude-extraction profile.
    """
    return _extract(n,3)
