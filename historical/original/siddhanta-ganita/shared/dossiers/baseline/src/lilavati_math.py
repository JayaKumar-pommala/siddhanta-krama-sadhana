"""Further लीलावती procedures: श्रेढी 52–55, क्षेत्र 39–43, चिति 52.

Exact rational arithmetic. The circumference ratios are separate textual
profiles, not imported modern constants. Root-valued chord calculations
retain an exact radicand through Karani. Geometric power follows the
odd-decrement/even-halving and reversed operation sequence of verse 55.
"""
from fractions import Fraction
from .karani import Karani

def progression_first(total,n,increment):
    """Recover मुख from total, गच्छ and चय."""
    if type(n) is not int or n<=0: raise ValueError('positive count required')
    return Fraction(total)/n-Fraction(n-1,2)*Fraction(increment)

def progression_increment(total,n,first):
    """Recover चय; a single term does not identify an increment."""
    if type(n) is not int or n<2: raise ValueError('at least two terms required')
    return (Fraction(total)/n-Fraction(first))*Fraction(2,n-1)

def geometric_power(r,n):
    """Odd decrement records multiplication, even halving records square."""
    if type(n) is not int or n<0: raise ValueError('nonnegative count required')
    r=Fraction(r); ops=[]
    while n:
        if n%2: ops.append('multiply'); n-=1
        else: ops.append('square'); n//=2
    v=Fraction(1)
    for op in reversed(ops): v=v*r if op=='multiply' else v*v
    return v

def geometric_sum(first,r,n):
    """गुणोत्तर total; r=1 is the explicitly derived constant-row case."""
    r=Fraction(r); power=geometric_power(r,n)
    return Fraction(first)*n if r==1 else Fraction(first)*(power-1)/(r-1)

def circle_measures(diameter,profile='sukshma'):
    """क्षेत्र 39–40: circumference, plane area, surface area, globe volume."""
    d=Fraction(diameter)
    if d<0: raise ValueError('nonnegative diameter required')
    ratio={'sukshma':Fraction(3927,1250),'sthula':Fraction(22,7)}[profile]
    c=d*ratio; a=c*d/4; surface=4*a
    return c,a,surface,surface*d/6

def full_chord(diameter,sagitta):
    """क्षेत्र 43: twice the root of sagitta times remaining diameter."""
    d,s=Fraction(diameter),Fraction(sagitta)
    if d<=0 or not 0<=s<=d: raise ValueError('sagitta outside diameter')
    return Karani(4*s*(d-s))

def diameter_from_chord(chord,sagitta):
    """क्षेत्र 43: half-chord squared divided by sagitta, plus sagitta."""
    c,s=Fraction(chord),Fraction(sagitta)
    if c<0 or s<=0: raise ValueError('nonnegative chord and positive sagitta')
    return c*c/(4*s)+s

def brick_count(area,height,brick_volume):
    """चिति: volume divided by volume of one brick; exact quotient retained."""
    a,h,b=map(Fraction,(area,height,brick_volume))
    if min(a,h)<0 or b<=0: raise ValueError('invalid dimensions')
    return a*h/b
