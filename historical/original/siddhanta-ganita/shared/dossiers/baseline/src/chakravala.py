"""वर्गप्रकृति, भावना and चक्रवाल — बीजगणित 70–75 (segmented witness).

State (x,y,k) denotes ज्येष्ठ, ह्रस्व, क्षेप with x²-D*y²=k. Positive
nonsquare integer प्रकृति D only.  Each cycle solves the prescribed
कुट्टक (y*m+x divisible by |k|); the candidate minimizing |m²-D| is
selected in that residue class.  The division by |k| and composition
identities are an explicit algebraic realization of the source. This
bounded implementation stops at k=±1; at -1 it applies भावना to the
same pair. The textual shortcuts for ±2 and ±4 are not implemented.
A step limit or repeated state raises, never returns a guessed solution.
"""
from dataclasses import dataclass
from typing import Tuple
from .kuttaka import kuttaka
from .roots import square_root

@dataclass(frozen=True)
class State:
    x: int
    y: int
    k: int

@dataclass(frozen=True)
class CycleResult:
    solution: State
    states: Tuple[State, ...]
    multipliers: Tuple[int, ...]
    composed_negative_one: bool


def bhavana(D: int, p: State, q: State) -> State:
    """वज्राभ्यास composition: multiply the क्षेप values, preserving identity."""
    if D<=0 or p.x*p.x-D*p.y*p.y!=p.k or q.x*q.x-D*q.y*q.y!=q.k:
        raise ValueError('invalid वर्गप्रकृति state')
    return State(p.x*q.x+D*p.y*q.y,p.x*q.y+p.y*q.x,p.k*q.k)


def chakravala(D: int, max_steps: int=1000) -> CycleResult:
    """Run the cyclic method; ties use the smaller nonnegative multiplier.

    The initial square is the first integer square above D; the closest
    allowed m below and above sqrt(D) exhaust the minimum candidates
    because m² is monotone for nonnegative m. No floating point is used.
    k=−1 is composed with itself. This is not a claim of global minimality
    or termination for all starting states.
    """
    if type(D) is not int or D<2 or type(max_steps) is not int or max_steps<0:
        raise ValueError('D>=2 and nonnegative integer step bound required')
    r=square_root(D)
    if r.remainder==0:
        raise ValueError('nonsquare प्रकृति required')
    s=State(r.root+1,1,(r.root+1)**2-D); states=[s]; ms=[]
    for _ in range(max_steps+1):
        if s.k in (-1,1):
            sol=bhavana(D,s,s) if s.k==-1 else s
            return CycleResult(sol,tuple(states),tuple(ms),s.k==-1)
        if len(ms)==max_steps:
            break
        h=abs(s.k)
        residue=kuttaka(s.y,h,s.x).multiplier
        low=residue+((r.root-residue)//h)*h
        candidates=[m for m in (low,low+h) if m>=0]
        m=min(candidates,key=lambda m:(abs(m*m-D),m))
        a,b,c=s.x*m+D*s.y,s.x+s.y*m,m*m-D
        if a%h or b%h or c%s.k:
            raise ArithmeticError('nonintegral cyclic transition')
        t=State(a//h,b//h,c//s.k)
        if t.x*t.x-D*t.y*t.y!=t.k:
            raise ArithmeticError('cycle invariant failed')
        if t in states:
            raise RuntimeError('cyclic state repeated before completion')
        states.append(t); ms.append(m); s=t
    raise RuntimeError('step bound exhausted; no conclusion')
