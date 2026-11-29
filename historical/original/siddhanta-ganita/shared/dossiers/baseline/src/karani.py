"""करणी — exact signed root quantities, बीजगणित 34 and 41–42.

A signed root is represented by (sign, nonnegative rational radicand),
not a floating point value. Two-root addition/subtraction is combined into
one signed root only when the cross-product root is rational; otherwise
both terms are retained. Rationality is tested by native वर्गमूल extraction
of numerator and denominator. The inverse square rule is restricted to
rational constant plus/minus one root. It returns exact rational radicands
or an explicit error; this is not a universal symbolic simplifier.
"""
from dataclasses import dataclass
from fractions import Fraction
from typing import Tuple, Optional
from .roots import square_root

def rational_root(value: Fraction) -> Optional[Fraction]:
    """Exact rational square root, or None when unavailable."""
    v=Fraction(value)
    if v<0:
        return None
    a,b=square_root(v.numerator),square_root(v.denominator)
    return Fraction(a.root,b.root) if not a.remainder and not b.remainder else None

@dataclass(frozen=True)
class Karani:
    """sign * root(radicand); zero normalized to positive sign."""
    radicand: Fraction
    sign: int=1
    def __post_init__(self):
        r=Fraction(self.radicand)
        if r<0 or self.sign not in (-1,1):
            raise ValueError('nonnegative radicand and sign ±1 required')
        object.__setattr__(self,'radicand',r)
        if not r:
            object.__setattr__(self,'sign',1)

    def negated(self):
        """Change the sign, leaving the root quantity intact."""
        return Karani(self.radicand,-self.sign)

    def multiply(self, other):
        """Multiply radicands and combine signs."""
        return Karani(self.radicand*other.radicand,self.sign*other.sign)

    def divide(self, other):
        """Divide radicands; zero divisor excluded from executable domain."""
        if not other.radicand:
            raise ZeroDivisionError('zero root divisor')
        return Karani(self.radicand/other.radicand,self.sign*other.sign)


def add_roots(a: Karani,b: Karani) -> Tuple[Karani,...]:
    """बीज 34: return one root if cross term rational, otherwise two terms."""
    if not a.radicand: return (b,)
    if not b.radicand: return (a,)
    t=rational_root(a.radicand*b.radicand)
    if t is None: return (a,b)
    sign=a.sign if a.radicand>=b.radicand else b.sign
    return (Karani(a.radicand+b.radicand+2*a.sign*b.sign*t,sign),)


def square_pair(a: Karani,b: Karani) -> Tuple[Fraction,Karani]:
    """Return rational part and signed root cross term of (a+b)^2."""
    return a.radicand+b.radicand,Karani(4*a.radicand*b.radicand,a.sign*b.sign)


def root_of_binomial_square(constant, cross: Karani) -> Tuple[Karani,Karani]:
    """बीज 41–42: inverse of square_pair in its rational-radicand domain.

    Solve u+v=constant, 4uv=cross.radicand. For the negative cross term,
    choose the smaller root negative to represent the nonnegative result.
    """
    s=Fraction(constant)
    delta=rational_root(s*s-cross.radicand)
    if delta is None or s<0:
        raise ValueError('no rational two-radicand reconstruction')
    u,v=(s+delta)/2,(s-delta)/2
    return Karani(u),Karani(v,cross.sign)
