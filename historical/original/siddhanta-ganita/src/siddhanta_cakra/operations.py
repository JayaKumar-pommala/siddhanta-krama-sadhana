"""Exact chart relationships. No geometrical position alone proves primality."""
from collections import defaultdict
from functools import lru_cache
from math import gcd, isqrt, prod
from dataclasses import dataclass

@dataclass(frozen=True, order=True)
class Entry:
    n: int
    order: int
    D: int
    @property
    def trace(self): return self.n+1-self.order
    def valid_norm(self):
        if self.D>=0:return False
        q,r=divmod(4*self.n-self.trace**2,-self.D)
        return r==0 and q>=0 and isqrt(q)**2==q

def diagonal_hits(n,t,p):
    """SC-01: two modular diagonals, including wraparound."""
    if p<2: raise ValueError('modulus >=2 required')
    return t%p==(n+1)%p,t%p==(-n-1)%p

def strip_support(m,support):
    """Remove all prime powers supported by a positive product."""
    if min(m,support)<1:raise ValueError('positive integer inputs required')
    g=gcd(m,support)
    while g>1:
        m//=g;g=gcd(m,g)
    return m

def pair_groups(orders,n):
    """Preserve unpaired orders; never fabricate a missing candidate."""
    remaining=set(orders);out=[]
    while remaining:
        m=min(remaining);remaining.remove(m);opp=2*(n+1)-m
        group=(m,opp) if opp in remaining else (m,)
        if len(group)==2:remaining.remove(opp)
        out.append(group)
    return out

def grouped_strip(groups,blocks):
    """SC-01/03: shared support for any positive order group, then separate."""
    out={}
    for group in groups:
        vals=list(group)
        for P in blocks:
            s=gcd(prod(vals),P)
            if s>1:vals=[strip_support(m,s) for m in vals]
        out.update(zip(group,vals))
    return out

@lru_cache(maxsize=512)
def permitted_primes(D,primes):
    """SC-02: D nonresidue exclusion, exceptions retained separately."""
    return frozenset(p for p in primes if p==2 or D%p==0 or pow(D%p,(p-1)//2,p)==1)

def intersection_support(entries,primes,exception):
    """SC-02: intersect only individually checked norm relations for same order.
    exception is support of gcd(n-1, product(primes)); caller computes it.
    Empty/invalid norms supply no constraint. All primes are assumed certified.
    """
    entries=tuple(entries)
    if not entries:return prod(primes)
    if len({(e.n,e.order) for e in entries})!=1:raise ValueError('mixed order keys')
    valid=[e for e in entries if e.valid_norm()]
    allowed=set(primes)
    for e in valid:allowed.intersection_update(permitted_primes(e.D,primes))
    return prod(allowed)*exception

def shared_remainders(P,moduli):
    """SC-03: product/remainder tree, no inversion; works for noncoprime moduli."""
    if any(m<1 for m in moduli):raise ValueError('positive moduli')
    if not moduli:return []
    levels=[list(moduli)]
    while len(levels[-1])>1:
        row=levels[-1];levels.append([row[i]*(row[i+1] if i+1<len(row) else 1) for i in range(0,len(row),2)])
    r=[P%levels[-1][0]]
    for row in reversed(levels[:-1]):r=[r[i//2]%m for i,m in enumerate(row)]
    return r

def tree_strip(orders,P):
    """SC-03/09: exact stripping using shared primorial reduction."""
    orders=sorted(set(orders))
    return {m:strip_support(m,r) if r else strip_support(m,m) for m,r in zip(orders,shared_remainders(P,orders))}

def tile_coordinate(a,b,side):
    """SC-04/05: lossless tile address; no forced 81/100-cell truncation."""
    if min(a,b)<0 or side<1:raise ValueError('invalid chart coordinate')
    return (a//side,b//side,a%side,b%side)

def untile(address,side):
    i,j,r,c=address
    if min(i,j,r,c)<0 or not(0<=r<side and 0<=c<side):raise ValueError('invalid tile address')
    return i*side+r,j*side+c

def index_entries(entries):
    """SC-05: preserve every D association while deduplicating order preparation."""
    rows=defaultdict(set)
    for e in entries:rows[e.n,e.order].add(e.D)
    return {k:tuple(sorted(v)) for k,v in sorted(rows.items())}

def radial_layer(n,q):
    """SC-08: bit-length reduction (heuristic, not proof)."""
    if not 1<q<n:raise ValueError('child must be smaller')
    return n.bit_length()-q.bit_length()

def rank_candidates(n,candidates,policy='smallest'):
    """SC-07/08: deterministic alternative paths; retain all constructions.
    Inputs are (child q, order m, discriminant D). Weighted rank is heuristic.
    """
    c=set(candidates)
    if policy=='smallest':return sorted(c)
    if policy!='radial':raise ValueError('unknown rank')
    # Prefer larger bit gain, then class-number-one curve constructions,
    # then smaller child. This is a deliberately simple research heuristic.
    from ..prime_expanded_elliptic import CM1
    return sorted(c,key=lambda v:(-radial_layer(n,v[0]),v[2] not in CM1,v[0],abs(v[2]),v[1],v[2]))
