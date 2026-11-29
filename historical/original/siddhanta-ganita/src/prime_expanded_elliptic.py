"""Cycle 23, MODERN profile: expanded class-number 1/2 CM search.

Projective arithmetic is a search accelerator only: the unchanged Cycle 22
unit-denominator affine verifier must independently accept every certificate.
Class polynomials from Bilu, Luca, Pizarro-Madariaga, arXiv:1410.1806v2,
Tables 1–2 (extracted table values independently recomputed; see audit). CM search is heuristic and bounded; no proof from search failure.
"""
import ctypes as C
from pathlib import Path
from math import gcd,isqrt
from .prime_elliptic_certificates import (CM_J, EllipticCertificate,
    verify_elliptic_certificate,elliptic_mul,elliptic_order_bound,
    _sqrt_assuming_prime,_probable,_curves,cm_candidate_orders)
from .prime_classification import EXACT_LIMIT,primes_through
from .prime_trace_certificates import PreparationBudget,bounded_rho

# (D, linear coefficient, constant), monic quadratic.
CM2 = ((-15,191025,-121287375),(-20,-1264000,-681472000),
(-24,-4834944,14670139392),(-32,-52250000,12167000000),
(-35,117964800,-134217728000),(-36,-153542016,-1790957481984),
(-40,-425692800,9103145472000),(-48,-2835810000,6549518250000),
(-51,5541101568,6262062317568),(-52,-6896880000,-567663552000000),
(-60,-37018076625,153173312762625),(-64,-82226316240,-7367066619912),
(-72,-377674768000,232381513792000000),(-75,654403829760,5209253090426880),
(-88,-6294842640000,15798135578688000000),(-91,10359073013760,-3845689020776448),
(-99,37616060956672,-56171326053810176),(-100,-44031499226496,-292143758886942437376),
(-112,-274917323970000,1337635747140890625),(-115,427864611225600,130231327260672000),
(-123,1354146840576000,148809594175488000000),(-147,34848505552896000,11356800389480448000000),
(-148,-39660183801072000,-7898242515936467904000000),(-187,4545336381788160000,-3845689020776448000000),
(-232,-604729957849891344000,14871070713157137145512000000000),
(-235,823177419449425920000,11946621170462723407872000),
(-267,19683091854079488000000,531429662672621376897024000000),
(-403,2452811389229331391979520000,-108844203402491055833088000000),
(-427,15611455512523783919812608000,155041756222618916546936832000000))
CM1=dict(CM_J+((-12,54000),(-16,287496),(-27,-12288000),(-28,16581375)))
CM2_MAP={d:(a,b) for d,a,b in CM2}
DISCRIMINANTS=tuple(dict.fromkeys([d for d,j in CM_J]+list(CM1)+list(CM2_MAP)))

class ProjectiveBackend:
    """Optional C/GMP point multiplier, valid over prime fields for search.

    Not a certificate verifier. Composite moduli may cause exceptional
    branches or normalization failure. Do not infer primality from output.
    """
    def __init__(self,path=None):
        self.lib=C.CDLL(str(path or Path(__file__).resolve().parents[1]/'native/libsgprime.so'))
        self.f=self.lib.sg_ec_mul_projective
        self.f.argtypes=[C.c_char_p]*5+[C.c_void_p,C.c_void_p,C.c_size_t]
        self.f.restype=C.c_int
        self.affine=self.lib.sg_ec_mul_affine_control
        self.affine.argtypes=self.f.argtypes;self.affine.restype=C.c_int
    def mul(self,k,P,A,n):
        return self._mul(self.f,k,P,A,n)
    def affine_mul(self,k,P,A,n):
        """Same GMP arithmetic affine benchmark control, not proof API."""
        return self._mul(self.affine,k,P,A,n)
    def _mul(self,fn,k,P,A,n):
        if type(k) is not int or k<0 or type(n) is not int or n<5:raise ValueError('invalid scalar or modulus')
        if P is None:return None
        cap=len(str(n))+4;x,y=P;u=C.create_string_buffer(cap);v=C.create_string_buffer(cap)
        rc=fn(*(str(i).encode() for i in (k,x,y,A,n)),u,v,cap)
        if rc==0:return None
        if rc!=1:raise ValueError('projective normalization failed')
        return int(u.value),int(v.value)


def expanded_orders(n,D):
    """Proposed CM orders from a norm equation, not a trusted curve order."""
    if D in dict(CM_J):return cm_candidate_orders(n,D)
    if n<5 or n%2==0 or D not in DISCRIMINANTS:return ()
    d=-D//4 if D%4==0 else -D
    z=_sqrt_assuming_prime(-d,n)
    if z is None:return ()
    traces=set()
    for target in ((n,) if D%4==0 else (n,4*n)):
        roots={z,n-z}
        if target==4*n:roots={r+k*n for r in roots for k in range(4) if (r+k*n)%2}
        for r in roots:
            a,b=target,r
            while b and b*b>target:a,b=b,a%b
            if not b:continue
            v2,rem=divmod(target-b*b,d)
            if rem:continue
            v=isqrt(v2)
            if v*v!=v2:continue
            t=b if target==4*n else 2*b
            traces.update((t,-t))
    return tuple(sorted(n+1-t for t in traces if n+1-t>0))


def cm_j_roots(n,D):
    """Linear and quadratic class polynomial roots, explicitly checked."""
    if D in CM1:return (CM1[D]%n,)
    if D not in CM2_MAP:return ()
    a,b=CM2_MAP[D];s=_sqrt_assuming_prime(a*a-4*b,n)
    if s is None:return ()
    roots={(-a+s)*((n+1)//2)%n,(-a-s)*((n+1)//2)%n}
    return tuple(sorted(j for j in roots if (j*j+a*j+b)%n==0))


def expanded_curves(n,D):
    """Generate candidate curves and twists; actual point orders checked later."""
    if D in dict(CM_J):yield from _curves(n,D);return
    for j in cm_j_roots(n,D):
        if gcd(1728-j,n)!=1 or j==0:continue
        k=j*pow(1728-j,-1,n)%n;A,B=3*k%n,2*k%n
        yield A,B
        d=next((x for x in range(2,128) if pow(x,(n-1)//2,n)==n-1),None)
        if d is not None:yield A*d*d%n,B*d**3%n


def expanded_cm_certificate(n,*,trial_limit=10000,max_nodes=128,max_depth=40,point_limit=12,backend=None,discriminants=DISCRIMINANTS,rho_evaluations=0,rho_per_order=100000):
    """Bounded expanded CM search. Same trusted affine verification as Cycle 22.

    Optional projective GMP arithmetic only changes generation. No claim
    of complete CM search or production fastECPP performance.
    """
    if any(type(v) is not int for v in (n,trial_limit,max_nodes,max_depth,point_limit,rho_evaluations,rho_per_order)) or n<2 or rho_evaluations<0 or rho_per_order<1 or trial_limit<2 or min(max_nodes,max_depth,point_limit)<1:raise ValueError('invalid request')
    if any(d not in DISCRIMINANTS for d in discriminants):raise ValueError('unknown discriminant')
    bases=tuple(primes_through(trial_limit));cache={};mul=backend.mul if backend else elliptic_mul
    stats=dict(nodes=0,orders=0,trial_divisions=0,point_attempts=0,rho_evaluations=0,rho_gcd_calls=0)
    def prove(v,depth):
        if v in cache:return cache[v]
        if depth>=max_depth or stats['nodes']>=max_nodes or not _probable(v):return None
        stats['nodes']+=1;bound=elliptic_order_bound(v);candidates=[];pending=[]
        for D in discriminants:
            for m in expanded_orders(v,D):
                stats['orders']+=1;q=m
                for p in bases:
                    stats['trial_divisions']+=1
                    if p*p>q:break
                    while q%p==0:q//=p
                    if q<=bound:break
                if bound<q<v and _probable(q):candidates.append((q,m,D))
                elif q>bound:pending.append((q,m,D))
        # Bounded additional factor preparation only when trial stripping did
        # not yield a prime-order candidate. All rho steps share a global cap.
        if not candidates and rho_evaluations:
            for rem,m,D in sorted(set(pending)):
                avail=min(rho_per_order,rho_evaluations-stats['rho_evaluations'])
                if avail<=0:break
                budget=PreparationBudget(avail);f=bounded_rho(rem,budget,batched=True)
                stats['rho_evaluations']+=avail-budget.remaining;stats['rho_gcd_calls']+=budget.gcd_calls
                if f and 1<f<rem and rem%f==0:
                    for q in (f,rem//f):
                        if bound<q<v and _probable(q):candidates.append((q,m,D))
                if len(candidates)>=3:break
        for q,m,D in sorted(set(candidates)):
            k=m//q
            for A,B in expanded_curves(v,D):
                if gcd(4*A**3+27*B**2,v)!=1:continue
                for x in range(1,min(v,point_limit+1)):
                    stats['point_attempts']+=1;y=_sqrt_assuming_prime(x**3+A*x+B,v)
                    if y is None:continue
                    try:
                        P=mul(k,(x,y),A,v)
                        if P is None or mul(q,P,A,v) is not None:continue
                    except ValueError:continue
                    child=None if q<EXACT_LIMIT else prove(q,depth+1)
                    if q>=EXACT_LIMIT and child is None:break
                    c=EllipticCertificate(v,A,B,*P,q,child)
                    if verify_elliptic_certificate(c):cache[v]=c;return c
                    break
                if q>=EXACT_LIMIT and q in cache and cache[q] is None:break
        cache[v]=None;return None
    return (prove(n,0) if n>=EXACT_LIMIT else None),stats
