"""Cycle 21 modern norm-one trace proofs, with optional GMP acceleration.

Trace V_k=alpha^k+alpha^(-k), alpha=x+y*sqrt(D), norm one. Verification
only needs order modulo every prime divisor, not equality of both coordinates
modulo a composite candidate. Original Cycle 20 certificate format retained.
No historical attribution of the modern order theorem to Sanskrit texts.
"""
import ctypes as C
from dataclasses import dataclass
from math import gcd
from pathlib import Path
from .prime_classification import BASE13, EXACT_LIMIT, _screen, is_prime_bounded, primes_through
from .prime_proofs import RecursiveCertificate, _bound_proves, verify_recursive_certificate
from .prime_dual_certificates import DualCertificate, jacobi, excluded_divisor_classes, _prime_factor, verify_dual_certificate


def quadratic_trace(t, exponent, n):
    """V_0=2, V_1=t, V_(k+1)=t V_k−V_(k−1), via binary doubling.

    Works over any integer modulus >=2, including composites. No inversions.
    Two modular products per bit, maintaining the consecutive pair V_k,V_k+1.
    """
    if any(type(z) is not int for z in (t,exponent,n)) or n<2 or exponent<0:raise ValueError('invalid trace arguments')
    t%=n; a,b=2%n,t
    for bit in bin(exponent)[2:]:
        c=(a*b-t)%n
        if bit=='1':a,b=c,(b*b-2)%n
        else:a,b=(a*a-2)%n,c
    return a


def plus_order_trace(n,D,q,x,y):
    """Check norm-one order witness per prime divisor of odd n.

    q primality and q**e divisibility are separate certificate conditions.
    Trace 2 mod p implies alpha=1 mod p in the quadratic algebra, because
    p is odd, D is a unit and x^2-D*y^2=1. No primality conclusion alone.
    """
    if any(type(v) is not int for v in (n,D,q,x,y)) or n<3 or n%2==0 or not 1<=D<n or gcd(D,n)!=1 or not 2<=q<n or (n+1)%q or not (0<=x<n and 0<=y<n):return False
    if (x*x-D*y*y)%n!=1:return False
    t=2*x%n
    return quadratic_trace(t,n+1,n)==2 and gcd(quadratic_trace(t,(n+1)//q,n)-2,n)==1


class NativeTraceBackend:
    """Explicit optional GMP implementation; make -C native first."""
    def __init__(self,path=None):
        self.lib=C.CDLL(str(path or Path(__file__).resolve().parents[1]/'native/libsgprime.so'))
        self.lib.sg_quadratic_trace.argtypes=[C.c_char_p]*3+[C.c_void_p];self.lib.sg_quadratic_trace.restype=C.c_int
        self.lib.sg_pair_trace.argtypes=[C.c_char_p]*5+[C.c_void_p];self.lib.sg_pair_trace.restype=C.c_int
        self.lib.sg_plus_order.argtypes=[C.c_char_p]*5;self.lib.sg_plus_order.restype=C.c_int

    def trace(self,t,exponent,n):
        """Exact GMP trace with the same domain as quadratic_trace."""
        if any(type(z) is not int for z in (t,exponent,n)) or n<2 or exponent<0:raise ValueError('invalid trace arguments')
        out=C.create_string_buffer(len(str(n))+3)
        ret=self.lib.sg_quadratic_trace(*(str(v).encode('ascii') for v in (t,exponent,n)),out)
        if ret!=1:raise RuntimeError('GMP trace failed')
        return int(out.value)

    def pair_trace(self,x,y,D,exponent,n):
        """GMP full quadratic-pair control; return twice its first coordinate."""
        if any(type(z) is not int for z in (x,y,D,exponent,n)) or n<2 or exponent<0:raise ValueError('invalid pair arguments')
        out=C.create_string_buffer(len(str(n))+3)
        ret=self.lib.sg_pair_trace(*(str(v).encode('ascii') for v in (x,y,D,exponent,n)),out)
        if ret!=1:raise RuntimeError('GMP pair failed')
        return int(out.value)

    def plus_order(self,n,D,q,x,y):
        """Check a PLUS witness with GMP, not the primality of n or q."""
        if any(type(z) is not int for z in (n,D,q,x,y)):return False
        return self.lib.sg_plus_order(*(str(v).encode('ascii') for v in (n,D,q,x,y)))==1


def verify_trace_certificate(cert,*,plus_check=plus_order_trace):
    """Exact dual certificate verification using trace order conditions.

    Child proofs use the unchanged recursive verifier. The trace test may
    accept additional valid order witnesses compared with full pair equality
    mod n, but still proves every required order modulo each prime divisor.
    plus_check is a trusted arithmetic implementation, not untrusted input.
    """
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
            elif not plus_check(n,D,q,*w):return False
        if sign==-1:fm=F
        else:fp=F
    return excluded_divisor_classes(n,fm,fp,cert.max_checks)


@dataclass
class PreparationBudget:
    """Global count of rho polynomial evaluations, including child proofs.

    Separate trial_limit and depth/witness caps per node; not a wall-time cap.
    """
    remaining:int
    gcd_calls:int=0
    trial_checks:int=0
    def step(self,x,c,n):
        if self.remaining<=0:raise StopIteration
        self.remaining-=1
        return (x*x+c)%n


def bounded_rho(n,budget,*,batched=True,batch=64):
    """Floyd control or Brent batched-GCD rho, same evaluation budget.

    Return a proper factor or None. Used only to prepare n±1 proof evidence.
    This is established modern factor preparation, not a new theorem.
    """
    if n%2==0:return 2 if n>2 else None
    def g(x):budget.gcd_calls+=1;return gcd(x,n)
    for c in (1,3,5,7,11,13,17,19):
        try:
            if not batched:
                x=y=2
                while True:
                    x=budget.step(x,c,n);y=budget.step(budget.step(y,c,n),c,n)
                    d=g(abs(x-y))
                    if d!=1:break
            else:
                y=2;r=1;d=1
                while d==1:
                    x=y
                    for _ in range(r):y=budget.step(y,c,n)
                    k=0
                    while k<r and d==1:
                        ys=y;prod=1;length=min(batch,r-k)
                        for _ in range(length):
                            y=budget.step(y,c,n);prod=prod*abs(x-y)%n
                        d=g(prod);k+=length
                    r*=2
                if d==n:
                    while True:
                        ys=budget.step(ys,c,n);d=g(abs(x-ys))
                        if d!=1:break
            if 1<d<n:return d
        except StopIteration:return None
    return None


def shared_budget_certificate(n,*,rho_evaluations=300000,trial_limit=10000,dual=True,batched=True,max_checks=64,witness_limit=64,max_depth=16,plus_check=plus_order_trace):
    """Attempt single/dual certificate with one global rho-evaluation budget.

    All child factor preparation uses the same counter; two-sided allocation
    starts with half for n-1 (unused capacity is returned), then n+1. The
    single-sided route can spend all evaluations on n-1. Trial and witness
    work is separately measured/limited per node, so equal rho counts are not
    identical total work. Return (certificate or None, measured preparation).
    """
    if any(type(x) is not int for x in (n,rho_evaluations,trial_limit,max_checks,witness_limit,max_depth)) or n<3 or rho_evaluations<0 or trial_limit<2 or not 0<=max_checks<=4096 or witness_limit<2 or max_depth<0:raise ValueError('invalid proof request')
    budget=PreparationBudget(rho_evaluations);bases=tuple(primes_through(trial_limit));cache={}
    def screen(v):return is_prime_bounded(v) if v<EXACT_LIMIT else not any(v%p==0 for p in BASE13) and _screen(v,BASE13)
    def prepare(v,depth,stop=None):
        known={};children={};F=1
        def add(q,e,child):
            nonlocal F
            known[q]=known.get(q,0)+e;children[q]=child;F*=q**e
        def result():return tuple((q,e,children[q]) for q,e in sorted(known.items()))
        rem=v
        for p in bases:
            if p*p>rem:break
            budget.trial_checks+=1;e=0
            while rem%p==0:rem//=p;e+=1
            if e:add(p,e,None)
            if stop and stop(F):return result()
        todo=[rem]
        while todo:
            z=todo.pop()
            if z==1:continue
            if screen(z):
                child=None if z<EXACT_LIMIT else prove(z,depth+1)
                if z<EXACT_LIMIT or child:add(z,1,child)
            else:
                d=bounded_rho(z,budget,batched=batched)
                if d:todo.extend((min(d,z//d),max(d,z//d)))
            if stop and stop(F):break
        return result()
    def minus_rows(v,prepared):
        rows=[]
        for q,e,ch in prepared:
            for a in range(2,min(v,witness_limit+1)):
                if pow(a,v-1,v)!=1:break
                if gcd(pow(a,(v-1)//q,v)-1,v)==1:rows.append((q,e,a,ch));break
        return tuple(rows)
    def prove(v,depth):
        if depth>max_depth:return None
        if v in cache:return cache[v]
        prepared=prepare(v-1,depth,lambda f:_bound_proves(v,f))
        c=RecursiveCertificate(v,minus_rows(v,prepared))
        cache[v]=c if verify_recursive_certificate(c) else None
        return cache[v]
    def stats():return dict(rho_evaluations=rho_evaluations-budget.remaining,rho_gcd_calls=budget.gcd_calls,trial_checks=budget.trial_checks)
    if not screen(n):return None,stats()
    if not dual:return prove(n,0),stats()
    reserve=rho_evaluations//2;budget.remaining-=reserve
    minus=minus_rows(n,prepare(n-1,0,lambda f:_bound_proves(n,f)))
    budget.remaining+=reserve
    single=RecursiveCertificate(n,minus)
    if verify_recursive_certificate(single):return single,stats()
    D=next((d for d in range(2,min(n,witness_limit+1)) if jacobi(d,n)==-1),None)
    if D is None:return None,stats()
    plus=[]
    for q,e,ch in prepare(n+1,0):
        for t in range(1,witness_limit+1):
            den=(t*t-D)%n
            if gcd(den,n)!=1:continue
            inv=pow(den,-1,n);x=(t*t+D)*inv%n;y=2*t*inv%n
            if plus_check(n,D,q,x,y):plus.append((q,e,x,y,ch));break
    c=DualCertificate(n,D,minus,tuple(plus),max_checks)
    # Recheck against original pair-based verifier before returning a new proof.
    return (c if verify_trace_certificate(c,plus_check=plus_check) and verify_dual_certificate(c) else None),stats()
