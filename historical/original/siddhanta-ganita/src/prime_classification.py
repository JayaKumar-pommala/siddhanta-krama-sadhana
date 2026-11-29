"""Cycle 16: modern primality-only profile, separate from Sanskrit-derived code.

Published strong-pseudoprime bounds, sieve, Pocklington and Lucas–Lehmer.
No factor recovery of the input is required. Above the proved deterministic
bound, a passing screen is never silently promoted to a proof. Stdlib only.
"""
from dataclasses import dataclass
from math import gcd, isqrt
from typing import Optional

LIMIT12 = 318665857834031151167461
EXACT_LIMIT = 3317044064679887385961981  # exclusive, Sorenson–Webster 2017
BASE64 = (2,325,9375,28178,450775,9780504,1795265022)
BASE13 = (2,3,5,7,11,13,17,19,23,29,31,37,41)


def _round(n, a, d, s):
    a %= n
    if not a: return True
    x=pow(a,d,n)
    if x==1 or x==n-1: return True
    for _ in range(s-1):
        x=x*x%n
        if x==n-1:return True
        if x==1:return False
    return False


def _screen(n,bases):
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    return all(_round(n,a,d,s) for a in bases)


def is_prime_bounded(n):
    """Exact Boolean classification for integers n < EXACT_LIMIT.

    Reject unsupported larger inputs. For small n, exploit smaller established
    bounds; use seven published bases below 2**64, then 12 or 13 prime bases.
    This is the modern profile, not a historical Sanskrit algorithm.
    """
    if type(n) is not int:raise TypeError('integer required')
    if n>=EXACT_LIMIT:raise ValueError('outside published deterministic bound')
    if n<2:return False
    for p in BASE13:
        if n==p:return True
        if n%p==0:return False
    if n<41*41:return True
    if n<2047:bases=(2,)
    elif n<1373653:bases=(2,3)
    elif n<25326001:bases=(2,3,5)
    elif n<4759123141:bases=(2,7,61)
    elif n<2**64:bases=BASE64
    elif n<LIMIT12:bases=BASE13[:-1]
    else:bases=BASE13
    return _screen(n,bases)


def odd_prime_flags(limit):
    """Exact odd-only sieve. Index i represents 2*i+1; 2 handled separately.

    Returns bytearray of (limit+1)//2 entries; 1 is marked nonprime.
    O(limit) storage in bytes with exact slice marking; modern batch profile.
    """
    if type(limit) is not int or limit<0:raise ValueError('nonnegative integer limit')
    size=(limit+1)//2
    a=bytearray(b'\1')*size
    if size:a[0]=0
    for p in range(3,isqrt(limit)+1,2):
        if a[p//2]:
            start=p*p//2
            a[start::p]=b'\0'*((size-1-start)//p+1)
    return a


def primes_through(limit):
    """Return iterator over primes <= limit; exact sieve, no prior prime list."""
    a=odd_prime_flags(limit)
    if limit>=2:yield 2
    for i,v in enumerate(a):
        if v:yield 2*i+1


@dataclass(frozen=True)
class PocklingtonCertificate:
    """Known prime-power factors of n-1 with one witness per distinct prime.
    Each tuple is (q, exponent, witness); q must be within exact bounded test.
    """
    n:int
    factors:tuple


def verify_pocklington(cert):
    """Verify F | n-1, F²>n, exact q primes and the Pocklington congruences.

    No trust in the generator is needed. Factor primes are proven by the
    published bounded profile, not merely probable-prime tests.
    """
    if not isinstance(cert,PocklingtonCertificate):return False
    n=cert.n
    if type(n) is not int or n<3 or not cert.factors:return False
    f=1;seen=set()
    if not isinstance(cert.factors,(tuple,list)):return False
    for row in cert.factors:
        if not isinstance(row,(tuple,list)) or len(row)!=3:return False
        q,e,a=row
        if any(type(v) is not int for v in (q,e,a)) or not 2<=q<min(n,EXACT_LIMIT) or e<1 or e>n.bit_length() or not 1<a<n or q in seen:return False
        if not is_prime_bounded(q):return False
        seen.add(q);f*=q**e
        if (n-1)%f:return False
        if pow(a,n-1,n)!=1 or gcd(pow(a,(n-1)//q,n)-1,n)!=1:return False
    return f*f>n


def pocklington_certificate(n, trial_limit=100000, witness_limit=64):
    """Attempt proof using small factors of n-1 and an exact bounded cofactor.

    Factoring n-1 is optional proof preparation, not factoring the input n.
    Return certificate or None (inconclusive). No claim of universal success.
    """
    if type(n) is not int or n<3 or type(trial_limit) is not int or trial_limit<2 or type(witness_limit) is not int or witness_limit<2:raise ValueError('invalid proof request')
    rem=n-1;f=1;factors=[]
    for p in primes_through(min(trial_limit,isqrt(rem))):
        if rem%p:continue
        e=0
        while rem%p==0:rem//=p;f*=p;e+=1
        factors.append((p,e))
        if f*f>n:break
        if rem>1 and rem<EXACT_LIMIT and is_prime_bounded(rem):
            factors.append((rem,1));f*=rem;rem=1;break
    if f*f<=n and 1<rem<EXACT_LIMIT and is_prime_bounded(rem):
        factors.append((rem,1));f*=rem
    if f*f<=n:return None
    rows=[]
    for q,e in factors:
        for a in range(2,min(n,witness_limit+1)):
            if pow(a,n-1,n)!=1:return None
            if gcd(pow(a,(n-1)//q,n)-1,n)==1:
                rows.append((q,e,a));break
        else:return None
    cert=PocklingtonCertificate(n,tuple(rows))
    return cert if verify_pocklington(cert) else None


def mersenne_is_prime(exponent):
    """Exact Lucas–Lehmer test for 2**p-1 with a proven prime exponent.

    For composite p the Mersenne number is composite. Exponents must lie
    within the bounded profile and be computationally feasible for caller.
    """
    if type(exponent) is not int or exponent<2:raise ValueError('exponent >=2 required')
    if not is_prime_bounded(exponent):return False
    if exponent==2:return True
    n=(1<<exponent)-1;s=4
    for _ in range(exponent-2):s=(s*s-2)%n
    return s==0


@dataclass(frozen=True)
class PrimeDecision:
    status:str  # prime, composite, neither, inconclusive
    method:str
    certificate:Optional[PocklingtonCertificate]=None


def classify_prime(n, *, trial_limit=100000, exact_fallback=False):
    """Primality-only dispatcher. Beyond finite MR bounds use proof or unknown.

    Passing 13 fixed bases beyond their bound is not a proof or a quantified
    random-error test. Explicit exact_fallback invokes Cycle 14, potentially
    extremely expensive; default never does this silently.
    """
    if type(n) is not int:raise TypeError('integer required')
    if n<2:return PrimeDecision('neither','definition')
    if n<EXACT_LIMIT:return PrimeDecision('prime' if is_prime_bounded(n) else 'composite','bounded MR')
    if (n+1)&n==0:
        return PrimeDecision('prime' if mersenne_is_prime((n+1).bit_length()-1) else 'composite','Lucas–Lehmer')
    if any(n%p==0 for p in BASE13) or not _screen(n,BASE13):return PrimeDecision('composite','small divisor or strong witness')
    cert=pocklington_certificate(n,trial_limit)
    if cert:return PrimeDecision('prime','Pocklington certificate',cert)
    if exact_fallback:
        return PrimeDecision('prime' if shared_is_prime(n) else 'composite','Cycle 14 exact fallback')
    return PrimeDecision('inconclusive','bounded proof attempt exhausted')


def shared_is_prime(n):
    """Cycle 14 criterion, classification only: no composite-factor localization.

    Retains the exact divisor boundary and shared product construction. The
    use of stdlib gcd is an explicit software accelerator in this new profile.
    """
    if type(n) is not int:raise TypeError('integer required')
    if n<2:return False
    for p in (2,3,5):
        if n%p==0:return n==p
    b=isqrt(n)
    if b*b==n:return False
    from .prime_multipoint_products import shared_interval_product
    return gcd(n,shared_interval_product(b,n))==1
