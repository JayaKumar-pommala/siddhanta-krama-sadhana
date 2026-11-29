"""Līlāvatī 79–94 and 176–185, continuous edition numbering.

Native product/quotient and triangle-splitting procedures. Fraction preserves
all intermediate quantities exactly. Square-root lengths are represented by
Karani; no trigonometry. Domain guards are editorial, not textual readings.
The APIs retain independent source profiles; no replacement of earlier APIs.
"""
from fractions import Fraction as F
from .karani import Karani, rational_root


def exchanged_quantity(quantity, source_price, source_lot, target_price, target_lot):
    """LIL-088–089, भाण्डप्रतिभाण्डक: equalize value, then recover quantity.

    Prices must share one monetary unit. Each price refers to its supplied
    lot size. Return exact target quantity; no assumption of market rates.
    Example: ten mangoes, 16 pana per 300 mangoes, 1 pana per 30 pomegranates
    gives 16 pomegranates. (The source's 30 is the number of pomegranates.)
    """
    q,p,a,r,b=map(F,(quantity,source_price,source_lot,target_price,target_lot))
    if q<0 or min(p,a,r,b)<=0: raise ValueError('positive prices and lots required')
    return q*p*b/(a*r)


def split_principal_interest(total, reference_principal, reference_period, reference_interest, elapsed):
    """LIL-090–091, मिश्रक: split combined amount in the ratio P*T : I*t.

    Periods use the same unit. Constant simple proportional accrual only,
    not compounding. Returns (मूलधन, कलान्तर). For total 1000 and reference
    100, 1 month, 5, elapsed 12 months: (625,375).
    """
    m,p,T,i,t=map(F,(total,reference_principal,reference_period,reference_interest,elapsed))
    if min(p,T)<=0 or min(m,i,t)<0: raise ValueError('invalid accrual data')
    a,b=p*T,i*t
    return m*a/(a+b),m*b/(a+b)


def equal_interest_allocation(total, terms):
    """LIL-092–093: portions giving equal फल under differing simple rates.

    Each term is (reference capital, reference period, reference interest,
    elapsed period). Form each समफल weight P*T/(I*t); distribute total
    in these weights. Returns portions, common interest; exact rational.
    All rates and periods must be positive. No compounding assumed.
    """
    total=F(total); w=[]
    if total<0: raise ValueError('negative capital')
    for term in terms:
        p,T,i,t=map(F,term)
        if min(p,T,i,t)<=0: raise ValueError('positive reference quantities required')
        w.append(p*T/(i*t))
    if not w: raise ValueError('empty terms')
    common=total/sum(w,F(0))
    return tuple(common*x for x in w),common


def triangle_components(base,left,right):
    """LIL-178/180: base projection and squared height, using difference of squares.

    left/right measure from the same respective endpoints in both triangles.
    Strict triangle inequalities; signed projection allowed for obtuse case.
    Return (आबाधा from left, squared लम्ब). Units are length and length².
    """
    b,l,r=map(F,(base,left,right))
    if min(b,l,r)<=0 or not abs(l-r)<b<l+r: raise ValueError('nondegenerate triangle required')
    p=(b*b+l*l-r*r)/(2*b)
    return p,l*l-p*p


def quadrilateral_diagonal_exact(base,upper_left,upper_right,lower_left,lower_right):
    """LIL-180–183: two triangles on opposite sides of a chosen diagonal.

    Returns projections, rational heights, second diagonal squared and area.
    Requires rational heights; use triangle_components for exact radicands
    when irrational. The opposite-side construction is an explicit input
    assumption; no claim that four sides determine a general quadrilateral.
    Area sums the two triangles; no cyclicity assumption. A second diagonal
    may fall outside the first for a concave construction.
    """
    b=F(base); p,h2=triangle_components(b,upper_left,upper_right)
    q,k2=triangle_components(b,lower_left,lower_right)
    h,k=rational_root(h2),rational_root(k2)
    if h is None or k is None: raise ValueError('irrational height; use separate radicands')
    return p,q,h,k,(p-q)**2+(h+k)**2,b*(h+k)/2


def parallel_side_geometry(bottom,top,left,right):
    """LIL-184–185: equal perpendiculars; triangle based on difference of parallel sides.

    bottom>top>0. Return left offset, squared common height, squared diagonals,
    squared area, preserving exact radicands. Equal bases are a separate case
    not resolved by this difference-base procedure. Left offset may be signed.
    """
    b,t,l,r=map(F,(bottom,top,left,right))
    if not b>t>0: raise ValueError('require bottom greater than positive top')
    p,h2=triangle_components(b-t,l,r)
    return p,h2,(p+t)**2+h2,(b-p)**2+h2,((b+t)/2)**2*h2
