"""Cycle 22: restricted class-number-one CM elliptic primality certificates.

Modern profile: Goldwasser–Kilian proof condition, Atkin–Morain style
candidate orders, nine fixed class-number-one j-invariants. Not a full
ECPP implementation; search may exhaust without proving a prime.
Generation assumes a prime for candidate construction only. Verification
uses exact integer arithmetic, unit-denominator elliptic operations and a
recursively proved prime point order, never a presumed curve order.
"""
from dataclasses import dataclass
from math import gcd, isqrt
from .prime_classification import BASE13, EXACT_LIMIT, _screen, is_prime_bounded, primes_through

# Fundamental imaginary quadratic discriminants of class number one.
CM_J = ((-3,0),(-4,1728),(-7,-3375),(-8,8000),(-11,-32768),
        (-19,-884736),(-43,-884736000),(-67,-147197952000),(-163,-262537412640768000))

@dataclass(frozen=True)
class EllipticCertificate:
    """An affine point of prime order q on y²=x³+A*x+B modulo n.

    q<n, q exceeds the Hasse bound for any prime divisor <=sqrt(n),
    child proves q if outside the deterministic leaf bound. None is infinity
    in arithmetic only; this record always stores a finite point.
    """
    n:int
    A:int
    B:int
    x:int
    y:int
    q:int
    child:object=None


def elliptic_add(P,Q,A,n):
    """Affine addition with invertible denominator; None denotes infinity.

    Nonunit denominators raise ValueError instead of assuming a field.
    Callers must supply points of the same nonsingular short Weierstrass curve.
    Every successful operation commutes with reduction modulo each prime p|n.
    """
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u:
        if (y+v)%n==0:return None
        if y!=v:raise ValueError('ambiguous equal x coordinates')
        den=2*y;num=3*x*x+A
    else:den=u-x;num=v-y
    if gcd(den,n)!=1:raise ValueError('nonunit denominator')
    slope=num*pow(den,-1,n)%n
    w=(slope*slope-x-u)%n
    return w,(slope*(x-w)-y)%n


def elliptic_mul(k,P,A,n):
    """Binary point multiplication; preserves unit-denominator guard."""
    if type(k) is not int or k<0 or n<5:raise ValueError('invalid scalar/modulus')
    R=None
    for bit in bin(k)[2:]:
        R=elliptic_add(R,R,A,n)
        if bit=='1':R=elliptic_add(R,P,A,n)
    return R


def elliptic_order_bound(n):
    """Conservative integer upper bound on (n^(1/4)+1)^2, no floats."""
    t=isqrt(isqrt(n))
    if t**4<n:t+=1
    return (t+1)**2


def verify_elliptic_certificate(c):
    """Exact certificate verifier, independent of CM/order search.

    Affine finite point stays finite modulo every divisor. If qP=O with
    certified prime q above the bound, every prime divisor p of n has
    curve group order >=q. Hasse excludes p<=sqrt(n), so n is prime.
    Nonunit denominator, malformed record or unsupported child rejects.
    """
    if not isinstance(c,EllipticCertificate):return False
    n,A,B,x,y,q=c.n,c.A,c.B,c.x,c.y,c.q
    if any(type(v) is not int for v in (n,A,B,x,y,q)) or n<5 or gcd(n,6)!=1:return False
    if not all(0<=v<n for v in (A,B,x,y)) or not elliptic_order_bound(n)<q<n:return False
    if gcd(4*A**3+27*B**2,n)!=1 or (y*y-x*x*x-A*x-B)%n:return False
    if q<EXACT_LIMIT:
        if c.child is not None or not is_prime_bounded(q):return False
    elif not isinstance(c.child,EllipticCertificate) or c.child.n!=q or not verify_elliptic_certificate(c.child):return False
    try:return elliptic_mul(q,(x,y),A,n) is None
    except ValueError:return False


def _sqrt_assuming_prime(a,n):
    """Bounded Tonelli-Shanks candidate search; verify the square explicitly.

    This is not a primality test. On an odd composite it may return None;
    a returned root is checked by multiplication.
    """
    a%=n
    if a==0:return 0
    if pow(a,(n-1)//2,n)!=1:return None
    if n%4==3:
        r=pow(a,(n+1)//4,n);return r if r*r%n==a else None
    q=n-1;s=0
    while q%2==0:q//=2;s+=1
    z=next((z for z in range(2,min(n,128)) if pow(z,(n-1)//2,n)==n-1),None)
    if z is None:return None
    c=pow(z,q,n);r=pow(a,(q+1)//2,n);t=pow(a,q,n);m=s
    while t!=1:
        i=1;u=t*t%n
        while i<m and u!=1:u=u*u%n;i+=1
        if i>=m:return None
        b=pow(c,1<<(m-i-1),n);r=r*b%n;c=b*b%n;t=t*c%n;m=i
    return r if r*r%n==a else None


def cm_candidate_orders(n,D):
    """Candidate orders under primality assumption from norm equations.

    For D=-4,-8 solve a²+|D|/4*b²=n; odd D solve t²+|D|v²=4n.
    Cornacchia Euclidean reduction; check each integer representation.
    D=-3 and -4 include the extra unit twists. No order is trusted by verifier.
    """
    if n<5 or n%2==0 or D not in dict(CM_J):return ()
    d=-D//4 if D in (-4,-8) else -D
    z=_sqrt_assuming_prime(-d,n)
    if z is None:return ()
    reps=set()
    # For odd D also try x²+d*y²=n, then scale by two.
    for target in ((n,) if D in (-4,-8) else (n,4*n)):
        roots={z,n-z}
        if target==4*n:
            roots={r+k*n for r in roots for k in range(4) if (r+k*n)**2%4==1}
        for r in roots:
            if not 0<r<target:continue
            a,b=target,r
            while b and b*b>target:a,b=b,a%b
            if not b:continue
            v2,rem=divmod(target-b*b,d)
            if rem:continue
            v=isqrt(v2)
            if v*v!=v2:continue
            if D in (-4,-8):reps.add((2*b,v))
            elif target==n:reps.add((2*b,2*v))
            else:reps.add((b,v))
    traces=set()
    for t,v in reps:
        traces.update((t,-t))
        if D==-4:traces.update((2*v,-2*v))
        if D==-3:
            for u in (t+3*v,t-3*v):
                if u%2==0:traces.update((u//2,-u//2))
    return tuple(sorted(n+1-t for t in traces if n+1-t>0))


def _probable(n):
    if n<EXACT_LIMIT:return is_prime_bounded(n)
    return all(n%p for p in BASE13) and _screen(n,BASE13)


def _curves(n,D):
    j=dict(CM_J)[D]%n
    if D==-3:
        for b in range(1,25):yield 0,b%n
    elif D==-4:
        for a in range(1,17):yield a%n,0
    elif gcd(1728-j,n)==1:
        k=j*pow(1728-j,-1,n)%n
        A,B=3*k%n,2*k%n
        yield A,B
        d=next((x for x in range(2,128) if pow(x,(n-1)//2,n)==n-1),None)
        if d is not None:yield A*d*d%n,B*d**3%n


def cm_prime_certificate(n,*,trial_limit=10000,max_nodes=128,max_depth=40,point_limit=12):
    """Restricted CM search with trial division only for candidate orders.

    Return (certificate, counters), or (None, counters) on failed/exhausted
    search. For each norm equation try candidate orders, strip small primes,
    and use the remaining probable prime q only if recursively proved. No
    factoring of n±1 required; no full CM polynomial database, no rho or ECM.
    Bounded search is not a universal decision procedure. For n within the
    published leaf bound this interface returns None (use bounded classifier).
    """
    if any(type(v) is not int for v in (n,trial_limit,max_nodes,max_depth,point_limit)) or n<2 or trial_limit<2 or min(max_nodes,max_depth,point_limit)<1:raise ValueError('invalid request')
    bases=tuple(primes_through(trial_limit));cache={}
    stats=dict(nodes=0,orders=0,trial_divisions=0,point_attempts=0)
    def prove(v,depth):
        if v in cache:return cache[v]
        if depth>=max_depth or stats['nodes']>=max_nodes or not _probable(v):return None
        stats['nodes']+=1;bound=elliptic_order_bound(v);candidates=[]
        for D,_ in CM_J:
            for m in cm_candidate_orders(v,D):
                stats['orders']+=1;q=m
                for p in bases:
                    stats['trial_divisions']+=1
                    if p*p>q:break
                    while q%p==0:q//=p
                    if q<=bound:break
                if bound<q<v and _probable(q):candidates.append((q,m,D))
        # Prefer the greatest size reduction. Verify parent point before child.
        for q,m,D in sorted(set(candidates)):
            k=m//q
            for A,B in _curves(v,D):
                if gcd(4*A**3+27*B**2,v)!=1:continue
                for x in range(1,min(v,point_limit+1)):
                    stats['point_attempts']+=1;y=_sqrt_assuming_prime(x**3+A*x+B,v)
                    if y is None:continue
                    try:
                        P=elliptic_mul(k,(x,y),A,v)
                        if P is None or elliptic_mul(q,P,A,v) is not None:continue
                    except ValueError:continue
                    child=None if q<EXACT_LIMIT else prove(q,depth+1)
                    if q>=EXACT_LIMIT and child is None:break
                    c=EllipticCertificate(v,A,B,*P,q,child)
                    if verify_elliptic_certificate(c):cache[v]=c;return c
                    break
                if q>=EXACT_LIMIT and q in cache and cache[q] is None:break
        cache[v]=None;return None
    return (prove(n,0) if n>=EXACT_LIMIT else None),stats
