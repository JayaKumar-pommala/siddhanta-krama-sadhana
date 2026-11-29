"""Cycle 17 modern primality profile: segmented sieve and recursive certificates.

No Sanskrit historical attribution. All proof checks use exact arithmetic;
Miller–Rabin screening above its published bound is never proof. Optional
bounded rho only prepares factors of n-1, not the input itself. See dossier.
"""
from dataclasses import dataclass
from math import gcd, isqrt
from .prime_classification import (BASE13, EXACT_LIMIT, _screen,
    is_prime_bounded, primes_through, mersenne_is_prime)


def segmented_prime_flags(start, stop, *, segment_odds=32768):
    """Yield (first odd, bytearray flags) for odd numbers in inclusive range.

    Each segment marks multiples of base primes through sqrt(stop). The prime
    2 is not represented; use segmented_primes for enumeration. Memory is
    O(sqrt(stop) + segment_odds) including the base sieve and prime table.
    Negative/zero positions are not emitted. No fixed upper bound beyond
    available memory and time; a huge stop may be impractical.
    """
    if any(type(x) is not int for x in (start,stop,segment_odds)) or segment_odds<1 or start>stop:
        raise ValueError('invalid inclusive range or segment length')
    lo=max(3,start)|1
    if lo>stop:return
    bases=tuple(p for p in primes_through(isqrt(stop)) if p!=2)
    while lo<=stop:
        size=min(segment_odds,(stop-lo)//2+1)
        hi=lo+2*(size-1)
        a=bytearray(b'\1')*size
        for p in bases:
            if p*p>hi:break
            first=max(p*p,((lo+p-1)//p)*p)
            if first%2==0:first+=p
            if first>hi:continue
            i=(first-lo)//2
            a[i::p]=b'\0'*((size-1-i)//p+1)
        yield lo,a
        lo=hi+2


def segmented_primes(start, stop, *, segment_odds=32768):
    """Yield all primes in the inclusive range, without a full-range bitmap."""
    if any(type(x) is not int for x in (start,stop,segment_odds)) or segment_odds<1 or start>stop:
        raise ValueError('invalid inclusive range or segment length')
    if start<=2<=stop:yield 2
    for lo,a in segmented_prime_flags(start,stop,segment_odds=segment_odds):
        for i,v in enumerate(a):
            if v:yield lo+2*i


def segmented_prime_count(start, stop, *, segment_odds=32768):
    """Count primes in inclusive range using bounded odd-segment buffers."""
    return int(start<=2<=stop)+sum(a.count(1) for _,a in segmented_prime_flags(start,stop,segment_odds=segment_odds))


@dataclass(frozen=True)
class RecursiveCertificate:
    """n and tuples (q, exponent, witness, subcertificate).

    Small q use an exact published MR bound and subcertificate=None. A large
    q must have a recursively verified proof. No cycles (q<n). Criterion
    is either square-bound Pocklington or cubic-bound quadratic exclusion.
    """
    n:int
    factors:tuple


def _bound_proves(n,f):
    if f*f>n:return True
    if f**3<=n:return False
    # If composite, n=(1+aF)(1+bF), a,b>=1, and a+b<F.
    # Therefore R=(n-1)/F has quotient ab and remainder a+b.
    ab,s=divmod((n-1)//f,f)
    disc=s*s-4*ab
    if disc<0:return True
    root=isqrt(disc)
    return not (root*root==disc and (s-root)%2==0 and s-root>=2 and ab>=1)


def verify_recursive_certificate(cert):
    """Verify all recursive proof nodes; reject malformed factors/witnesses.

    Accept the cubic bound only if the corresponding quadratic cannot have
    positive integral roots. This is a BLS-style refinement derived in the
    dossier. No assumption about the primality of an unverified cofactor.
    """
    if not isinstance(cert,RecursiveCertificate) or type(cert.n) is not int or cert.n<3 or not isinstance(cert.factors,tuple) or not cert.factors:return False
    n=cert.n;f=1;seen=set()
    for row in cert.factors:
        if not isinstance(row,tuple) or len(row)!=4:return False
        q,e,a,child=row
        if any(type(v) is not int for v in (q,e,a)) or not 2<=q<n or q in seen or not 1<=e<=n.bit_length() or not 1<a<n:return False
        if q<EXACT_LIMIT:
            if child is not None or not is_prime_bounded(q):return False
        elif not isinstance(child,RecursiveCertificate) or child.n!=q or not verify_recursive_certificate(child):return False
        seen.add(q);f*=q**e
        if (n-1)%f or pow(a,n-1,n)!=1 or gcd(pow(a,(n-1)//q,n)-1,n)!=1:return False
    return _bound_proves(n,f)


def _rho(n, budget):
    """Bounded deterministic-seeded rho, shared iteration budget (mutable list)."""
    if n%2==0:return 2
    for c in (1,3,5,7,11,13,17,19):
        x=y=2
        # Floyd with batched gcd not required; budgets limit this preparation.
        while budget[0]>0:
            budget[0]-=1
            x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n
            g=gcd(abs(x-y),n)
            if 1<g<n:return g
            if g==n:break
    return None


def recursive_prime_certificate(n, *, trial_limit=10000, rho_steps=100000, witness_limit=64, max_depth=16):
    """Attempt a recursive n-1 proof, with cubic-bound refinement.

    Factor preparation strips small primes then uses a bounded rho search
    if necessary. An above-bound probable prime factor is accepted only
    after its own verified certificate. Return None on any exhausted route;
    not a compositeness conclusion. Global rho step budget; trial and
    witness limits apply per node. Known small prime factors are reused.
    """
    if any(type(v) is not int for v in (n,trial_limit,rho_steps,witness_limit,max_depth)) or n<3 or trial_limit<2 or rho_steps<0 or witness_limit<2 or max_depth<0:raise ValueError('invalid proof request')
    bases=tuple(primes_through(trial_limit));budget=[rho_steps];cache={}
    def prove(v,depth):
        if v in cache:return cache[v]
        if depth>max_depth or (v<EXACT_LIMIT and not is_prime_bounded(v)) or (v>=EXACT_LIMIT and (any(v%p==0 for p in BASE13) or not _screen(v,BASE13))):return None
        rem=v-1;known={};children={};f=1
        def add(q,e,child):
            nonlocal f
            known[q]=known.get(q,0)+e;children[q]=child;f*=q**e
        def finish():
            if not _bound_proves(v,f):return None
            rows=[]
            for q,e in sorted(known.items()):
                for a in range(2,min(v,witness_limit+1)):
                    if pow(a,v-1,v)!=1:return None
                    if gcd(pow(a,(v-1)//q,v)-1,v)==1:
                        rows.append((q,e,a,children[q]));break
                else:return None
            cert=RecursiveCertificate(v,tuple(rows));return cert if verify_recursive_certificate(cert) else None
        for p in bases:
            if p*p>rem:break
            if rem%p:continue
            e=0
            while rem%p==0:rem//=p;e+=1
            add(p,e,None)
            if f**3>v:
                cert=finish()
                if cert:cache[v]=cert;return cert
        todo=[rem] if rem>1 else []
        while todo:
            z=todo.pop()
            if z==1:continue
            if z<EXACT_LIMIT and is_prime_bounded(z):add(z,1,None)
            elif z>=EXACT_LIMIT and _screen(z,BASE13):
                child=prove(z,depth+1)
                if child is None:continue
                add(z,1,child)
            else:
                d=_rho(z,budget)
                if d is None:continue
                todo.extend((min(d,z//d),max(d,z//d)))
            if f**3>v:
                cert=finish()
                if cert:cache[v]=cert;return cert
        cert=finish();cache[v]=cert;return cert
    return prove(n,0)


def classify_prime_extended(n, **proof_options):
    """Return (status, method, certificate), exact or explicitly inconclusive.

    Published bounded classifier and special Mersenne route are unchanged.
    A failed strong witness proves compositeness. Passing the screen alone
    above the bound never proves prime. Proof attempts are resource-bounded.
    """
    if type(n) is not int:raise TypeError('integer required')
    if n<2:return 'neither','definition',None
    if n<EXACT_LIMIT:return ('prime' if is_prime_bounded(n) else 'composite'),'bounded MR',None
    if (n+1)&n==0:return ('prime' if mersenne_is_prime((n+1).bit_length()-1) else 'composite'),'Lucas–Lehmer',None
    if any(n%p==0 for p in BASE13) or not _screen(n,BASE13):return 'composite','small divisor or strong witness',None
    cert=recursive_prime_certificate(n,**proof_options)
    if cert:return 'prime','recursive certificate',cert
    return 'inconclusive','bounded proof attempt exhausted',None


def extend_certified_prime(parent, digits, *, max_candidates=10000, witness_limit=64):
    """Construct a certified prime of a requested decimal length from a proof.

    Search n=2*k*q+1, q=parent.n, starting at the requested lower bound.
    This is a structured prime generator, NOT a proof for arbitrary input
    primes or a uniform random/cryptographic prime generator. Require q^2
    larger than the full decimal interval for the square-bound certificate.
    Return None if the finite search budget is exhausted. The parent proof
    is verified before use and every returned certificate is reverified.
    """
    if not verify_recursive_certificate(parent):raise ValueError('verified parent certificate required')
    if any(type(x) is not int for x in (digits,max_candidates,witness_limit)) or digits<1 or max_candidates<1 or witness_limit<2:raise ValueError('invalid generation budget')
    q=parent.n;lo=10**(digits-1);hi=10**digits
    if lo<=q or q*q<hi:raise ValueError('require larger decimal interval below parent square')
    k=(lo-1+2*q-1)//(2*q)
    for i in range(max_candidates):
        n=2*(k+i)*q+1
        if n>=hi:break
        if any(n%p==0 for p in BASE13) or not _screen(n,BASE13):continue
        for a in range(2,min(n,witness_limit+1)):
            if pow(a,n-1,n)!=1:break
            if gcd(pow(a,(n-1)//q,n)-1,n)==1:
                cert=RecursiveCertificate(n,((q,1,a,parent if q>=EXACT_LIMIT else None),))
                if verify_recursive_certificate(cert):return cert
                break
    return None
