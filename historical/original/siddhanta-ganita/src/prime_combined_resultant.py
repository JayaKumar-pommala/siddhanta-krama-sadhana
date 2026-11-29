"""Cycle 15: aggregate group products and experimental resultant reduction.

Derived computational mathematics, not an attested Sanskrit procedure.
The ordinary resultant recurrence is a comparison/experimental extension of
Cycle 14's monic polynomial arithmetic. Mutual division tests each nonzero
leading coefficient before using its inverse. A nonunit reveals a factor,
never a primality conclusion. No modern primality oracle enters this module.
"""
from dataclasses import dataclass
from typing import Optional
from .roots import square_root
from .kuttaka import mutual_divisor, kuttaka
from .prime_square_screen import SMALL
from .prime_group_products import group_offset_squares
from .prime_multipoint_products import (_trim, _linear_product, _monic_rem,
    _tail_product, balanced_group_blocks, shared_group_residues, shared_factor)
from .prime_modular_products import _first_divisor

@dataclass(frozen=True)
class CombinedProduct:
    """Exact residue, or a verified proper factor if a nonunit blocks division."""
    residue: Optional[int]
    factor: Optional[int]
    remainder_steps: int


def _gcd(n,r):
    return mutual_divisor(n,r) if r else n


def polynomial_resultant(a,b,modulus):
    """Compute Res(A,B) mod N, or return a proper factor of N.

    Constant-first coefficient lists. For nonzero A,B of degrees a,b,
    R=A rem B (degree r), Res(A,B)=(-1)^(ab)lc(B)^(a-r)Res(B,R).
    Use kuttaka to invert lc(B) only after mutual division proves it a unit.
    If gcd(lc(B),N)>1, it is a proper factor (lc(B) is reduced and nonzero).
    If the remainder is zero for nonconstant B, the resultant is zero.
    The residue is exact even for composite N if all required inversions
    exist. Returns an explicit factor instead of a residue otherwise.
    This is a derived Euclidean resultant, not a historical Sanskrit rule.
    """
    if type(modulus) is not int or modulus<2:raise ValueError('modulus >=2')
    a=list(a);b=list(b)
    if not a or not b or any(type(x) is not int for x in a+b):raise ValueError('integer polynomial coefficients required')
    n=modulus;a=_trim([x%n for x in a]);b=_trim([x%n for x in b]);acc=1;steps=0
    # Zero-polynomial inputs are explicitly assigned zero in this API. For
    # monic group polynomials this convention is never needed.
    if a==[0] or b==[0]:
        return CombinedProduct(0,None,steps)
    while True:
        da,db=len(a)-1,len(b)-1
        if db==0:return CombinedProduct(acc*pow(b[0],da,n)%n,None,steps)
        if da==0:return CombinedProduct(acc*pow(a[0],db,n)%n,None,steps)
        if da<db:
            if da*db%2:acc=(-acc)%n
            a,b=b,a;continue
        lead=b[-1];g=_gcd(n,lead)
        if g!=1:return CombinedProduct(None,g,steps)
        inv=1 if lead==1 else kuttaka(lead,n,-1).multiplier
        # Most Euclidean steps lower the degree by one. Avoid constructing a
        # monic divisor and an extra normalized list in these common cases.
        if da==db:
            q=a[-1]*inv%n
            r=_trim([(x-q*y)%n for x,y in zip(a[:-1],b[:-1])])
        elif da==db+1:
            q1=a[-1]*inv%n
            q0=(a[-2]-q1*b[-2])*inv%n
            r=_trim([(a[0]-q0*b[0])%n]+[(a[i]-q0*b[i]-q1*b[i-1])%n for i in range(1,db)])
        else:
            monic=[v*inv%n for v in b]
            r=_monic_rem(a,monic,n)
        steps+=1
        if r==[0]:return CombinedProduct(0,None,steps)
        dr=len(r)-1
        acc=acc*pow(lead,da-dr,n)%n
        if da*db%2:acc=(-acc)%n
        a,b=b,r


def combined_group_product(start_block,blocks,count,modulus):
    """Return the complete-group product via Res(H,F), or a proper factor.

    H=product(Q-Q_j) monic; F=product(Q-d²). Both are monic even modulo
    composite N, so their degrees cannot change at construction. The
    resultant equals product(F(Q_j)), including repeated roots. No separate
    F(Q_j) list is produced. A nonunit in the Euclidean recurrence is already
    a valid compositeness witness. Empty group collection has product 1.
    """
    if any(type(x) is not int for x in (start_block,blocks,count,modulus)) or start_block<0 or blocks<1 or count<0 or modulus<2:raise ValueError('invalid group interval or modulus')
    if not count:return CombinedProduct(1,None,0)
    n=modulus
    f=_linear_product([d%n for d in group_offset_squares(blocks)],n)
    x=(30*start_block+15*blocks)%n;h=30*blocks%n;q=x*x%n;h2=h*h%n;points=[]
    for _ in range(count):
        points.append(q);q=(q+2*h*x+h2)%n;x=(x+h)%n
    hpoly=_linear_product(points,n)
    return polynomial_resultant(hpoly,f,n)


def aggregate_shared_factor(n,blocks=None,*,least=False):
    """Cycle 14 evaluation with ONE aggregate gcd before group localization.

    Residues are still produced separately; combine them and the exact tail
    modulo n. If gcd=1, prime; if proper gcd and least=False, return it.
    Otherwise localize first nonunit group; gcd=n is never returned as a factor.
    No prime table and no candidates past floor sqrt(n). This control tests
    whether aggregation alone is useful, distinct from the resultant method.
    """
    if type(n) is not int or n<2 or (blocks is not None and (type(blocks) is not int or blocks<1)):raise ValueError('invalid integer or group width')
    p=SMALL[n%30]
    if p:return None if p==n else p
    rr=square_root(n);b=rr.root
    if rr.remainder==0 and not least:return b
    m=balanced_group_blocks(b) if blocks is None else blocks;w=30*m;t=(b+1)//w
    values=shared_group_residues(0,m,t,n);tail=_tail_product(n,t*w,b);acc=tail
    for v in values:acc=acc*v%n
    g=_gcd(n,acc)
    if g==1:return None
    if g<n and not least:return g
    for j,v in enumerate(values):
        if _gcd(n,v)>1:return _first_divisor(n,j*w,(j+1)*w-1)
    return _first_divisor(n,t*w,b)


def resultant_factor(n,blocks=None,*,least=False):
    """Exact factor/None via combined resultant, with safe localization.

    Screen 2/3/5, squares; full group resultant and clipped tail. If a
    proper factor is revealed by a nonunit or the final gcd, return it.
    When gcd=n or least requested, use the existing exact shared evaluator
    to locate the first divisor. For primes no per-group residues produced.
    """
    if type(n) is not int or n<2 or (blocks is not None and (type(blocks) is not int or blocks<1)):raise ValueError('invalid integer or group width')
    p=SMALL[n%30]
    if p:return None if p==n else p
    rr=square_root(n);b=rr.root
    if rr.remainder==0 and not least:return b
    m=balanced_group_blocks(b) if blocks is None else blocks;w=30*m;t=(b+1)//w
    result=combined_group_product(0,m,t,n)
    if result.factor is not None:
        return shared_factor(n,m,least=True) if least else result.factor
    r=result.residue*_tail_product(n,t*w,b)%n;g=_gcd(n,r)
    if g==1:return None
    if g<n and not least:return g
    return shared_factor(n,m,least=least)
