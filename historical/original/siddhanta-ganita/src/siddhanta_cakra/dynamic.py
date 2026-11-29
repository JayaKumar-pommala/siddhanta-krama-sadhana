"""SC-14 dynamic orientation and sparse hit-driven chart. No new proof method."""
from math import gcd,isqrt,prod
from collections import defaultdict
from .rotation import RotatingCurveSearch,orbit_index,factors_from_hit,rotated_hits
from .operations import strip_support
from ..prime_expanded_elliptic import DISCRIMINANTS

class DynamicCurveSearch(RotatingCurveSearch):
    def orders(self,n,D):
        """Rotate r and -r to the smaller representative before descent.
        For target >4, the larger representative exceeds sqrt(target); its
        first remainder equals the smaller representative. Same terminal b.
        """
        if n<5 or n%2==0 or D not in DISCRIMINANTS:return ()
        d=-D//4 if D%4==0 else -D
        z=self.sqrt(-d,n)
        if z is None:return ()
        traces=set()
        for target in ((n,) if D%4==0 else (n,4*n)):
            roots={z,n-z}
            if target==4*n:roots={r+k*n for r in roots for k in range(4) if (r+k*n)%2}
            roots={r for r in roots if 0<r<target}
            self.stats['descent_original']+=len(roots)
            roots={min(r,target-r) for r in roots}
            self.stats['descent_actual']+=len(roots)
            for r in roots:
                a,b=target,r
                while b and b*b>target:a,b=b,a%b
                if not b:continue
                v2,rem=divmod(target-b*b,d)
                if rem or v2<0:continue
                v=isqrt(v2)
                if v*v!=v2:continue
                t=b if target==4*n else 2*b
                traces.update((t,-t))
                if D==-4:traces.update((2*v,-2*v))
                if D==-3:
                    vv=v if target==4*n else 2*v
                    for u in (t+3*vv,t-3*vv):
                        if u%2==0:traces.update((u//2,-u//2))
        return tuple(sorted(n+1-t for t in traces if n+1-t>0))

def dynamic_residuals(n,entries,levels,stats,*,audit=False):
    """Build only actual hit relationships; optional explicit diagonal/vedha audit.
    GCD gives exact hit support, so empty positions require no mask. Retain all
    associations; the optional checks never suppress factors. No assumption n prime.
    """
    assoc,orbits=orbit_index(n,entries,validate_norm=audit);c=n+1;P=levels[-1][0]
    stats['orbits']+=len(orbits);stats['tile_entries']+=len(entries)
    if not orbits:return assoc,{}
    moduli=[c*c-o.trace*o.trace if o.minus is not None and o.plus is not None else (o.minus if o.minus is not None else o.plus) for o in orbits]
    G=gcd(P,prod(moduli));stats['root_support_calls']+=1
    out={};mask_cache={}
    for o,h in zip(orbits,moduli):
        g=gcd(G,h);stats['paired_orders']+=int(o.minus is not None and o.plus is not None)
        if audit and g>1:
            for p,e in factors_from_hit(g,g,levels)[0]:
                # Orient along the coordinate with smaller residue magnitude.
                a,b=c%p,o.trace%p;turn=int(min(b,p-b)<min(a,p-a))
                u,v=rotated_hits(a,b,p,turn);stats['diagonal_lookups']+=1
                if not ((u and o.minus is not None) or (v and o.plus is not None)):raise ArithmeticError('missing active diagonal')
                for D in o.ds:
                    key=D,p
                    if key not in mask_cache:mask_cache[key]=(p==2 or D%p==0 or (n-1)%p==0 or pow(D%p,(p-1)//2,p)==1)
                    stats['mask_intersections']+=1
                    if not mask_cache[key]:raise ArithmeticError('invalid exclusion at actual hit')
        for m in (o.minus,o.plus):
            if m is not None:out[m]=strip_support(m,g)
    return assoc,out
