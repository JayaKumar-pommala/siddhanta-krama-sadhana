"""Native mathematical research supplement for Līlāvatī continuous loci 65–66,
73–78, 258–260. Sanskrit authority is the cited root text; the filtering
safeguard below is an explicit editorial deduction, not a textual claim.

All calculations use exact integer/Fraction arithmetic and the existing
native root and kuttaka modules. No modern trigonometric or number-theory
solver is used. Continuous references follow the Āpaṭe/Śarma index.
"""
from fractions import Fraction
from .lilavati_procedures import root_quantity_solutions
from .kuttaka import kuttaka


def scaled_root_quantity(observed, root_coefficient, retained_share=1):
    """LIL-065–066: solve s*x+c*sqrt(x)=v for rational nonnegative x.

    s is the signed remaining coefficient of the original rāśi (e.g. 7/8
    when one eighth is removed). Divide both the observed quantity and
    the signed root coefficient by s before the half-coefficient square
    construction. Returns all admissible rational branches from the
    existing root solver; the all-branches policy is an explicit software
    extension of the text's displayed branch. s=0 is outside this profile.
    An irrational discriminant raises as in the existing rational profile.
    Example: scaled_root_quantity(6,-10,Fraction(7,8)) == (144,).
    """
    s,c,v = map(Fraction,(retained_share,root_coefficient,observed))
    if s == 0:
        raise ValueError('zero retained share outside LIL-066 procedure')
    return root_quantity_solutions(v/s,c/s)


def source_unit_parts(value, subdivision_radices):
    """Express a nonnegative exact quantity in successive native units.

    LIL-074–076 and definitions 2–8: e.g. niṣka -> dramma -> paṇa ->
    kākiṇī -> varāṭaka uses (16,16,4,20). Each radix is the number of next
    smaller units in the current one. Return integral components followed
    by the residual fractional part of the smallest supplied unit.
    This is an editorial arithmetic realization of the textual layouts;
    no modern conversion or inferred historical currency value is used.
    """
    q=Fraction(value); out=[]
    if q<0: raise ValueError('nonnegative measured quantity required')
    for radix in (*subdivision_radices, 1):
        if type(radix) is not int or radix<1: raise ValueError('positive integer radix required')
        whole=q.numerator//q.denominator
        out.append(whole); q=(q-whole)*radix
    return tuple(out), q


def merged_remainder_candidates(a, b, modulus, r, s):
    """LIL-259–260: solve summed equation (a+b)*x-(r+s)=modulus*y.

    Return the candidate residue and period, followed by a tuple of all
    candidates in 0 <= x < modulus that independently satisfy BOTH initial
    remainder statements. Summation is the textual operation; enumeration
    and independent filtering are a derived safeguard. If summed equation
    is inconsistent, return (None, None, ()). Positive integer multipliers
    and modulus, canonical nonnegative remainders required. The output
    residue set describes all solutions modulo modulus, not only one.
    """
    if any(type(v) is not int for v in (a,b,modulus,r,s)) or min(a,b,modulus)<=0 or not (0<=r<modulus and 0<=s<modulus):
        raise ValueError('positive integer multipliers/modulus and canonical remainders required')
    try: z=kuttaka(a+b,modulus,-(r+s))
    except ValueError: return None,None,()
    candidates=range(z.multiplier,modulus,z.multiplier_step)
    return z.multiplier,z.multiplier_step,tuple(x for x in candidates if a*x%modulus==r and b*x%modulus==s)


def remainder_unfold(remainder, denominator, multipliers):
    """Generic arithmetic reconstruction of the LIL-258 remainder ladder.

    At each level solve factor*x - remainder = denominator*q by the
    native kuttaka, record its least nonnegative x and associated quotient,
    then pass x to the next level as the remainder. Preserve periods in the
    returned states: without a selected range the inverse may not be unique.
    This generic function is a mathematical demonstration only; it is not
    a dated planetary algorithm or a claim that the least representative
    alone always recovers the original historical inputs.
    """
    if type(denominator) is not int or denominator<=0 or type(remainder) is not int or not 0<=remainder<denominator:
        raise ValueError('positive denominator and canonical remainder required')
    out=[]
    for factor in multipliers:
        z=kuttaka(factor,denominator,-remainder)
        out.append(z); remainder=z.multiplier
    return tuple(out)
