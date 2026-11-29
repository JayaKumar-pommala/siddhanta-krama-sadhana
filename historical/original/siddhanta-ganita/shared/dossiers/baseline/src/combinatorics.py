"""अङ्कपाश and प्रस्तारयोगभेद — counting using successive products.

लीलावती 76–79 (part 2 witness) distinguishes fixed digit permutations,
repeated digits, arrangements from a larger inventory, and restricted
positive digit sums. गणितसारसङ्ग्रह, मिश्रकव्यवहार 218 (OCR provisional)
gives ascending/descending product rows for unordered choices. The
implementation of choice_count is a transparent working interpretation
also supported by the separate वृत्तरत्नाकर counting construction.
No built-in factorial, combinations or permutations in production.
"""
from fractions import Fraction

def _n(n):
    if type(n) is not int or n<0: raise ValueError('nonnegative integer required')
    return n

def product_row(n):
    """Product of successive integers from one to n; empty product one."""
    v=1
    for i in range(1,_n(n)+1): v*=i
    return v

def arrangement_count(n,r):
    """Descending product of r different objects drawn from n."""
    _n(n); _n(r)
    if r>n: return 0
    p=1
    for i in range(r): p*=n-i
    return p

def choice_count(n,r):
    """Unordered selections: descending numerator / ascending denominator."""
    return arrangement_count(n,r)//product_row(r)

def fixed_digit_count(digits):
    """Distinct fixed-width digit arrangements; leading zero is not allowed here."""
    ds=tuple(digits)
    if not ds or any(type(d) is not int or not 1<=d<=9 for d in ds):
        raise ValueError('nonempty sequence of digits 1..9 required')
    den=1
    for d in set(ds): den*=product_row(ds.count(d))
    return product_row(len(ds))//den

def fixed_digit_sum(digits):
    """Sum over all distinct arrangements via equal occupancy of each place."""
    ds=tuple(digits); count=fixed_digit_count(ds)
    each=Fraction(count*sum(ds),len(ds))
    result=each*sum(10**i for i in range(len(ds)))
    assert result.denominator==1
    return result.numerator

def positive_digit_sum_count(total, places):
    """लीलावती 78–79 restricted positive decimal digits, total < places+9.

    Outside the stated bound no extrapolation is accepted. A total below
    places is impossible; total=places+9 is also outside this profile.
    """
    _n(total); _n(places)
    if places==0: raise ValueError('positive number of places required')
    if total<places: return 0
    if total>=places+9: raise ValueError('outside textual digit-sum bound')
    return choice_count(total-1,places-1)
