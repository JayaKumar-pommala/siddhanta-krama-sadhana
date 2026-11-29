"""SC-13: fused rotational charts. Existing proof/search mathematics unchanged.

Physical chart rotations and modular rotations are different: a tile rotation
is an invertible address permutation, while quarter turns on residue axes
exchange the two diagonal labels. Reflection of the trace exchanges opposite
orders. None changes the parent, prime status, or proof conditions.
"""
from collections import defaultdict
from functools import lru_cache
from math import gcd, prod, isqrt
from itertools import combinations
from dataclasses import dataclass
from .operations import index_entries, shared_remainders, strip_support
from .hybrid import _support
from .native_search import NativeCurveSearch
from ..prime_expanded_elliptic import DISCRIMINANTS


def rotate_residue(a,b,p,turns=1):
    """Quarter turns about modular origin (0,0), not about a drawn cell centre."""
    if p<2:raise ValueError('invalid modulus')
    a,b=a%p,b%p
    k=turns%4
    if k==0:return a,b
    if k==1:return (-b)%p,a
    if k==2:return (-a)%p,(-b)%p
    return b,(-a)%p


def rotated_hits(a,b,p,turns=0):
    """Return ORIGINAL minus/plus diagonal labels after rotating both axes."""
    u,v=rotate_residue(a,b,p,turns)
    h=(u==v,(u+v)%p==0)
    return h[::-1] if turns%2 else h


def rotate_tile(address,side,turns=1):
    """Physical rotation within a tile; retain tile identity and invert exactly."""
    i,j,r,c=address
    if min(i,j,r,c)<0 or not(0<=r<side and 0<=c<side):raise ValueError('invalid tile')
    for _ in range(turns%4):r,c=c,side-1-r
    return i,j,r,c


def square_kernel(d):
    """Write positive d = s*f^2, s squarefree; small CM parameters only."""
    if d<1:raise ValueError('positive d required')
    f=max(k for k in range(1,isqrt(d)+1) if d%(k*k)==0)
    return d//(f*f),f

CM_KERNELS={-d:square_kernel(d) for D in DISCRIMINANTS for d in (-D//4 if D%4==0 else -D,)}

# Three signed square classes can compose another negative class. Precompute
# only small constant relationships; use only actual verified roots at runtime.
KERNEL_VALUES=tuple(sorted({s for s,f in CM_KERNELS.values()}))
@lru_cache(maxsize=1)
def composition_routes():
    out=defaultdict(list)
    for a,b,c in combinations(KERNEL_VALUES,3):
        g=gcd(a,b);u=a*b//(g*g);h=gcd(u,c);s=u*c//(h*h)
        if s in KERNEL_VALUES:out[s].append((a,b,c,g*h))
    return out

D_KERNELS={D:square_kernel(-D) for D in DISCRIMINANTS}

class RotatingCurveSearch(NativeCurveSearch):
    """Share the existing square-root kernel across signed CM square classes.
    Multiplying a verified root by f supplies a root for s*f². The existing
    order generator examines both signs, so root sign does not matter for
    prime modulus. Nonunit multipliers fall back to the original kernel.
    """
    def __init__(self,backend,stats,enabled=True,compose=False):
        super().__init__(backend);self.stats=stats
        original=self.sqrt
        known=defaultdict(dict)
        @lru_cache(maxsize=2048)
        def reduced(a,n):
            sf=CM_KERNELS.get(a)
            if sf is None:return original(a,n)
            stats['cm_root_requests']+=1
            before=original.cache_info().misses
            if not enabled or gcd(sf[1],n)!=1:
                r=original(a,n);stats['cm_kernel_calls']+=original.cache_info().misses-before
                return r
            s,f=sf;row=known[n]
            if s not in row:
                if compose:
                    for u,v,w,k in composition_routes()[s]:
                        if all(row.get(x) is not None for x in (u,v,w)) and gcd(k,n)==1:
                            r=row[u]*row[v]*row[w]*pow(k,-1,n)%n
                            if r*r%n!=(-s)%n:raise ArithmeticError('invalid composed root')
                            row[s]=r;stats['root_compositions']+=1;break
                if s not in row:row[s]=original(-s,n)
            r=row[s];stats['cm_kernel_calls']+=original.cache_info().misses-before
            if f!=1:stats['root_reuses']+=1
            if r is None:return None
            z=f*r%n
            if z*z%n!=a%n:raise ArithmeticError('invalid shared root')
            return z
        self.sqrt=reduced


@dataclass(frozen=True)
class RotationOrbit:
    trace:int
    minus:int|None
    plus:int|None
    ds:tuple


def orbit_index(n,entries,validate_norm=True):
    """SC04/05: one sparse canonical trace row; keep both signs and all D labels.
    Nine/ten-cell physical addresses are views of the same index, not copies.
    A valid norm for either opposite sign is valid for its reflected partner.
    Unpaired orders are retained, never fabricated. Invalid norms give no mask.
    """
    rows=defaultdict(set);valid=defaultdict(set);seen=set();c=n+1
    for e in entries:
        if e.n!=n or e.order<1:raise ValueError('mixed parent or invalid order')
        rows[e.order].add(e.D);t=abs(c-e.order);key=(t,e.D)
        if key not in seen:
            seen.add(key)
            if validate_norm and e.valid_norm():valid[t].add(e.D)
    assoc={(n,m):tuple(sorted(ds)) for m,ds in sorted(rows.items())}
    out=[]
    for t in sorted({abs(c-m) for m in rows}):
        a,b=c-t,c+t
        out.append(RotationOrbit(t,a if a in rows else None,b if t and b in rows else None,tuple(sorted(valid[t]))))
    return assoc,out


def factors_from_hit(v,g,levels):
    """Existing support-tree descent with a known root GCD; remove all powers."""
    hits=[]
    def split(i,j,h):
        if h==1:return
        if i==0:hits.append(levels[0][j]);return
        for k in (2*j,2*j+1):
            if k<len(levels[i-1]):split(i-1,k,gcd(h,levels[i-1][k]))
    split(len(levels)-1,0,g);out=[]
    for p in hits:
        e=0
        while v%p==0:v//=p;e+=1
        out.append((p,e))
    return tuple(out),v


def orbit_residuals(n,entries,levels,stats,mode='active'):
    """Fuse SC01–05: canonical opposite rows, shared remainder, active support.
    'paired': compact rotated opposite product, shared remainder and separation.
    'active': additionally compute only the primes that hit some row, intersect
    valid norm supports on this sparse set, and use rotated diagonals for small
    active primes. Both return exactly the same residuals as full trial division.
    No whole chart of primes is constructed. Coordinate rotations remain lazy
    views; not an extra pass over the arithmetic. No new primality theorem.
    """
    if mode not in ('paired','active','active_direct'):raise ValueError('unknown mode')
    assoc,orbits=orbit_index(n,entries,validate_norm=mode!="paired");P=levels[-1][0];c=n+1
    stats['orbits']+=len(orbits);stats['tile_entries']+=len(entries)
    if not orbits:return assoc,{}
    moduli=[c*c-o.trace*o.trace if o.minus is not None and o.plus is not None else (o.minus if o.minus is not None else o.plus) for o in orbits]
    stats['paired_orders']+=sum(o.minus is not None and o.plus is not None for o in orbits)
    # First collapse all directions into one small squarefree active support.
    G=gcd(P,prod(moduli));stats['root_support_calls']+=1
    if G==1:return assoc,{m:m for _,m in assoc}
    result={}
    if mode=='paired':
        for o,h in zip(orbits,moduli):
            g=gcd(G,h)
            for m in (o.minus,o.plus):
                if m is not None:result[m]=strip_support(m,g)
        return assoc,result
    # Only primes found in the root support require an exclusion decision.
    ps=tuple(p for p,e in factors_from_hit(G,G,levels)[0]);stats['active_primes']+=len(ps)
    allmask=(1<<len(ps))-1;exceptions=0
    for i,p in enumerate(ps):
        if p==2 or (n-1)%p==0:exceptions|=1<<i
    ds_masks={};kernel_masks={};support_cache={};directmask=sum(1<<i for i,p in enumerate(ps) if p<=31 or mode=='active_direct')
    for o,h in zip(orbits,moduli):
        mask=allmask
        for D in o.ds:
            if D not in ds_masks:
                s,f=D_KERNELS.get(D,(0,0))
                if not s:s,f=square_kernel(-D)
                if s not in kernel_masks:
                    bits=exceptions
                    for i,p in enumerate(ps):
                        if not bits>>i&1 and (s%p==0 or pow((-s)%p,(p-1)//2,p)==1):bits|=1<<i
                    kernel_masks[s]=bits;stats['kernel_masks']+=1
                bits=kernel_masks[s]
                if f!=1:
                    for i,p in enumerate(ps):
                        if f%p==0:bits|=1<<i
                ds_masks[D]=bits
            mask&=ds_masks[D];stats['mask_intersections']+=1
        # Rotational rule: a quarter turn swaps the labelled diagonals.
        # Store the original label via parity; alternate orientation by row.
        a,b=o.minus,o.plus;sm=mask&directmask;turns=o.trace&3
        while sm:
            bit=sm&-sm;i=bit.bit_length()-1;p=ps[i];sm^=bit
            u,v=rotated_hits(c,o.trace,p,turns);stats['diagonal_lookups']+=1
            if u and a is not None:a=strip_support(a,p)
            if v and b is not None:b=strip_support(b,p)
        rest=mask&~directmask
        if rest not in support_cache:support_cache[rest]=prod(p for i,p in enumerate(ps) if rest>>i&1)
        g=gcd(h,support_cache[rest]);stats['remainder_roots']+=1
        for m,r in ((o.minus,a),(o.plus,b)):
            if m is not None:result[m]=strip_support(r,g)
    return assoc,result
