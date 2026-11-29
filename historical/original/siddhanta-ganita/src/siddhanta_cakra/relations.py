"""SC-16: conductor-family norm propagation and shared point relations.
Existing proof verifier unchanged. Family proposals are search hints only.
"""
from collections import defaultdict
from functools import lru_cache
from math import gcd,isqrt
from .rotation import D_KERNELS
from .transform import TransformCurveSearch

FAMILIES=defaultdict(list)
for D,(s,f) in D_KERNELS.items():FAMILIES[s].append((f,D))
FAMILIES={s:tuple(sorted(rows)) for s,rows in FAMILIES.items()}
BASE={D:rows[0][1] for rows in FAMILIES.values() for f,D in rows}

class RelationCurveSearch(TransformCurveSearch):
    def __init__(self,backend,stats,**kw):
        super().__init__(backend,stats,**kw)
        self.base_orders=lru_cache(maxsize=512)(super().orders)
        self.curve_cache=lru_cache(maxsize=512)(lambda n,D:tuple(super(RelationCurveSearch,self).curves(n,D)))
    @lru_cache(maxsize=512)
    def family_norms(self,n,base):
        s,_=D_KERNELS[base];out=set()
        for m in self.base_orders(n,base):
            t=abs(n+1-m);z=4*n-t*t
            if z<0 or z%s:continue
            w=isqrt(z//s)
            if s*w*w==z:out.add((t,w))
        self.stats['family_builds']+=1
        return tuple(sorted(out))
    def orders(self,n,D):
        if D not in BASE or n<=427 or n%2==0:return super().orders(n,D)
        base=BASE[D]
        if D==base:return self.base_orders(n,D)
        s,f=D_KERNELS[D];out=set()
        for t,w in self.family_norms(n,base):
            if t and w%f==0 and (D%4!=0 or t%2==0):
                out.update((n+1-t,n+1+t))
        self.stats['family_propagations']+=1
        self.stats['family_orders']+=len(out)
        return tuple(sorted(m for m in out if m>0))
    def curves(self,n,D):
        return iter(self.curve_cache(n,D))

class PointRelations:
    """Reuse sampled point roots and unit-scale transports from existing rows.
    A cached absence is reused only for identical RHS up to a unit square.
    Do not discard isomorphic curves: their sampled positions can differ.
    """
    def __init__(self,stats):
        self.stats=stats;self.points={}
    def point(self,n,A,B,x,sqrt):
        key=n,A,B,x
        if key in self.points:self.stats['point_root_reuses']+=1;return self.points[key]
        # Small integer scaling, specifically useful for j=1728 and j=0.
        # Only use an already opened source position; no speculative work.
        if (A==0 or B==0) and max(A,B)<1000:
            for u in (2,3,4):
                if x%(u*u) or A%(u**4) or B%(u**6) or gcd(u,n)!=1:continue
                old=n,A//u**4,B//u**6,x//(u*u)
                if old not in self.points:continue
                r=self.points[old];y=None if r is None else r*u**3%n
                if y is not None and (y*y-x**3-A*x-B)%n:raise ArithmeticError('invalid transported point')
                self.points[key]=y;self.stats['point_transports']+=1;return y
        y=sqrt(x**3+A*x+B,n);self.points[key]=y;return y
