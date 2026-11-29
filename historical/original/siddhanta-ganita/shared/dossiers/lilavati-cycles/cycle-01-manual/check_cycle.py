"""Manual cycle evidence: rational arithmetic for LIL-037–042 and 232–238.

Source: root-text locators Lil_37–42, Lil_232–238 in the GRETIL index and
corresponding Sanskrit typed editions (see evidence notes). Fraction is used
for exact representation; the arithmetic rules are explicit. This file is an
independent check, not a replacement of the existing production modules.
"""
from fractions import Fraction as F
from math import isqrt

def exact_root(value):
    """Return the nonnegative rational square root, or reject non-square inputs."""
    value=F(value)
    if value<0: raise ValueError('negative radicand')
    a,b=isqrt(value.numerator),isqrt(value.denominator)
    if a*a!=value.numerator or b*b!=value.denominator: raise ValueError('not a rational square')
    return F(a,b)

def shadow_pair(d,e,h=12):
    """LIL-232: two nonnegative shadows from positive shadow/hypotenuse differences.
    General h is a derived extension; the source fixes h=12 (constant 576).
    Return smaller and larger shadows and associated hypotenuses. Exact rational
    branch only; equal differences, negative shadows and irrational results excluded.
    """
    d,e,h=map(F,(d,e,h))
    if not d>e>0 or h<=0: raise ValueError('require d>e>0 and h>0')
    s=e*exact_root(1+4*h*h/(d*d-e*e))
    a,b=(s-d)/2,(s+d)/2
    if a<0: raise ValueError('negative shadow')
    # Difference-of-squares identity gives sum of hypotenuses.
    ksum=s*d/e
    return a,b,(ksum-e)/2,(ksum+e)/2

def run():
    import sys
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).parent/'baseline'/'siddhanta-ganita'))
    from src.lilavati_procedures import lamp_shadow,lamp_height
    fractions=[F(1,5),F(1,4),F(1,3),F(1,2),F(1,6)]
    total=sum(fractions,F(0)); assert total==F(29,20); assert 3-total==F(31,20)
    assert F(7,3)*F(15,7)==5; assert F(1,2)*F(1,3)==F(1,6)
    assert F(5)/F(7,3)==F(15,7); assert F(1,6)/F(1,3)==F(1,2)
    assert shadow_pair(19,13)==(F(7,2),F(45,2),F(25,2),F(51,2))
    a,b,k,l=shadow_pair(19,13); assert k*k-a*a==l*l-b*b==144
    assert lamp_shadow(F(1,2),F(7,2),3)==F(1,2)
    assert lamp_height(F(1,2),3,F(2,3))==F(11,4)
    # Exhaustively test generated rational shadows using a positive parameter t=k+s.
    count=0
    for t in range(12,61):
        for u in range(t+1,62):
            a,b=(F(t)-F(144,t))/2,(F(u)-F(144,u))/2
            k,l=(F(t)+F(144,t))/2,(F(u)+F(144,u))/2
            assert shadow_pair(b-a,l-k)==(a,b,k,l)
            count+=1
    print('Original examples: 9 result values (six fraction cases, one shadow pair, two lamp examples); all verified.')
    print('Derived rational shadow pair cases:',count,'passed')
if __name__=='__main__': run()
