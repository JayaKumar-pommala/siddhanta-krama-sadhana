"""SC-11 श्रेष्ठपथ: mixed modern proof certificates and chart-based scheduling.
Search heuristics are not proof. Independent exact verifier checks each node.
No change to SG23 or SC01–10. All proof paths may fail within explicit bounds.
"""
from dataclasses import dataclass
from functools import lru_cache
from math import gcd, prod, lcm, isqrt
from .operations import Entry,index_entries,tree_strip,strip_support
from ..prime_expanded_elliptic import (DISCRIMINANTS,CM1,expanded_orders,expanded_curves,elliptic_order_bound,elliptic_mul,_sqrt_assuming_prime,_probable)
from ..prime_classification import EXACT_LIMIT,is_prime_bounded,primes_through,mersenne_is_prime
from ..prime_proofs import _bound_proves
from ..prime_dual_certificates import jacobi,excluded_divisor_classes,quadratic_power,residue_classes
from ..prime_trace_certificates import PreparationBudget,bounded_rho,plus_order_trace

@dataclass(frozen=True)
class HybridCertificate:
    n:int
    kind:str
    data:tuple


def verify_hybrid(c):
    """Verify mixed proof trees with exact Python arithmetic, not search backend.
    Every child has smaller n. A bounded leaf uses the published MR bound.
    No curve-order estimate, score, or probable-prime pass is proof evidence.
    """
    def check(v):
        if not isinstance(v,HybridCertificate) or type(v.n) is not int or v.n<2 or not isinstance(v.data,tuple):return False
        n=v.n;d=v.data
        if v.kind=='bounded':return not d and n<EXACT_LIMIT and is_prime_bounded(n)
        if v.kind=='mersenne':
            if len(d)!=1 or type(d[0]) is not int or not 2<=d[0]<=10000:return False
            return n==(1<<d[0])-1 and mersenne_is_prime(d[0])
        if v.kind=='proth':
            if len(d)!=1 or type(d[0]) is not int or not 1<d[0]<n or n%2==0:return False
            k=n-1;b=(k&-k).bit_length()-1;k>>=b
            return b>=1 and k<(1<<b) and pow(d[0],(n-1)//2,n)==n-1
        if n<5 or gcd(n,6)!=1:return False
        def child(q,ch):
            return type(q) is int and 2<=q<n and isinstance(ch,HybridCertificate) and ch.n==q and check(ch)
        if v.kind=='elliptic':
            if len(d)!=6:return False
            A,B,x,y,q,ch=d
            if any(type(z) is not int for z in (A,B,x,y,q)) or not all(0<=z<n for z in (A,B,x,y)) or not elliptic_order_bound(n)<q<n:return False
            if gcd(4*A**3+27*B**2,n)!=1 or (y*y-x*x*x-A*x-B)%n or not child(q,ch):return False
            try:return elliptic_mul(q,(x,y),A,n) is None
            except ValueError:return False
        def rows(items,sign,D=0):
            if not isinstance(items,tuple):return None
            F=1;seen=set()
            for row in items:
                if not isinstance(row,tuple) or len(row)!=(4 if sign==-1 else 5):return None
                q,e,*w,ch=row
                if any(type(z) is not int for z in (q,e,*w)) or not 2<=q<n or q in seen or not 1<=e<=n.bit_length():return None
                F*=q**e;seen.add(q)
                if (n+sign)%F or not child(q,ch):return None
                if sign==-1:
                    a=w[0]
                    if not 1<a<n or pow(a,n-1,n)!=1 or gcd(pow(a,(n-1)//q,n)-1,n)!=1:return None
                else:
                    x,y=w
                    if not 0<=x<n or not 0<=y<n or (x*x-D*y*y)%n!=1:return None
                    if quadratic_power((x,y),n+1,D,n)!=(1,0):return None
                    a,b=quadratic_power((x,y),(n+1)//q,D,n)
                    if gcd(gcd(a-1,b),n)!=1:return None
            return F
        if v.kind=='minus':
            F=rows(d,-1)
            return F is not None and F>1 and _bound_proves(n,F)
        if v.kind=='dual':
            if len(d)!=4:return False
            D,minus,plus,cap=d
            if type(D) is not int or not 1<=D<n or gcd(2*D,n)!=1 or type(cap) is not int or not 0<=cap<=4096 or not plus:return False
            fm=rows(minus,-1);fp=rows(plus,1,D)
            return fm is not None and fp is not None and excluded_divisor_classes(n,fm,fp,cap)
        return False
    try:return check(c)
    except (ValueError,TypeError,OverflowError,RecursionError):return False


@lru_cache(maxsize=8)
def _support(limit):
    """Reusable exact prime-product tree; split only nonunit intersections."""
    ps=tuple(primes_through(limit));levels=[ps]
    while len(levels[-1])>1:
        row=levels[-1];levels.append(tuple(row[i]* (row[i+1] if i+1<len(row) else 1) for i in range(0,len(row),2)))
    return levels


def _small_factors(v,levels):
    hits=[]
    def split(i,j,g):
        if g==1:return
        if i==0:hits.append(levels[0][j]);return
        for k in (2*j,2*j+1):
            if k<len(levels[i-1]):split(i-1,k,gcd(g,levels[i-1][k]))
    split(len(levels)-1,0,gcd(v,levels[-1][0]));out=[]
    for p in hits:
        e=0
        while v%p==0:v//=p;e+=1
        out.append((p,e))
    return out,v


def hybrid_prime(n,*,trial_limit=100000,max_nodes=128,max_depth=40,point_limit=12,rho_evaluations=1000000,rho_per_order=100000,backend=None,exact_backend=None,neighbor=True,lookahead=False,native_search=False,discriminants=DISCRIMINANTS):
    """Return (status, certificate or None, metrics). Composite only on a failed
    exact bounded test or a failed necessary MR screen. Above bound a passing
    screen is never enough. Mixed child paths, cheap neighbor proof before CM,
    one-step lookahead, global rho cap. Cached local proof nodes are checked
    by independent affine/power arithmetic; the whole tree rechecked once.
    """
    if type(n) is not int or any(type(v) is not int or v<1 for v in (max_nodes,max_depth,point_limit,rho_per_order)) or type(trial_limit) is not int or trial_limit<2 or type(rho_evaluations) is not int or rho_evaluations<0:raise ValueError('invalid bounds')
    stats=dict(nodes=0,orders=0,distinct_orders=0,point_attempts=0,rho_evaluations=0,rho_gcd_calls=0,cache_hits=0,branches=0,backtracks=0,minus_nodes=0,dual_nodes=0,elliptic_nodes=0,lookahead_checks=0)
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
    levels=_support(trial_limit);P=levels[-1][0];budget=PreparationBudget(rho_evaluations);cache={};mul=backend.mul if backend else elliptic_mul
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
            return (not terminal,q,D not in CM1,abs(D),m,D)
        return sorted(set(cands),key=key)
    def prove(v,depth):
        if v<EXACT_LIMIT:return HybridCertificate(v,'bounded',()) if exact(v) else None
        if v in cache:stats['cache_hits']+=1;return cache[v]
        if depth>=max_depth or stats['nodes']>=max_nodes or not _probable(v):return None
        stats['nodes']+=1
        if neighbor:
            c=cheap(v)
            if c and verify_hybrid(c):
                stats[c.kind+'_nodes']+=1;cache[v]=c;return c
        bound=elliptic_order_bound(v)
        entries=[Entry(v,m,D) for D in discriminants for m in orders_fn(v,D)]
        stats['orders']+=len(entries);assoc=index_entries(entries);orders=[m for nn,m in assoc];stats['distinct_orders']+=len(orders)
        residual=tree_strip(orders,P);cand=[];pending=[]
        for m,q in residual.items():
            if bound<q<v and _probable(q):cand.extend((q,m,D) for D in assoc[v,m])
            elif q>bound:pending.append((q,m))
        failed=set()
        def attempt(cands):
            for q,m,D in rank(v,cands):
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
