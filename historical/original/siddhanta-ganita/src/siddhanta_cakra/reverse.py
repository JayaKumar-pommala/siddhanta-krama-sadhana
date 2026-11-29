"""SC-17: reverse child-to-order-to-norm chart. Search proposals only."""
from math import isqrt
from .rotation import D_KERNELS
from ..prime_expanded_elliptic import elliptic_order_bound,DISCRIMINANTS


def order_multiples(n,q):
    """Enumerate all multiples in the integral Hasse interval, q above bound.
    No primality assumption on n or q; reject small q to bound enumeration.
    """
    if type(n) is not int or type(q) is not int or n<5 or not elliptic_order_bound(n)<q<n:
        return ()
    h=isqrt(4*n);lo=n+1-h;hi=n+1+h
    return tuple(k*q for k in range(max(1,(lo+q-1)//q),hi//q+1))


def reverse_candidates(n,q,discriminants=DISCRIMINANTS):
    """Return all norm-compatible (q,m,D) in supported chart. May include
    additional proposals beyond heuristic forward descent. Certifier must
    check curve nonsingularity, point order and recursively prove q.
    """
    families={}
    for D in discriminants:
        if D not in D_KERNELS:continue
        s,f=D_KERNELS[D];families.setdefault(s,[]).append((f,D))
    rows=[]
    for m in order_multiples(n,q):
        t=abs(n+1-m);z=4*n-t*t
        for s,ds in families.items():
            if z%s:continue
            w=isqrt(z//s)
            if s*w*w!=z:continue
            for f,D in ds:
                if w%f==0 and (D%4!=0 or t%2==0):rows.append((q,m,D))
    return tuple(sorted(set(rows)))
