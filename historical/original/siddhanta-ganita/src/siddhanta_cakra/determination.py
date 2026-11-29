"""SC-18 direct classifier. Exact coverage or necessary-condition survival.
No recursive certificates, modern MR/BPSW calls or elliptic curve search.
Native modes reuse the existing SC support and quadratic trace operations.
GMP probable-prime mode is a benchmark only.
"""
import ctypes as C
from pathlib import Path
from math import gcd,isqrt
from ..prime_dual_certificates import jacobi
from .operations import shared_remainders
MODES={'support':0,'trace_full':1,'trace_signed':2,'trace_two':3,'intersection':4,'dynamic':5,'dynamic_two':6,'gmp_control':7,'rotated_directional':8,'rotated_intersection':9,'exact_mr_control':10,'rotated_native':11}
def basis_primes(limit):
    """Independent exact support construction: prior SG wheel (mod 30) and
    division by already determined smaller prime rows, not the modern sieve.
    This one-time chart construction is outside warm query timings.
    """
    if type(limit) is not int or limit<2:raise ValueError('invalid basis bound')
    ps=[p for p in (2,3,5) if p<=limit]
    for base in range(0,limit+1,30):
        for r in (1,7,11,13,17,19,23,29):
            n=base+r
            if n<7 or n>limit:continue
            b=isqrt(n)
            for p in ps:
                if p>b:ps.append(n);break
                if n%p==0:break
            else:ps.append(n)
    return tuple(ps)

class Determination:
    def __init__(self,limit=10000):
        if type(limit) is not int or not 1021<=limit<=1000000:raise ValueError('invalid support bound')
        self.limit=limit
        self.lib=C.CDLL(str(Path(__file__).resolve().parents[2]/'native/libsgprime.so'))
        self.lib.sc18_init.argtypes=[C.POINTER(C.c_ulong),C.c_size_t,C.c_ulong]
        self.lib.sc18_init.restype=C.c_void_p
        self.lib.sc18_free.argtypes=[C.c_void_p]
        self.lib.sc18_free.restype=None
        self.lib.sc18_batch.argtypes=[C.c_void_p,C.POINTER(C.c_char_p),C.c_size_t,C.c_int,C.POINTER(C.c_ubyte)]
        ps=basis_primes(limit);a=(C.c_ulong*len(ps))(*ps)
        self.handle=self.lib.sc18_init(a,len(ps),limit)
        if not self.handle:raise RuntimeError('chart initialization failed')
    def close(self):
        if getattr(self,"handle",None):
            self.lib.sc18_free(self.handle);self.handle=None
    def __del__(self):self.close()
    @staticmethod
    def encode(values):
        return (C.c_char_p*len(values))(*(str(n).encode() for n in values))
    def run_encoded(self,encoded,mode):
        out=(C.c_ubyte*len(encoded))()
        if not self.lib.sc18_batch(self.handle,encoded,len(encoded),MODES[mode],out):raise RuntimeError('native classifier failed')
        return bytes(out)
    def run(self,values,mode='rotated_native'):
        return self.run_encoded(self.encode(values),mode)

def trace_value(t,k,n):
    a,b=2%n,t%n
    for bit in bin(k)[2:]:
        c=(a*b-t)%n
        a,b=(c,(b*b-2)%n) if bit=='1' else ((a*a-2)%n,c)
    return a

def signed_trace_pass(n,x):
    """Prime necessary condition; x small, n odd > 31², nonzero symbols."""
    if n<=961 or n%2==0 or not 2<=x<=5:raise ValueError('outside trace domain')
    d=jacobi(x*x-1,n);c=jacobi(2*(x+1),n)
    return bool(d and c and trace_value(2*x,(n-d)//2,n)==2*c%n)

def shared_support(values,P):
    """SC03 batch chart; only for positive n; output exact common support."""
    return [gcd(n,r) for n,r in zip(values,shared_remainders(P,values))]
