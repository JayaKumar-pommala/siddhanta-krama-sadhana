"""श्रेढीगणित — arithmetic accumulation, AB 2.19, 2.22–23.

Exact rational arithmetic is used to represent halves and sixths without
rounding. Formulas are direct translations into operations; the finite
sum identities in the documentation are independently derived checks.
"""
from fractions import Fraction


def _count(n):
    if type(n) is not int or n < 0: raise ValueError('nonnegative integer count required')


def progression_sum(first, increment, n):
    """AB 2.19: middle value times count, or half count times endpoints.

    The empty-series value 0 is an explicit software extension. Example:
    progression_sum(3,4,5) == 55. Signed increments are representational
    extensions; the source describes accumulated amounts.
    """
    _count(n)
    return n*(Fraction(first)+Fraction(n-1,2)*Fraction(increment))


def square_sum(n):
    """AB 2.22: 1²+...+n² = n(n+1)(2n+1)/6."""
    _count(n)
    return n*(n+1)*(2*n+1)//6


def cube_sum(n):
    """AB 2.22: sum of cubes is square of the sum of the first n integers."""
    _count(n)
    return (n*(n+1)//2)**2


def pair_product_sum(values):
    """AB 2.23: half the difference of squared sum and sum of squares.

    For values [2,3,4], return 26, the sum of products of distinct pairs.
    The empty/singleton input gives zero by the same identity.
    """
    v=list(map(Fraction,values))
    return (sum(v, Fraction(0))**2-sum(x*x for x in v))/2
