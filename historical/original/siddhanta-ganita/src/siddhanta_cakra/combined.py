"""SC-12: instrumented combination of existing SC chart operations.
No new primality theorem. Masks, addresses and ranks are search-only;
SC11's independent verifier remains authoritative. This module does not
change SC01–11 or SG. Cold exclusion setup is reported separately.
"""
from collections import defaultdict
from functools import lru_cache
from math import gcd,prod,lcm
from dataclasses import dataclass,asdict
from .operations import (Entry,diagonal_hits,strip_support,pair_groups,
    shared_remainders,tree_strip,tile_coordinate,untile,index_entries,radial_layer)

@dataclass(frozen=True)
class ChartOptions:
    directions: bool=False
    opposition: bool=False
    exclusion: bool=False
    tiles: bool=False
    radial: bool=False
    lookahead: bool=False
    shared: bool=True
    cache: bool=True
    alternatives: bool=True
    neighbor: bool=True
    @classmethod
    def all(cls):
        return cls(directions=True,opposition=True,exclusion=True,tiles=True,radial=True,lookahead=True)

@lru_cache(maxsize=256)
def exclusion_product(D,ps):
    """Prime support allowed by a valid negative discriminant norm.
    Exceptions 2 and divisors of D are explicitly retained. Divisors of
    parent n-1 are restored by the caller. No assumption about n primality.
    """
    return prod(p for p in ps if p==2 or D%p==0 or pow(D%p,(p-1)//2,p)==1)

@lru_cache(maxsize=16)
def _product(ps):
    return prod(ps)

@lru_cache(maxsize=512)
def _intersection(ds,ps):
    if not ds:return _product(ps)
    mask=exclusion_product(ds[0],ps)
    for D in ds[1:]:mask=gcd(mask,exclusion_product(D,ps))
    return mask

def tiled_index(entries,stats):
    """Use both lossless SC04/05 indexes for actual entry retrieval.
    The grids do not add divisibility evidence. Verify round trips and keep
    all D associations; no arbitrary 81/100-entry truncation.
    """
    orders={m:i for i,m in enumerate(sorted({e.order for e in entries}))}
    ds={d:i for i,d in enumerate(sorted({e.D for e in entries}))}
    nine={};ten={}
    for e in entries:
        a,b=orders[e.order],ds[e.D]
        k=tile_coordinate(a,b,9);j=tile_coordinate(a,b,10)
        nine[k]=e;ten[j]=k
    restored=[]
    for j,k in sorted(ten.items()):
        e=nine[k]
        if untile(j,10)!=untile(k,9):raise ArithmeticError('tile address mismatch')
        restored.append(e)
    stats['tile_entries']+=len(restored)
    return index_entries(restored)

def chart_residuals(n,entries,ps,options,stats):
    """SC01/02/03/04/05 integrated small-factor preparation.
    Direct diagonal checks on primes <=31, exact intersection of valid norm
    supports over ALL remaining primes, paired products, shared remainder
    tree per equal support group, then exact factor separation. Any missing
    or invalid norm is conservative. Pair product is not a primality proof.
    """
    assoc=tiled_index(entries,stats) if options.tiles else index_entries(entries)
    orders=[m for _,m in assoc]
    P=_product(ps)
    if not any((options.directions,options.opposition,options.exclusion,not options.shared)):
        return assoc,tree_strip(orders,P)
    direct=tuple(p for p in ps if p<=31) if options.directions else ()
    rest=tuple(p for p in ps if p not in direct);support=_product(rest)
    rows=defaultdict(list)
    for e in entries:rows[e.order].append(e)
    reduced={m:m for m in orders};groups=defaultdict(list)
    # Horizontal centre fixed at each modulus; vertical trace positions
    # reuse the computed two-diagonal lookup on equal residue coordinates.
    # For each available opposite pair, the two diagonals are evaluated
    # together. For an unpaired order only the first relation is applied.
    directional_pairs=pair_groups(orders,n) if direct else ()
    for p in direct:
        hits={};a=(n+1)%p
        for group in directional_pairs:
            m=group[0];b=(n+1-m)%p
            key=(tile_coordinate(a,b,9),tile_coordinate(a,b,10)) if options.tiles else (a,b)
            if key not in hits:
                hits[key]=diagonal_hits(n,n+1-m,p);stats['diagonal_lookups']+=1
            first,second=hits[key]
            if first:reduced[m]=strip_support(reduced[m],p)
            if len(group)==2 and second:reduced[group[1]]=strip_support(reduced[group[1]],p)
    exception=gcd(n-1,support)
    node_masks={}
    for m in orders:
        mask=support
        if options.exclusion:
            valid=tuple(sorted({e.D for e in rows[m] if e.valid_norm()}))
            if valid not in node_masks:node_masks[valid]=lcm(_intersection(valid,rest),exception)
            mask=node_masks[valid];stats['mask_intersections']+=len(valid)
        groups[mask].append(m)
    result={}
    for mask,ms in groups.items():
        pairs=pair_groups(ms,n) if options.opposition else [(m,) for m in ms]
        stats['paired_orders']+=sum(len(g)==2 for g in pairs)
        moduli=[prod(reduced[m] for m in g) for g in pairs]
        rs=shared_remainders(mask,moduli) if options.shared else [mask%v for v in moduli]
        stats['remainder_roots']+=len(moduli)
        for group,r,modulus in zip(pairs,rs,moduli):
            g=gcd(r,modulus)
            for m in group:result[m]=strip_support(reduced[m],g)
    return assoc,result

# Search is a separate variant of the actual SC11 implementation. Its
# certificate class and verifier are imported unchanged. See sc12_search.
