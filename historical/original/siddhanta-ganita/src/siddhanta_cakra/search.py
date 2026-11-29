"""SC-06–09: bounded chart-based proof search, using SG23 unchanged verifier.
No certificate from a chart pattern alone; failure is inconclusive.
"""
from math import gcd,prod
from .operations import Entry,index_entries,tree_strip,pair_groups,grouped_strip,rank_candidates
from ..prime_expanded_elliptic import (DISCRIMINANTS,expanded_orders,expanded_curves,elliptic_order_bound,elliptic_mul,EllipticCertificate,verify_elliptic_certificate,_sqrt_assuming_prime,_probable)
from ..prime_classification import EXACT_LIMIT,primes_through
from ..prime_trace_certificates import PreparationBudget,bounded_rho

def chart_certificate(n,*,trial_limit=100000,max_nodes=128,max_depth=40,point_limit=12,backend=None,discriminants=DISCRIMINANTS,rho_evaluations=1000000,rho_per_order=100000,preparation='tree',rank='smallest',retry_pending=False):
    """Return (certificate or None, metrics). Only verified successes memoized.
    Rho and node caps shared recursively. Small exact leaf n is outside
    this certificate generator, as in SG23. Search not a complete primality test.
    All curve associations retained. Independent affine verification required.
    """
    if type(n) is not int or n<2 or any(type(i) is not int or i<1 for i in (max_nodes,max_depth,point_limit,rho_per_order)) or type(trial_limit) is not int or trial_limit<2 or type(rho_evaluations) is not int or rho_evaluations<0:raise ValueError('invalid bounds')
    if any(d not in DISCRIMINANTS for d in discriminants):raise ValueError('unknown discriminant')
    if preparation not in ('tree','paired'):raise ValueError('unknown preparation')
    ps=tuple(primes_through(trial_limit));P=prod(ps);blocks=[prod(ps[i:i+128]) for i in range(0,len(ps),128)]
    successes={};mul=backend.mul if backend else elliptic_mul
    stats=dict(nodes=0,orders=0,distinct_orders=0,point_attempts=0,rho_evaluations=0,rho_gcd_calls=0,cache_hits=0,branches=0,backtracks=0,prepared_children=0)
    def prove(v,depth):
        if v in successes:stats['cache_hits']+=1;return successes[v]
        if depth>=max_depth or stats['nodes']>=max_nodes or not _probable(v):return None
        stats['nodes']+=1;bound=elliptic_order_bound(v)
        entries=[Entry(v,m,D) for D in discriminants for m in expanded_orders(v,D)]
        stats['orders']+=len(entries);assoc=index_entries(entries)
        orders=[m for nn,m in assoc];stats['distinct_orders']+=len(orders)
        residual=tree_strip(orders,P) if preparation=='tree' else grouped_strip(pair_groups(orders,v),blocks)
        candidates=[];pending=[]
        for m,q in residual.items():
            if bound<q<v and _probable(q):candidates.extend((q,m,D) for D in assoc[v,m])
            elif q>bound:pending.append((q,m))
        def try_candidates(candidates):
            stats['prepared_children']+=len(set(q for q,m,D in candidates))
            for q,m,D in rank_candidates(v,candidates,rank):
                stats['branches']+=1;k=m//q;child_failed=False
                for A,B in expanded_curves(v,D):
                    if gcd(4*A**3+27*B**2,v)!=1:continue
                    for x in range(1,min(v,point_limit+1)):
                        stats['point_attempts']+=1;y=_sqrt_assuming_prime(x**3+A*x+B,v)
                        if y is None:continue
                        try:
                            pt=mul(k,(x,y),A,v)
                            if pt is None or mul(q,pt,A,v) is not None:continue
                        except ValueError:continue
                        child=None if q<EXACT_LIMIT else prove(q,depth+1)
                        if q>=EXACT_LIMIT and child is None:child_failed=True;break
                        c=EllipticCertificate(v,A,B,*pt,q,child)
                        if verify_elliptic_certificate(c):successes[v]=c;return c
                    if child_failed:break
                stats['backtracks']+=1
            return None
        result=try_candidates(candidates)
        if result:return result
        # SC-07: optional retry of other preparations after initial paths fail.
        # Deduplicate pending orders and share global rho cap.
        if not candidates or retry_pending:
            extra=[]
            for rem,m in sorted(set(pending)):
                avail=min(rho_per_order,rho_evaluations-stats['rho_evaluations'])
                if avail<=0:break
                budget=PreparationBudget(avail);f=bounded_rho(rem,budget,batched=True)
                stats['rho_evaluations']+=avail-budget.remaining;stats['rho_gcd_calls']+=budget.gcd_calls
                if f and 1<f<rem and rem%f==0:
                    for q in (f,rem//f):
                        if bound<q<v and _probable(q):extra.extend((q,m,D) for D in assoc[v,m])
                if len(set(q for q,m,D in extra))>=3:break
            return try_candidates(extra)
        return None
    return (prove(n,0) if n>=EXACT_LIMIT else None),stats
