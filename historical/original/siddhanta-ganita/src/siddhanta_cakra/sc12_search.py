"""SC-12 instrumented search variant of SC11; proof verifier unchanged."""
from functools import lru_cache
from math import gcd,prod,lcm,isqrt
from .combined import ChartOptions,chart_residuals
from .operations import Entry,radial_layer
from .hybrid import HybridCertificate,verify_hybrid,_support,_small_factors
from ..prime_expanded_elliptic import (DISCRIMINANTS,CM1,expanded_orders,expanded_curves,elliptic_order_bound,elliptic_mul,_sqrt_assuming_prime,_probable)
from ..prime_classification import EXACT_LIMIT,is_prime_bounded,mersenne_is_prime
from ..prime_proofs import _bound_proves
from ..prime_dual_certificates import jacobi,excluded_divisor_classes,quadratic_power
from ..prime_trace_certificates import PreparationBudget,bounded_rho,plus_order_trace

def combined_prime(n,*,trial_limit=100000,max_nodes=128,max_depth=40,point_limit=12,rho_evaluations=1000000,rho_per_order=100000,backend=None,exact_backend=None,native_search=False,discriminants=DISCRIMINANTS,options=ChartOptions()):
    """Return (status, certificate or None, metrics). Composite only on a failed
    exact bounded test or a failed necessary MR screen. Above bound a passing
    screen is never enough. Mixed child paths, cheap neighbor proof before CM,
    one-step lookahead, global rho cap. All chart switches are supplied by
    options; the default reproduces SC11’s chart policy. Cached local proof nodes are checked
    by independent affine/power arithmetic; the whole tree rechecked once.
    """
    if type(n) is not int or any(type(v) is not int or v<1 for v in (max_nodes,max_depth,point_limit,rho_per_order)) or type(trial_limit) is not int or trial_limit<2 or type(rho_evaluations) is not int or rho_evaluations<0:raise ValueError('invalid bounds')
    if not isinstance(options,ChartOptions):raise TypeError('ChartOptions required')
    neighbor=options.neighbor;lookahead=options.lookahead
    stats=dict(tile_entries=0,diagonal_lookups=0,mask_intersections=0,paired_orders=0,remainder_roots=0,nodes=0,orders=0,distinct_orders=0,point_attempts=0,rho_evaluations=0,rho_gcd_calls=0,cache_hits=0,branches=0,backtracks=0,minus_nodes=0,dual_nodes=0,elliptic_nodes=0,lookahead_checks=0)
    exact=exact_backend.modern_is_prime if exact_backend else is_prime_bounded
    if n<2:return 'neither',None,stats
    if n<EXACT_LIMIT:
        ok=exact(n);return ('prime' if ok else 'composite',HybridCertificate(n,'bounded',()) if ok else None,stats)
    # Exact specialized forms are modern profiles, dispatched before CM.
    p=n.bit_length()
    if p<=10000 and n==(1<<p)-1:
        ok=mersenne_is_prime(p)
        return ('prime' if ok else 'composite',HybridCertificate(n,'mersenne',(p,)) if ok else None,stats)
    if n%2 and n>2:
        k=n-1;b=(k&-k).bit_length()-1;k>>=b
        if k<(1<<b):
            for a in range(2,65):
                if jacobi(a,n)==-1:
                    if pow(a,(n-1)//2,n)==n-1:return 'prime',HybridCertificate(n,'proth',(a,)),stats
                    return 'composite',None,stats
    if not _probable(n):return 'composite',None,stats
    if native_search and backend is None:raise ValueError('native search requires compiled backend')
    if native_search:
        from .native_search import NativeCurveSearch
        ns=NativeCurveSearch(backend);orders_fn=ns.orders;curves_fn=ns.curves;sqrt_fn=ns.sqrt
    else:orders_fn=expanded_orders;curves_fn=expanded_curves;sqrt_fn=_sqrt_assuming_prime
    levels=_support(trial_limit);P=levels[-1][0];ps=levels[0];budget=PreparationBudget(rho_evaluations);cache={};mul=backend.mul if backend else elliptic_mul
    @lru_cache(maxsize=512)
    def known(v):
        out,r=_small_factors(v,levels)
        if r>1 and r<EXACT_LIMIT and exact(r):out.append((r,1));r=1
        return tuple(out),r
    def total(rows):return prod(q**e for q,e in rows)
    def minus_proof(v,rows):
        result=[]
        for q,e in rows:
            for a in range(2,33):
                if pow(a,v-1,v)!=1:break
                if gcd(pow(a,(v-1)//q,v)-1,v)==1:
                    result.append((q,e,a,HybridCertificate(q,'bounded',())));break
            else:return None
            if len(result)<1 or result[-1][0]!=q:return None
        return HybridCertificate(v,'minus',tuple(result))
    def cheap(v):
        minus,r=known(v-1);fm=total(minus)
        if _bound_proves(v,fm):return minus_proof(v,minus)
        plus,s=known(v+1);fp=total(plus)
        if not plus or lcm(fm,fp)*128<isqrt(v) or not excluded_divisor_classes(v,fm,fp,64):return None
        mc=minus_proof(v,minus) if minus else HybridCertificate(v,'minus',())
        if mc is None:return None
        D=next((d for d in range(2,65) if jacobi(d,v)==-1),None)
        if D is None:return None
        rr=[]
        for q,e in plus:
            for t in range(1,65):
                den=(t*t-D)%v
                if gcd(den,v)!=1:continue
                inv=pow(den,-1,v);x=(t*t+D)*inv%v;y=2*t*inv%v
                if plus_order_trace(v,D,q,x,y):
                    # Original exact full-pair check remains authoritative.
                    if quadratic_power((x,y),v+1,D,v)==(1,0):rr.append((q,e,x,y,HybridCertificate(q,'bounded',())));break
            else:return None
        return HybridCertificate(v,'dual',(D,mc.data,tuple(rr),64))
    def rank(v,cands):
        def key(row):
            q,m,D=row
            terminal=q<EXACT_LIMIT
            if lookahead and not terminal:
                stats['lookahead_checks']+=1
                a,_=known(q-1);f=total(a)
                terminal=_bound_proves(q,f)
                if not terminal:
                    b,_=known(q+1);terminal=lcm(f,total(b))>isqrt(q)
            return ((not terminal,-radial_layer(v,q),D not in CM1,q,abs(D),m,D) if options.radial else (not terminal,q,D not in CM1,abs(D),m,D))
        return sorted(set(cands),key=key)
    def prove(v,depth):
        if v<EXACT_LIMIT:return HybridCertificate(v,'bounded',()) if exact(v) else None
        if options.cache and v in cache:stats['cache_hits']+=1;return cache[v]
        if depth>=max_depth or stats['nodes']>=max_nodes or not _probable(v):return None
        stats['nodes']+=1
        if neighbor:
            c=cheap(v)
            if c and verify_hybrid(c):
                stats[c.kind+'_nodes']+=1;cache[v]=c;return c
        bound=elliptic_order_bound(v)
        entries=[Entry(v,m,D) for D in discriminants for m in orders_fn(v,D)]
        stats['orders']+=len(entries);assoc,residual=chart_residuals(v,entries,ps,options,stats);stats['distinct_orders']+=len(assoc)
        cand=[];pending=[]
        for m,q in residual.items():
            if bound<q<v and _probable(q):cand.extend((q,m,D) for D in assoc[v,m])
            elif q>bound:pending.append((q,m))
        failed=set()
        def attempt(cands):
            ranked=rank(v,cands)
            for q,m,D in (ranked if options.alternatives else ranked[:1]):
                if q in failed:continue
                stats['branches']+=1; k=m//q;child_failed=False
                for A,B in curves_fn(v,D):
                    if gcd(4*A**3+27*B**2,v)!=1:continue
                    for x in range(1,min(v,point_limit+1)):
                        stats['point_attempts']+=1;y=sqrt_fn(x**3+A*x+B,v)
                        if y is None:continue
                        try:
                            pt=mul(k,(x,y),A,v)
                            if pt is None or mul(q,pt,A,v) is not None:continue
                            # Independent local point-order check before descending.
                            if elliptic_mul(q,pt,A,v) is not None:continue
                        except ValueError:continue
                        ch=prove(q,depth+1)
                        if ch is None:failed.add(q);child_failed=True;break
                        c=HybridCertificate(v,'elliptic',(A,B,*pt,q,ch));cache[v]=c;stats['elliptic_nodes']+=1;return c
                    if child_failed:break
                stats['backtracks']+=1
            return None
        c=attempt(cand)
        if c:return c
        if not options.alternatives and cand:return None
        # Try limited preparations in ascending remaining cofactor order.
        extra=[]
        for rem,m in sorted(set(pending)):
            avail=min(rho_per_order,budget.remaining)
            if avail<=0:break
            b=PreparationBudget(avail);f=bounded_rho(rem,b,batched=True)
            budget.remaining-=avail-b.remaining;budget.gcd_calls+=b.gcd_calls
            if f and 1<f<rem and rem%f==0:
                for q in (f,rem//f):
                    if bound<q<v and _probable(q):extra.extend((q,m,D) for D in assoc[v,m])
            if len(set(q for q,m,D in extra))>=3:
                c=attempt(extra);extra=[]
                if c:return c
        return attempt(extra)
    cert=prove(n,0);stats['rho_evaluations']=rho_evaluations-budget.remaining;stats['rho_gcd_calls']=budget.gcd_calls
    if cert and verify_hybrid(cert):return 'prime',cert,stats
    return 'inconclusive',None,stats
