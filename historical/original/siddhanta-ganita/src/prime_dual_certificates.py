"""Cycle 20: exact n-1/n+1 order certificates (modern/derived research).

Quadratic pair composition is algebraically related to bhavana; this
particular primality certificate is modern, not a Sanskrit theorem.
Based on the order constraints behind Pocklington and Morrison/BLS.
No factor search on n except a bounded check of proven residue classes.
"""
from dataclasses import dataclass
from math import gcd, isqrt, lcm
from .prime_classification import BASE13, EXACT_LIMIT, is_prime_bounded, primes_through, _screen
from .prime_proofs import RecursiveCertificate, verify_recursive_certificate, recursive_prime_certificate, _rho


def quadratic_power(pair, exponent, D, n):
    """Power of x+y sqrt(D) in Z/nZ[T]/(T²-D), by pair composition."""
    if n<2 or exponent<0: raise ValueError('invalid modulus/exponent')
    x,y=1,0; a,b=(v%n for v in pair)
    while exponent:
        if exponent&1: x,y=(x*a+D*y*b)%n,(x*b+y*a)%n
        exponent//=2
        if exponent: a,b=(a*a+D*b*b)%n,2*a*b%n
    return x,y


def jacobi(a,n):
    """Jacobi symbol, used for witness selection only, not a proof."""
    if n<=0 or n%2==0:raise ValueError('positive odd denominator required')
    a%=n;s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):s=-s
        a,n=n,a
        if a%4==n%4==3:s=-s
        a%=n
    return s if n==1 else 0


def residue_classes(fminus,fplus):
    """Return modulus and residues compatible with p=1 mod F-, p=±1 mod F+."""
    if min(fminus,fplus)<1:raise ValueError('positive moduli')
    g=gcd(fminus,fplus);M=lcm(fminus,fplus);out=set()
    for r in (1,-1):
        if (r-1)%g:continue
        b=fplus//g
        k=0 if b==1 else ((r-1)//g*pow(fminus//g,-1,b))%b
        out.add((1+fminus*k)%M)
    return M,tuple(sorted(out))


def excluded_divisor_classes(n,fminus,fplus,max_checks=64):
    """Exact exclusion, or False if a possible divisor or budget remains.

    No assumption that a tested residue representative is prime. The
    order witnesses must establish the classes before using this result.
    """
    M,rs=residue_classes(fminus,fplus);B=isqrt(n);count=0
    for r in rs:
        start=r if r>=2 else r+((2-r+M-1)//M)*M
        if start<=B:count+=(B-start)//M+1
    if count>max_checks:return False
    for r in rs:
        start=r if r>=2 else r+((2-r+M-1)//M)*M
        for p in range(start,B+1,M):
            if n%p==0:return False
    return True


@dataclass(frozen=True)
class DualCertificate:
    n:int
    D:int
    minus:tuple # (q,e,a,child)
    plus:tuple # (q,e,x,y,child)
    max_checks:int=64


def _prime_factor(q,child):
    if q<EXACT_LIMIT:return child is None and is_prime_bounded(q)
    return isinstance(child,RecursiveCertificate) and child.n==q and verify_recursive_certificate(child)


def verify_dual_certificate(cert):
    """Independent exact verifier; reject incomplete witness/coverage data."""
    if not isinstance(cert,DualCertificate):return False
    n,D=cert.n,cert.D
    if type(n) is not int or n<3 or n%2==0 or type(D) is not int or not 1<=D<n or gcd(2*D,n)!=1:return False
    if type(cert.max_checks) is not int or not 0<=cert.max_checks<=4096:return False
    if not isinstance(cert.minus,tuple) or not isinstance(cert.plus,tuple) or not cert.plus:return False
    fm=fp=1
    for sign,rows in ((-1,cert.minus),(1,cert.plus)):
        seen=set();F=1
        for row in rows:
            if not isinstance(row,tuple) or len(row)!=(4 if sign==-1 else 5):return False
            q,e,*w,child=row
            if any(type(v) is not int for v in (q,e,*w)) or not 2<=q<n or q in seen or not 1<=e<=n.bit_length():return False
            if not _prime_factor(q,child):return False
            F*=q**e;seen.add(q)
            if (n+sign)%F:return False
            if sign==-1:
                a=w[0]
                if not 1<a<n or pow(a,n-1,n)!=1 or gcd(pow(a,(n-1)//q,n)-1,n)!=1:return False
            else:
                x,y=w
                if not (0<=x<n and 0<=y<n) or (x*x-D*y*y)%n!=1:return False
                if quadratic_power((x,y),n+1,D,n)!=(1,0):return False
                a,b=quadratic_power((x,y),(n+1)//q,D,n)
                if gcd(gcd(a-1,b),n)!=1:return False
        if sign==-1:fm=F
        else:fp=F
    return excluded_divisor_classes(n,fm,fp,cert.max_checks)


def _prepare(v, bases, budget, child_steps):
    rows={};children={};rem=v
    def add(q,child):rows[q]=rows.get(q,0)+1;children[q]=child
    for p in bases:
        if p*p>rem:break
        while rem%p==0:add(p,None);rem//=p
    todo=[rem]
    while todo:
        z=todo.pop()
        if z==1:continue
        if z<EXACT_LIMIT and is_prime_bounded(z):add(z,None)
        elif z>=EXACT_LIMIT and _screen(z,BASE13):
            child=recursive_prime_certificate(z,rho_steps=child_steps)
            if child:add(z,child)
        else:
            d=_rho(z,budget)
            if d:todo.extend((d,z//d))
    return tuple((q,e,children[q]) for q,e in sorted(rows.items()))


def dual_prime_certificate(n,*,trial_limit=10000,rho_steps=100000,child_steps=20000,max_checks=64,witness_limit=64):
    """Attempt both-sided proof, bounded factor preparation of n±1.

    Same D for every plus witness; separate witnesses for each q permitted.
    None means inconclusive. Not a general arbitrary-size proof engine.
    """
    if type(n) is not int or n<3 or n%2==0:return None
    if any(type(v) is not int for v in (trial_limit,rho_steps,child_steps,max_checks,witness_limit)) or trial_limit<2 or min(rho_steps,child_steps,max_checks)<0 or max_checks>4096 or witness_limit<2:raise ValueError('invalid budget')
    if n<EXACT_LIMIT and not is_prime_bounded(n) or n>=EXACT_LIMIT and not _screen(n,BASE13):return None
    D=next((d%n for d in range(2,witness_limit+1) if jacobi(d,n)==-1),None)
    if D is None:return None
    bases=tuple(primes_through(trial_limit))
    # Equal per-side rho budget; child proof budgets separately bounded per call.
    plus=_prepare(n+1,bases,[rho_steps],child_steps)
    minus=_prepare(n-1,bases,[rho_steps],child_steps)
    mr=[];pr=[];fm=fp=1
    for q,e,child in minus:
        for a in range(2,min(n,witness_limit+1)):
            if pow(a,n-1,n)!=1:return None
            if gcd(pow(a,(n-1)//q,n)-1,n)==1:
                mr.append((q,e,a,child));fm*=q**e;break
    for q,e,child in plus:
        for t in range(1,witness_limit+1):
            den=(t*t-D)%n
            if gcd(den,n)!=1:continue
            inv=pow(den,-1,n);x=(t*t+D)*inv%n;y=2*t*inv%n
            if quadratic_power((x,y),n+1,D,n)!=(1,0):return None
            a,b=quadratic_power((x,y),(n+1)//q,D,n)
            if gcd(gcd(a-1,b),n)==1:
                pr.append((q,e,x,y,child));fp*=q**e;break
    if not pr or not excluded_divisor_classes(n,fm,fp,max_checks):return None
    cert=DualCertificate(n,D,tuple(mr),tuple(pr),max_checks)
    return cert if verify_dual_certificate(cert) else None
