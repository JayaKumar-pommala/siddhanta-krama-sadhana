"""कुट्टक — mutual division and vallī reconstruction.

Source: लीलावती, कुट्टक 63–67 (electronic witness).  The executable domain is positive
integer भाज्य and हार, signed क्षेप.  The source's divisibility gate,
quotient stack, multiplication/addition ascent and parity reversal are
retained.  Return a least nonnegative गुण and its exact लब्धि, with the
full family obtained by adding reduced हार and भाज्य respectively.
No external solver, modular inverse, or modern number theory routine.
"""
from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class KuttakaResult:
    """a*multiplier+c=b*quotient; add steps times any integer to both."""
    multiplier: int
    quotient: int
    multiplier_step: int
    quotient_step: int
    common_divisor: int
    quotients: Tuple[int, ...]
    ascent: Tuple[Tuple[int,int], ...]


def mutual_divisor(a: int, b: int) -> int:
    """Repeated mutual division until the final nonzero remainder."""
    if type(a) is not int or type(b) is not int or a<=0 or b<=0:
        raise ValueError('positive integer dividend and divisor required')
    while b:
        a,b=b,a%b
    return a


def kuttaka(a: int, b: int, c: int) -> KuttakaResult:
    """Solve a*x+c=b*y by the quotient ladder, or reject दुष्ट उद्दिष्ट.

    Reduction of all three quantities preserves the equation. The stack
    ends before division by one. Starting with (क्षेप, ख), each reversed
    quotient updates (u,v) to (q*u+v,u). For an odd number of divisions
    reverse the signs (equivalent to subtraction from the reduced moduli).
    Normalize x and recompute y exactly; this handles signed c and b=1.
    The order of returned fields is गुण, लब्धि, not the visual stack order.
    """
    if type(c) is not int:
        raise ValueError('integer offset required')
    g=mutual_divisor(a,b)
    if c%g:
        raise ValueError('दुष्ट उद्दिष्ट: common divisor does not divide offset')
    A,B,C=a//g,b//g,c//g
    p,q=A,B; ladder=[]
    while q!=1:
        z,r=divmod(p,q)
        ladder.append(z); p,q=q,r
    u,v=C,0; ascent=[]
    for z in reversed(ladder):
        u,v=z*u+v,u
        ascent.append((u,v))
    x=((-v if len(ladder)%2 else v) % B)
    y=(A*x+C)//B
    assert A*x+C==B*y
    return KuttakaResult(x,y,B,A,g,tuple(ladder),tuple(ascent))
