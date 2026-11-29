"""बीजगणित foundations — AB 2.24, 2.26, 2.28; BSS 18.43 first clause.

These small equation-solving kernels are not a full बीजगणित or कुट्टक
implementation. Exact rational representations preserve native arithmetic;
no modern symbolic solver is used. Root-taking is exposed as a squared
quantity when its exact rational root does not exist.
"""
from fractions import Fraction
from .roots import square_root


def rule_of_three(pramana, phala, iccha):
    """AB 2.26: इच्छाफल = फल × इच्छा / प्रमाण; nonzero प्रमाण required."""
    return Fraction(phala)*Fraction(iccha)/Fraction(pramana)


def sum_difference(total, difference):
    """BSS 18.36 first clause: half the sum augmented/diminished by difference.

    Return ordered pair (x,y) satisfying x+y=total and x-y=difference.
    """
    s,d=Fraction(total),Fraction(difference)
    return (s+d)/2,(s-d)/2


def product_difference(product, difference):
    """AB 2.24: root of four times product plus squared difference, then halves.

    Exact rational magnitude solution when product and difference are
    nonnegative and the radicand has a rational square root. Raises if
    an irrational root would be necessary; does not round secretly.
    """
    p,d=Fraction(product),Fraction(difference)
    if p<0 or d<0: raise ValueError('nonnegative magnitudes required')
    rad=4*p+d*d
    u,v=square_root(rad.numerator),square_root(rad.denominator)
    if u.remainder or v.remainder: raise ValueError('nonrational root; radicand='+str(rad))
    return sum_difference(Fraction(u.root,v.root),d)


def linear_equal(a,b,c,d):
    """BSS 18.43 first clause: reverse constant difference / unknown difference.

    Solve a*x+b=c*x+d for a != c. Equal coefficients are classified as
    indeterminate or inconsistent by explicit exceptions, not divided by 0.
    """
    a,b,c,d=map(Fraction,(a,b,c,d))
    if a==c: raise ValueError('indeterminate' if b==d else 'inconsistent')
    return (d-b)/(a-c)
