"""Līlāvatī 95–110, 186–200; Paramēśvara supplementary rule p.56.

All inputs are in one native measurement unit per dimension. Fraction is
an exact arithmetic carrier; no modern trigonometric or solver dependency.
Symbols and domain guards are editorial reconstructions, not Sanskrit
quotations. Root-text and commentary-only functions remain distinguishable.
"""
from fractions import Fraction as F


def _positive(values):
    values=tuple(map(F,values))
    if not values or min(values)<=0: raise ValueError('positive quantities required')
    return values


def proportional_shares(total, weights):
    """LIL-94–95: प्रक्षेपक; multiply each contribution by combined value,
    then divide by the sum of contributions. Return exact shares in input order.
    Example: 300 distributed as 51:68:85 -> 75,100,125. Total >= 0.
    """
    w=_positive(weights); total=F(total)
    if total<0: raise ValueError('negative total')
    return tuple(total*x/sum(w) for x in w)


def commodity_bundle(budget, items):
    """LIL-98–100: पण्य, मूल्य and स्वभाग. Each item is (price, lot, share).
    Calculate the price of each share, sum the prices, divide budget by that
    sum and scale both quantities and costs. All prices use a common unit;
    quantities may be different commodities with explicitly fixed share units.
    Returns (quantities, costs). Positive lot, price, share; nonnegative budget.
    """
    items=tuple(_positive(row) for row in items); budget=F(budget)
    if not items or budget<0: raise ValueError('empty mixture or negative budget')
    costs=tuple(p*s/q for p,q,s in items); scale=budget/sum(costs)
    return tuple(scale*s for _,_,s in items),tuple(scale*c for c in costs)


def equal_gem_values(counts, gift=1, chosen=None):
    """LIL-101–102: each merchant gives gift gems to every other merchant.
    Residual coefficient = original count minus number of merchants times gift.
    Common remaining value is a freely chosen इष्ट; when omitted use product
    of residual coefficients as the text's integral-value construction.
    Returns (unit values, equal final holdings value). Requires positive residuals;
    does not assert uniqueness of prices without fixing the chosen scale.
    """
    counts=_positive(counts); g=F(gift)
    if g<0 or len(counts)<2: raise ValueError('invalid exchange')
    residual=_positive(x-len(counts)*g for x in counts)
    if chosen is None:
        chosen=F(1)
        for x in residual: chosen*=x
    chosen=F(chosen)
    if chosen<=0: raise ValueError('positive chosen value required')
    p=tuple(chosen/x for x in residual)
    return p,chosen+g*sum(p)


def gold_grade(lots):
    """LIL-103: सुवर्णवर्ण; weighted grade from (weight, वर्ण) pairs.
    Grades are native grades, not converted to modern fineness; positive weights,
    nonnegative grades. Returns (total mass, grade, weight-grade product sum).
    """
    lots=tuple(tuple(map(F,x)) for x in lots)
    if not lots or any(m<=0 or g<0 for m,g in lots): raise ValueError('invalid lot')
    mass=sum(m for m,g in lots); product=sum(m*g for m,g in lots)
    return mass,product/mass,product


def refined_gold(lots, *, mass=None, grade=None):
    """LIL-103–105: preserve the sum of weight-grade products under the
    prescribed idealized purification. Supply exactly one final mass or grade;
    return the other. No chemical or metallurgical claim beyond the model.
    """
    if (mass is None)==(grade is None): raise ValueError('supply exactly one')
    _,_,p=gold_grade(lots); v=F(mass if mass is not None else grade)
    if v<=0: raise ValueError('positive final quantity required')
    return p/v


def unknown_gold_grade(known, unknown_mass, target_grade):
    """LIL-106–107: subtract known weight-grade products from total desired
    product and divide by the unknown lot's known mass. Nonnegative solution.
    """
    m,_,p=gold_grade(known); u=F(unknown_mass); t=F(target_grade)
    if u<=0 or t<0: raise ValueError('invalid mass or grade')
    x=((m+u)*t-p)/u
    if x<0: raise ValueError('no nonnegative grade')
    return x


def unknown_gold_mass(known, unknown_grade, target_grade):
    """LIL-108–109: divide the difference of desired and actual known products
    by the difference of grades. Equal grades do not determine a unique mass.
    Returns a nonnegative mass or raises for inconsistent/nonunique data.
    """
    m,_,p=gold_grade(known); g,t=map(F,(unknown_grade,target_grade))
    if min(g,t)<0 or g==t: raise ValueError('invalid or undetermined grade')
    x=(m*t-p)/(g-t)
    if x<0: raise ValueError('no nonnegative mass')
    return x


def two_gold_weights(low, high, target, chosen=1):
    """LIL-110–111: weights are opposite grade differences times इष्ट.
    Return low-grade weight, high-grade weight. Strict interior target gives
    both weights positive; scale chosen freely. No unique total mass stated.
    """
    l,h,t,k=map(F,(low,high,target,chosen))
    if not 0<=l<t<h or k<=0: raise ValueError('require low < target < high and positive scale')
    return k*(h-t),k*(t-l)


def _quad_products(sides):
    a,b,c,d=_positive(sides); s=a+b+c+d
    if max(a,b,c,d)*2>=s: raise ValueError('degenerate quadrilateral')
    return (a*b+c*d,a*d+b*c,a*c+b*d),(s-2*a,s-2*b,s-2*c,s-2*d)


def prescribed_diagonal_squares(sides):
    """LIL-188: sides in cyclic order; return squared diagonal lengths for
    the particular constructed configuration, not arbitrary four-sided figures.
    Return (B*C/A,A*C/B), where A=ab+cd, B=ad+bc, C=ac+bd.
    """
    (a,b,c),_=_quad_products(sides)
    return b*c/a,a*c/b


def constructed_quad_from_right_triangles(first,second):
    """LIL-189–190: scale each जात्य triangle's legs by other's hypotenuse.
    Inputs (भुजा, कोटि, कर्ण), both positive exact right triples. Output ordered
    sides, two bilinear diagonal lengths and common hypotenuse product for
    the permuted configuration. Side order chosen to match LIL-188 convention.
    """
    a,b,c=_positive(first); d,e,f=_positive(second)
    if a*a+b*b!=c*c or d*d+e*e!=f*f: raise ValueError('right triangles required')
    return (d*c,a*f,e*c,b*f),(a*e+b*d,a*d+b*e),c*f


def commentary_circumradius_squared(sides):
    """Paramēśvara commentary, supplementary verse p.56 (printed p.93–94),
    not a Līlāvatī root verse: product of three pairwise-product sums divided
    by the product of four differences (sum of other sides minus each side).
    Returns squared half-diameter for the configuration whose four corners
    lie on the circle; no assumption that a general quadrilateral is cyclic.
    The limiting triangle case is separately described by the commentator.
    """
    (a,b,c),dif=_quad_products(sides); den=F(1)
    for x in dif: den*=x
    return a*b*c/den


def sandhi_segments(base, heights, sides, diagonals, offsets):
    """LIL-193–194: संधि and पीठ; offsets are the horizontal segment from
    the associated outer base endpoint, measured inwards. Heights and sides
    must satisfy the right-triangle relation. Each diagonal is the line
    from the opposite base endpoint to the given top point. Return पीठ,
    lower perpendicular segments and lower diagonal segments, in corresponding
    order (the lower diagonal uses the *other* diagonal length). Interior
    foot and noncrossed top sides required. No irrational root rounding.
    """
    b=F(base); h=_positive(heights); s=_positive(sides); d=_positive(diagonals); o=_positive(offsets)
    if any(len(x)!=2 for x in (h,s,d,o)) or b<=sum(o): raise ValueError('invalid interior configuration')
    p=tuple(b-x for x in o)
    if any(h[i]**2+o[i]**2!=s[i]**2 or h[i]**2+p[i]**2!=d[i]**2 for i in range(2)):
        raise ValueError('inconsistent lengths')
    return p,tuple(o[i]*h[1-i]/p[1-i] for i in range(2)),tuple(o[i]*d[1-i]/p[1-i] for i in range(2))


def diagonal_crossing(base, heights, offsets):
    """LIL-195: extend diagonals to opposite verticals, making वंश values.
    The previous crossed-pole proportion gives intersection height and base
    segments. Return poles, crossing height, two segments from left/right.
    Input ordering as sandhi_segments; positive interior offsets.
    """
    b=F(base); h,k=_positive(heights); u,v=_positive(offsets)
    if b<=u+v: raise ValueError('invalid interior configuration')
    p,q=b*h/(b-u),b*k/(b-v)
    z=p*q/(p+q)
    # line from left rises to q at right; line from right rises to p at left.
    return (p,q),z,(b*z/q,b*z/p)


def suchi_extension(base, heights, offsets, sides):
    """LIL-196–198: extend both sides to their common apex (सूची).
    Equalize the first संधि to the second height by proportion, sum with
    the second संधि, recover both base segments and full apex height, then
    scale the original sides. Exact Fraction results. Same inward-offset
    convention as sandhi_segments; positive interior feet required.
    """
    b=F(base); h,k=_positive(heights); u,v=_positive(offsets); a,c=_positive(sides)
    if b<=u+v or h*h+u*u!=a*a or k*k+v*v!=c*c: raise ValueError('inconsistent configuration')
    same=u*k/h; den=same+v; z=b*k/den
    return (b*same/den,b*v/den),z,(a*z/h,c*z/k)
