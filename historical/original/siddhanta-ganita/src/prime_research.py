"""Number theory experiment: गुण–वर्ग + शेष + वर्गान्तर + अपवर्तन.

Source operations: Līlāvatī 130 (odd decrement/even halving and reverse
execution); Līlāvatī 18 and 242–243 (division and common cancellation);
Āryabhaṭīya Gaṇitapāda 23–24 / Līlāvatī 20,58 (square/product relation).
The combination, residue obstruction proof, wheel and exact search bound
are editorial mathematical deductions, NOT historical primality algorithms.
A surviving residue test is always INCONCLUSIVE; exact classification
requires a separate divisor proof. No built-in modular power, gcd or
primality routine is used by these kernels.
"""
from __future__ import annotations
from dataclasses import dataclass
from .kuttaka import mutual_divisor

SMALL = (2,3,5,7,11,13,17,19,23,29,31)
WHEEL_STEPS = (4,2,4,2,4,6,2,6)  # starting at 37 (7 mod 30)

@dataclass(frozen=True)
class ResidueEvidence:
    status: str  # COMPOSITE or INCONCLUSIVE
    reason: str
    factor: int | None
    residues: tuple[int, ...]
    modular_multiplications: int

@dataclass(frozen=True)
class PrimeResult:
    prime: bool
    factor: int | None
    method: str
    trial_divisions: int
    modular_multiplications: int


def _modular_power_count(base, exponent, modulus):
    ops=[]
    while exponent:
        if exponent%2:
            ops.append(1); exponent-=1
        else:
            ops.append(0); exponent//=2
    v=1%modulus; base%=modulus
    for op in reversed(ops):
        v=(v*base if op else v*v)%modulus
    return v,len(ops)


def modular_power(base, exponent, modulus):
    """Adapt the LIL-130 operation stack by taking शेष after every operation.
    Requires nonnegative integer exponent, positive integer modulus and integer
    base. Negative bases are reduced to the canonical remainder. For modulus
    one return zero. No claim that modular powering appears in the source verse.
    """
    if any(type(v) is not int for v in (base,exponent,modulus)) or exponent<0 or modulus<=0:
        raise ValueError('integer base, nonnegative exponent, positive modulus required')
    return _modular_power_count(base,exponent,modulus)[0]


def _proper_divisor(v,n):
    if v==0:return None
    g=mutual_divisor(abs(v),n)
    return g if 1<g<n else None


def residue_evidence(n, base=2):
    """Return a mathematically sufficient composite witness or INCONCLUSIVE.
    For odd n>=3, split n−1 by successive halving into 2^s*d with d odd.
    Form base^d mod n by the derived गुण-वर्ग stack and square residues.
    A nontrivial square root of unity exposes a proper common divisor of
    n and x−1 or x+1. Failure of the terminal power to be unity is another
    composite witness (proof in the dossier); it need not yield a factor.
    Early ±1 is inconclusive, not a prime proof. Modern strong probable-prime
    testing is equivalent as a comparator; not attributed to the source.
    """
    if type(n) is not int or n<3 or n%2==0 or type(base) is not int:
        raise ValueError('odd n>=3 and integer base required')
    a=base%n
    if a==0: return ResidueEvidence('INCONCLUSIVE','zero residue base',None,(),0)
    g=_proper_divisor(a,n)
    if g:return ResidueEvidence('COMPOSITE','common divisor of base',g,(),0)
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    x,ops=_modular_power_count(a,d,n); seq=[x]
    if x in (1,n-1):return ResidueEvidence('INCONCLUSIVE','initial unit residue',None,tuple(seq),ops)
    for _ in range(s):
        prev=x;x=x*x%n;ops+=1;seq.append(x)
        if x==1:
            f=_proper_divisor(prev-1,n) or _proper_divisor(prev+1,n)
            return ResidueEvidence('COMPOSITE','nontrivial square root of unity',f,tuple(seq),ops)
        if x==n-1 and len(seq)<=s:
            return ResidueEvidence('INCONCLUSIVE','negative unit before final exponent',None,tuple(seq),ops)
    f=_proper_divisor(x-1,n)
    return ResidueEvidence('COMPOSITE','terminal power not unity',f,tuple(seq),ops)


def _screen(n):
    checks=0
    for p in SMALL:
        if p*p>n:return PrimeResult(True,None,'small bound',checks,0)
        checks+=1
        if n%p==0:return PrimeResult(False,p,'small divisor',checks,0)
    return PrimeResult(True,None,'unresolved',checks,0)


def _wheel(n,checks):
    d=37;i=0
    while d*d<=n:
        checks+=1
        if n%d==0:return PrimeResult(False,d,'wheel divisor',checks,0)
        d+=WHEEL_STEPS[i];i=(i+1)%8
    return PrimeResult(True,None,'square bound exhausted',checks,0)


def exact_wheel(n):
    """Exact factor search using derived 2×3×5 candidate wheel and square bound.
    All primes are proven by exhausting possible divisors through sqrt(n),
    without a floating root. Composite outputs always include a factor.
    Integers less than two are outside the primality experiment domain.
    """
    if type(n) is not int or n<2:raise ValueError('integer n>=2 required')
    p=_screen(n)
    return _wheel(n,p.trial_divisions) if p.method=='unresolved' else p


def exact_hybrid(n, *, recover_factor=False):
    """Exact hybrid. Small divisors first, then derived base-two residue test.
    If a composite witness gives no factor, optional recover_factor runs the
    exact wheel. Every inconclusive residue result must run the exact wheel;
    thus no bounded or unbounded prime claim depends on probable-prime status.
    Returns method, factor if obtained, trial divisions and modular products.
    Counts exclude gcd remainder steps and loop/control overhead.
    """
    if type(n) is not int or n<2:raise ValueError('integer n>=2 required')
    p=_screen(n)
    if p.method!='unresolved':return p
    e=residue_evidence(n)
    if e.status=='COMPOSITE' and (e.factor is not None or not recover_factor):
        return PrimeResult(False,e.factor,e.reason,p.trial_divisions,e.modular_multiplications)
    w=_wheel(n,p.trial_divisions)
    return PrimeResult(w.prime,w.factor,'wheel after residue',w.trial_divisions,e.modular_multiplications)


def prime_product_index(maximum):
    """Construct prefix products of all primes up to floor sqrt(maximum).
    The index is prepared by exact_wheel, not an external prime oracle.
    Entry k contains the product of all primes <= k. This is the project's
    earlier derived exact common-product approach, not a Sanskrit quotation.
    Storage grows with the chosen bound; do not treat it as a scalable
    arbitrary-precision primality algorithm. Return immutable tuple.
    """
    from .roots import square_root
    if type(maximum) is not int or maximum<2:raise ValueError('integer maximum>=2 required')
    root=square_root(maximum).root
    v=1;out=[1,1]
    for k in range(2,root+1):
        if exact_wheel(k).prime:v*=k
        out.append(v)
    return tuple(out)


def prime_product_factor_at_bound(n, index, bound):
    """Return None for prime or a proper factor using a complete trusted index.
    Caller supplies exact floor sqrt(n), checked against consecutive squares;
    this is efficient for a consecutive scan. Index must originate from
    prime_product_index and cover the bound. If common divisor equals n,
    find the first prefix whose common divisor exceeds one. Its transition
    introduces exactly one prime, hence gives a proper factor. Binary search
    of the monotone prefix predicate is an editorial algorithm, not a verse.
    A proper returned divisor may be composite; no full prime factorization.
    """
    if type(n) is not int or n<2 or type(bound) is not int or not 1<=bound<len(index) or not bound*bound<=n<(bound+1)**2:
        raise ValueError('exact covered square bound required')
    g=mutual_divisor(n,index[bound])
    if g==1:return None
    if g<n:return g
    lo,hi=1,bound
    while hi-lo>1:
        mid=(lo+hi)//2
        if mutual_divisor(n,index[mid])>1:hi=mid
        else:lo=mid
    return mutual_divisor(n,index[hi])


def prime_product_factor(n,index):
    """Standalone exact common-product query, using native वर्गमूल for bound.
    Requires an index built by prime_product_index with sufficient coverage.
    Returns None for prime; otherwise a proper divisor (not necessarily prime).
    """
    from .roots import square_root
    if type(n) is not int or n<2:raise ValueError('integer n>=2 required')
    return prime_product_factor_at_bound(n,index,square_root(n).root)
