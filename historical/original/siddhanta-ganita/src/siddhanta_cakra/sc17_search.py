"""SC-17 reverse chart search; exact verifier and proof algorithms unchanged."""
from functools import lru_cache
from itertools import islice
from math import gcd,prod,lcm,isqrt
from .dynamic import DynamicCurveSearch,dynamic_residuals
from .transform import TransformCurveSearch,neighbor_support
from .relations import RelationCurveSearch,PointRelations
from .reverse import reverse_candidates,order_multiples
from .combined import ChartOptions,chart_residuals
from .rotation import orbit_residuals,RotatingCurveSearch,factors_from_hit
from .operations import shared_remainders,index_entries,tree_strip
from .operations import Entry,radial_layer
from .hybrid import HybridCertificate,verify_hybrid,_support,_small_factors
from ..prime_expanded_elliptic import (DISCRIMINANTS,CM1,expanded_orders,expanded_curves,elliptic_order_bound,elliptic_mul,_sqrt_assuming_prime,_probable)
from ..prime_classification import EXACT_LIMIT,is_prime_bounded,mersenne_is_prime
from ..prime_proofs import _bound_proves
from ..prime_dual_certificates import jacobi,excluded_divisor_classes,quadratic_power
from ..prime_trace_certificates import PreparationBudget,bounded_rho,plus_order_trace

def reverse_prime(n,*,trial_limit=100000,max_nodes=128,max_depth=40,point_limit=12,rho_evaluations=1000000,rho_per_order=100000,backend=None,exact_backend=None,native_search=False,discriminants=DISCRIMINANTS,options=ChartOptions.all(),mode="dynamic",root_rotation=True,batch_lookahead=True,root_composition=False,first_ring=0,lazy_rank=False,dynamic_orientation=True,paired_neighbors=True,stage_size=0,audit_hits=False,feedback=False,transform=True,basis_compose=True,character=True,transpose_neighbors=False,cross_chart=True,family=True,point_reuse=True,reverse_mode="early",reverse_seed_neighbors=True):
    """Return (status, certificate or None, metrics). Composite only on a failed
    exact bounded test or a failed necessary MR screen. Above bound a passing
    screen is never enough. Mixed child paths, cheap neighbor proof before CM,
    one-step lookahead, global rho cap. SC14 defaults to hit-driven dynamic orbit preparation with radial ranking
    and lookahead. Optional audit explicitly checks hit diagonals and exclusions;
    staged feedback prefilters negative Jacobi symbols and reuses prior orders.
    SC12 and SC13 remain unchanged controls.
    Cached local proof nodes are checked
    by independent affine/power arithmetic; the whole tree rechecked once.
    """
    if type(n) is not int or any(type(v) is not int or v<1 for v in (max_nodes,max_depth,point_limit,rho_per_order)) or type(trial_limit) is not int or trial_limit<2 or type(rho_evaluations) is not int or rho_evaluations<0:raise ValueError('invalid bounds')
    if not isinstance(options,ChartOptions):raise TypeError('ChartOptions required')
    neighbor=options.neighbor;lookahead=options.lookahead
    stats=dict(feedback_exclusions=0,descent_original=0,descent_actual=0,neighbor_pairs=0,stage_new_orders=0,stage_reused_orders=0,orbits=0,root_support_calls=0,active_primes=0,kernel_masks=0,root_reuses=0,cm_root_requests=0,cm_kernel_calls=0,root_compositions=0,ring_attempts=0,ring_early_proofs=0,batch_known_calls=0,batch_known_values=0,tile_entries=0,diagonal_lookups=0,mask_intersections=0,paired_orders=0,remainder_roots=0,nodes=0,orders=0,distinct_orders=0,point_attempts=0,rho_evaluations=0,rho_gcd_calls=0,cache_hits=0,branches=0,backtracks=0,minus_nodes=0,dual_nodes=0,elliptic_nodes=0,lookahead_checks=0,lookahead_unique=0)
    stats.update(character_requests=0,character_basis_calls=0,character_root_exclusions=0,basis_compositions=0,basis_terms=0,basis_max_terms=0,descent_unique=0,neighbor_batch_roots=0,neighbor_batch_children=0,class_root_requests=0,class_kernel_calls=0,class_root_compositions=0,class_root_successes=0)
    stats.update(family_builds=0,family_propagations=0,family_orders=0,point_root_reuses=0,point_transports=0,curve_reuses=0)
    if reverse_mode not in ("off","early","all","targeted"):raise ValueError("invalid reverse mode")
    stats.update(reverse_seeds=0,reverse_multiples=0,reverse_rows=0,reverse_new_rows=0,reverse_successes=0,reverse_neighbor_seeds=0,reverse_forward_rows=0)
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
        ns=(RelationCurveSearch if family else TransformCurveSearch)(backend,stats,compose=basis_compose,character=character,cross_chart=cross_chart) if transform else (DynamicCurveSearch if dynamic_orientation else RotatingCurveSearch)(backend,stats,enabled=root_rotation,compose=root_composition);orders_fn=ns.orders;curves_fn=ns.curves;sqrt_fn=ns.sqrt
    else:orders_fn=expanded_orders;curves_fn=expanded_curves;sqrt_fn=_sqrt_assuming_prime
    levels=_support(trial_limit);P=levels[-1][0];ps=levels[0];budget=PreparationBudget(rho_evaluations);cache={};mul=backend.mul if backend else elliptic_mul
    known_cache={}
    def put_known(v,g):
        out,r=factors_from_hit(v,g,levels)
        if r>1 and r<EXACT_LIMIT and exact(r):out=out+((r,1),);r=1
        known_cache[v]=(out,r)
    def known(v):
        if v not in known_cache:put_known(v,gcd(v,P))
        return known_cache[v]
    def prepare_known(values):
        vs=sorted(set(values)-known_cache.keys())
        if not vs:return
        stats['batch_known_calls']+=1;stats['batch_known_values']+=len(vs)
        for v,r in zip(vs,shared_remainders(P,vs)):put_known(v,gcd(v,r))
    def prepare_pair(v):
        if v-1 not in known_cache and v+1 not in known_cache:
            g=gcd(P,(v-1)*(v+1));put_known(v-1,gcd(g,v-1));put_known(v+1,gcd(g,v+1));stats['neighbor_pairs']+=1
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
        if paired_neighbors:prepare_pair(v)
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
    terminal_cache={}
    def terminal(q):
        if q<EXACT_LIMIT:return True
        if not lookahead:return False
        stats['lookahead_checks']+=1
        if q not in terminal_cache:
            stats['lookahead_unique']+=1
            if paired_neighbors:prepare_pair(q)
            a,_=known(q-1);f=total(a)
            t=_bound_proves(q,f)
            if not t:
                b,_=known(q+1);t=lcm(f,total(b))>isqrt(q)
            terminal_cache[q]=t
        return terminal_cache[q]
    def rank(v,cands):
        def base_key(row):
            q,m,D=row
            return ((-radial_layer(v,q),D not in CM1,q,abs(D),m,D) if options.radial else (q,D not in CM1,abs(D),m,D))
        if lazy_rank:
            # Equivalent rank: scan the base-order once, yield terminal paths
            # as found; defer all nonterminal paths. If a proof succeeds, the
            # generator stops, without evaluating other lookahead conditions.
            deferred=[]
            for row in sorted(set(cands),key=base_key):
                if terminal(row[0]):yield row
                else:deferred.append(row)
            yield from deferred
        else:
            if lookahead and batch_lookahead:
                qs={q for q,m,D in cands if q>=EXACT_LIMIT}
                if transpose_neighbors:
                    for v,g in neighbor_support((q for q in qs if q-1 not in known_cache or q+1 not in known_cache),levels,stats).items():
                        if v not in known_cache:put_known(v,g)
                else:
                    prepare_known(q-1 for q in qs)
                    prepare_known(q+1 for q in qs if not _bound_proves(q,total(known(q-1)[0])))
            yield from sorted(set(cands),key=lambda row:(not terminal(row[0]),*base_key(row)))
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
        assoc={};residual={};seen_entries=set();probable_cache={}
        def build(ds):
            entries=[Entry(v,m,D) for D in ds for m in orders_fn(v,D)]
            stats['orders']+=len(entries)
            if mode=='dynamic':
                a=index_entries(entries)
                fresh=[e for e in entries if e.order not in residual]
                stats['stage_new_orders']+=len({e.order for e in fresh});stats['stage_reused_orders']+=len({e.order for e in entries if e.order in residual})
                _,r=dynamic_residuals(v,fresh,levels,stats,audit=audit_hits)
            else:a,r=(chart_residuals(v,entries,ps,options,stats) if mode=="sc12" else (index_entries(entries),tree_strip([e.order for e in entries],P)) if mode=="shared" else orbit_residuals(v,entries,levels,stats,mode))
            stats['distinct_orders']+=sum(key not in assoc for key in a)
            for key,labels in a.items():assoc[key]=tuple(sorted(set(assoc.get(key,()))|set(labels)))
            residual.update(r)
        def candidates():
            cand=[];pending=[]
            for m,q in sorted(residual.items()):
                if bound<q<v:
                    if q not in probable_cache:probable_cache[q]=_probable(q)
                    if probable_cache[q]:cand.extend((q,m,D) for D in assoc[v,m]);continue
                if q>bound:pending.append((q,m))
            return cand,pending
        failed=set();attempted=set();exhausted=set();points=PointRelations(stats)
        def attempt(cands):
            ranked=rank(v,cands)
            for q,m,D in (ranked if options.alternatives else islice(ranked,1)):
                if q in failed or (q,m,D) in attempted:continue
                attempted.add((q,m,D))
                stats['branches']+=1; k=m//q;child_failed=False
                for A,B in curves_fn(v,D):
                    key=(q,m,A,B)
                    if point_reuse and key in exhausted:stats['curve_reuses']+=1;continue
                    if gcd(4*A**3+27*B**2,v)!=1:continue
                    for x in range(1,min(v,point_limit+1)):
                        stats['point_attempts']+=1;y=points.point(v,A,B,x,sqrt_fn) if point_reuse else sqrt_fn(x**3+A*x+B,v)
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
                    if point_reuse:exhausted.add(key)
                stats['backtracks']+=1
            return None
        # Reverse intersection: a seed q above the same strict bound yields
        # at most four Hasse-compatible multiples. No order is trusted.
        reverse_seen={}
        def reverse_rows(seeds,forward=()):
            result=set(forward)
            for q in sorted(set(seeds)):
                if q in reverse_seen:
                    result.update(reverse_seen[q]);continue
                if not bound<q<v:continue
                if q not in probable_cache:probable_cache[q]=_probable(q)
                if not probable_cache[q]:continue
                stats['reverse_seeds']+=1
                stats['reverse_multiples']+=len(order_multiples(v,q))
                rows=reverse_candidates(v,q,discriminants)
                reverse_seen[q]=rows
                stats['reverse_rows']+=len(rows)
                stats['reverse_new_rows']+=sum(D not in assoc.get((v,m),()) for _,m,D in rows)
                result.update(rows)
            return result
        if reverse_mode in ("early","all") and reverse_seed_neighbors and neighbor:
            seeds=[known(v-1)[1],known(v+1)[1]]
            stats['reverse_neighbor_seeds']+=sum(bound<q<v and _probable(q) for q in set(seeds))
            c=attempt(reverse_rows(seeds))
            if c:stats['reverse_successes']+=1;return c
        # Rotate through a first ring; only exact bounded leaves may terminate
        # the early stage. Otherwise open the remaining chart without discarding
        # labels, and rank the union under the same configured search budget.
        if stage_size>0:
            # Reversible search orientation: rotate discriminant blocks using
            # the parent residue. Incremental entries retain all associations;
            # exact bounded leaves can terminate before the full chart opens.
            ds=tuple(discriminants)
            if feedback:
                # Negative Jacobi symbol rules out a modular square root.
                # Keep zero-symbol cases: small factors or singular parameters
                # are handled by the original verified generator.
                signs=ns.signs(v,ds) if native_search and transform and character else {D:jacobi(-(-D//4 if D%4==0 else -D),v) for D in ds}
                stats['feedback_exclusions']+=sum(s==-1 for s in signs.values())
                ds=tuple(D for D in ds if signs[D]!=-1)
            blocks=[ds[i:i+stage_size] for i in range(0,len(ds),stage_size)]
            if blocks:
                turn=v%len(blocks);blocks=blocks[turn:]+blocks[:turn]
            for block in blocks:
                stats['ring_attempts']+=1;build(block);early,_=candidates()
                r=reverse_rows((q for q,m,D in early if reverse_mode!="targeted" or q<EXACT_LIMIT),early) if reverse_mode in ("early","targeted") else early
                c=attempt([row for row in r if row[0]<EXACT_LIMIT])
                if c and reverse_mode in ("early","targeted"):stats["reverse_successes"]+=1
                if c:stats['ring_early_proofs']+=1;return c
        elif first_ring>0 and first_ring<len(discriminants):
            stats['ring_attempts']+=1;build(discriminants[:first_ring]);early,_=candidates()
            c=attempt([row for row in early if row[0]<EXACT_LIMIT])
            if c:stats['ring_early_proofs']+=1;return c
            build(discriminants[first_ring:])
        else:build(discriminants)
        cand,pending=candidates()
        if reverse_mode in ("early","all"):
            stats["reverse_forward_rows"]+=len(set(cand))
            cand=reverse_rows((q for q,m,D in cand),cand)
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
                if reverse_mode in ("early","all"):extra=reverse_rows((q for q,m,D in extra),extra)
                c=attempt(extra);extra=[]
                if c:return c
        if reverse_mode in ("early","all"):extra=reverse_rows((q for q,m,D in extra),extra)
        return attempt(extra)
    cert=prove(n,0);stats['rho_evaluations']=rho_evaluations-budget.remaining;stats['rho_gcd_calls']=budget.gcd_calls
    if cert and verify_hybrid(cert):return 'prime',cert,stats
    return 'inconclusive',None,stats
