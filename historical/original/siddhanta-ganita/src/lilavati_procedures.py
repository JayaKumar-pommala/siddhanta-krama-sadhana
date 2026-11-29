"""Selected independent लीलावती rules; see research/LILAVATI_STUDY.md.

References use the local numbering of Sanskrit Wikisource लीलावती ३,
qualified by subject (the geometry section restarts numbering). Arithmetic
is rational, with exact root extraction delegated to the existing native
roots/Karani modules. No external numerical or astronomical model is used.
The APIs and domain checks are editorial engineering decisions, not verses.
"""
from fractions import Fraction as F
from .karani import Karani, rational_root


def square_shift(n, offset):
    """परिकर्म 9: square via (n-offset)(n+offset)+offset².

    Example: 297² = (297-3)(297+3)+9. Rational inputs allowed.
    """
    n, e = F(n), F(offset)
    return (n-e)*(n+e)+e*e


def fraction_adjust(value, share):
    """भागानुबन्ध/अपवाह 17–18: add signed fraction of the value itself.

    share=1/3 adds a third; share=-1/3 removes a third. This is the
    self-share case, not an arbitrary nested fraction parser.
    """
    return F(value)*(1+F(share))


def reverse_operations(result, operations):
    """व्यस्तविधि 23–24: undo an ordered sequence, last operation first.

    Operations are (name, rational operand) pairs: add, subtract, multiply,
    divide, self_share, square, root. Square inversion uses the nonnegative
    rational root only; irrational or ambiguous signed branches are outside
    this API. Root denotes the forward nonnegative square root. A zero
    multiplier or zero self-share factor destroys invertibility.
    """
    x=F(result)
    for op,arg in reversed(tuple(operations)):
        a=F(arg) if arg is not None else None
        if op=='add': x-=a
        elif op=='subtract': x+=a
        elif op=='multiply': x/=a
        elif op=='divide':
            if not a: raise ZeroDivisionError('forward divisor zero')
            x*=a
        elif op=='self_share': x/=1+a
        elif op=='square':
            r=rational_root(x)
            if r is None: raise ValueError('nonnegative rational root required')
            x=r
        elif op=='root':
            if x<0: raise ValueError('forward root must be nonnegative')
            x*=x
        else: raise ValueError('unknown operation')
    return x


def ishta_scale(trial, trial_result, observed):
    """इष्टकर्म 25: scale trial quantity by observed/trial-result.

    Only homogeneous proportional operations; additive constants or roots
    of the unknown do not generally preserve proportionality.
    """
    return F(trial)*F(observed)/F(trial_result)


def square_difference_pair(square_difference, difference):
    """वर्गसंक्रमण 26: recover ordered quantities from a²-b² and a-b.

    A zero difference leaves the pair underdetermined; reject it.
    """
    d=F(difference); s=F(square_difference)/d
    return (s+d)/2,(s-d)/2


def root_quantity_solutions(observed, coefficient):
    """मूलगुणक 31: x + c√x = observed, with signed rational c.

    Complete the square in the nonnegative root u. Keep all nonnegative
    rational u branches; return squared roots. Irrational discriminant
    raises rather than pretending the equation has no solution.
    """
    v,c=F(observed),F(coefficient)
    disc=v+c*c/4
    if disc<0: return ()
    r=rational_root(disc)
    if r is None: raise ValueError('irrational root outside rational profile')
    return tuple(sorted({u*u for u in (-c/2+r,-c/2-r) if u>=0}))


def inverse_proportion(reference, result, desired):
    """व्यस्तत्रैराशिक 33–34: constant product, reference*result/desired."""
    p,f,i=map(F,(reference,result,desired))
    if min(p,i)<=0: raise ValueError('positive comparable quantities required')
    return p*f/i


def compound_proportion(base_result, direct=(), inverse=()):
    """पञ्चराशिकादि 35: each pair is (reference, desired), with its role explicit.

    Multiply desired/reference for direct factors; reference/desired for
    inverse factors. Never infer a factor's role from its position alone.
    """
    v=F(base_result)
    for pairs,flip in ((direct,False),(inverse,True)):
        for ref,des in pairs:
            a,b=F(ref),F(des)
            if min(a,b)<=0: raise ValueError('positive factor pair required')
            v*=a/b if flip else b/a
    return v


def allocate_proportion(total, weights):
    """मिश्रव्यवहार: प्रक्षेपक proportional allocation, unnumbered after 36.

    Preserve the total exactly. Weights are nonnegative and not all zero.
    """
    w=tuple(map(F,weights)); s=sum(w,F(0)); total=F(total)
    if not w or min(w)<0 or s<=0 or total<0: raise ValueError('invalid allocation')
    return tuple(total*i/s for i in w)


def filling_time(times):
    """वापीपरिपूर्ति 40: simultaneous constant positive filling rates.

    Each time is for one complete vessel. Leaks and changing flow excluded.
    """
    t=tuple(map(F,times))
    if not t or min(t)<=0: raise ValueError('positive fill times required')
    return 1/sum((1/x for x in t),F(0))


def alloy_ratio(low, high, target):
    """सुवर्ण 46: weights in ratio high-target : target-low.

    Target must lie between two distinct grades. Returns unscaled weights;
    use allocate_proportion to obtain quantities for a supplied total.
    """
    l,h,t=map(F,(low,high,target))
    if not l<h or not l<=t<=h: raise ValueError('unattainable target or grades')
    return h-t,t-l


def accumulated_sums(n):
    """श्रेढी 50: sum of successive sums from one through n."""
    if type(n) is not int or n<0: raise ValueError('nonnegative integer required')
    return n*(n+1)*(n+2)//6


def right_triangle(p,q):
    """क्षेत्र 7 (UoH 147): sides 2pq, p²-q², p²+q², p>q>0.

    Generates a valid right triangle; does not claim primitive or unique
    enumeration, nor a prime-number generator.
    """
    p,q=F(p),F(q)
    if not p>q>0: raise ValueError('require p>q>0')
    return 2*p*q,p*p-q*q,p*p+q*q


def triangle_measure(base,left,right):
    """क्षेत्र 16–17: base segments, exact height and area as Karani.

    Signed projection from left base vertex may be outside the base. A
    strict triangle inequality is required. Area is returned as an exact
    root quantity, not rounded to a decimal.
    """
    b,l,r=map(F,(base,left,right))
    if min(b,l,r)<=0 or not abs(l-r)<b<l+r: raise ValueError('invalid triangle')
    x=(b*b+l*l-r*r)/(2*b); y=b-x; h2=l*l-x*x
    return x,y,Karani(h2),Karani(b*b*h2/4)


def approximate_chord(diameter,circumference,arc):
    """क्षेत्र 47 / UoH 210: स्थूलजीवा, a full chord for a full-circle arc.

    P = arc*(C-arc); chord = 4*D*P/(5*C²/4-P). All inputs in consistent
    length units, 0<=arc<=C. C may be a supplied native circumference
    scale, D an independent diameter scale. Output is a rational
    approximation. Do not merge with canonical ज्या nodes. To obtain
    half-chord for a half-angle, supply the corresponding doubled arc
    and divide the resulting full chord by two.
    """
    d,c,a=map(F,(diameter,circumference,arc))
    if min(d,c)<=0 or not 0<=a<=c: raise ValueError('invalid arc or circle')
    p=a*(c-a)
    return 4*d*p/(5*c*c/4-p)


def excavation_volume(top_width,top_length,bottom_width,bottom_length,depth):
    """खात 50–51: face areas plus area formed from sums of side dimensions.

    Rectangular parallel sections with corresponding widths and lengths
    varying linearly along the depth (derived domain condition).
    Does not apply to arbitrary excavations from endpoint dimensions alone.
    """
    w,l,u,v,h=map(F,(top_width,top_length,bottom_width,bottom_length,depth))
    if min(w,l,u,v,h)<0: raise ValueError('nonnegative dimensions required')
    return h*(w*l+u*v+(w+u)*(l+v))/6


def lamp_shadow(gnomon,lamp_height,distance):
    """छाया unnumbered before 59: h*d/(H-h); level ground, H>h>0."""
    h,H,d=map(F,(gnomon,lamp_height,distance))
    if not H>h>0 or d<0: raise ValueError('invalid lamp geometry')
    return h*d/(H-h)


def lamp_height(gnomon,distance,shadow):
    """छाया 59: inverse of lamp_shadow, H=h+h*d/s; nonzero d and s."""
    h,d,s=map(F,(gnomon,distance,shadow))
    if min(h,d,s)<=0: raise ValueError('positive geometry required')
    return h+h*d/s
