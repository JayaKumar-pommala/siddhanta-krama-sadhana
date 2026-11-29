"""SC-11 optional GMP square root and CM proposal generation.
Copied algebraic search structure from SG22/23 with explicit injected sqrt.
All results are candidate constructions, never proof. The hybrid verifier
uses guarded affine arithmetic independent of this module.
"""
from functools import lru_cache
from math import gcd,isqrt
import ctypes as C
from ..prime_expanded_elliptic import CM_J,CM1,CM2_MAP,DISCRIMINANTS
from ..prime_dual_certificates import jacobi

class NativeCurveSearch:
    def __init__(self,backend):
        self.f=backend.lib.sg_sc11_sqrt
        self.f.argtypes=[C.c_char_p,C.c_char_p,C.c_void_p,C.c_size_t];self.f.restype=C.c_int
        self.sqrt=lru_cache(maxsize=2048)(self._sqrt)
    def _sqrt(self,a,n):
        a%=n;out=C.create_string_buffer(len(str(n))+4)
        rc=self.f(str(a).encode(),str(n).encode(),out,len(out))
        if rc==0:return None
        if rc!=1:raise ValueError('GMP square root request failed')
        r=int(out.value)
        if r*r%n!=a:raise RuntimeError('invalid native root')
        return r
    def orders(self,n,D):
        if n<5 or n%2==0 or D not in DISCRIMINANTS:return ()
        # SG22 special discriminants and SG23 general order search.
        d=-D//4 if D%4==0 else -D
        z=self.sqrt(-d,n)
        if z is None:return ()
        traces=set()
        for target in ((n,) if D%4==0 else (n,4*n)):
            roots={z,n-z}
            if target==4*n:roots={r+k*n for r in roots for k in range(4) if (r+k*n)%2}
            for r in roots:
                if not 0<r<target:continue
                a,b=target,r
                while b and b*b>target:a,b=b,a%b
                if not b:continue
                v2,rem=divmod(target-b*b,d)
                if rem or v2<0:continue
                v=isqrt(v2)
                if v*v!=v2:continue
                t=b if target==4*n else 2*b
                traces.update((t,-t))
                if D==-4:traces.update((2*v,-2*v))
                if D==-3:
                    vv=v if target==4*n else 2*v
                    for u in (t+3*vv,t-3*vv):
                        if u%2==0:traces.update((u//2,-u//2))
        return tuple(sorted(n+1-t for t in traces if n+1-t>0))
    @staticmethod
    @lru_cache(maxsize=512)
    def nonresidue(n):return next((d for d in range(2,min(128,n)) if jacobi(d,n)==-1),None)
    def curves(self,n,D):
        if D==-3:
            for b in range(1,25):yield 0,b%n
            return
        if D==-4:
            for a in range(1,17):yield a%n,0
            return
        if D in CM1:roots=(CM1[D]%n,)
        elif D in CM2_MAP:
            a,b=CM2_MAP[D];s=self.sqrt(a*a-4*b,n)
            if s is None:return
            roots=tuple(sorted({(-a+s)*((n+1)//2)%n,(-a-s)*((n+1)//2)%n}))
            roots=tuple(j for j in roots if (j*j+a*j+b)%n==0)
        else:return
        for j in roots:
            if gcd(1728-j,n)!=1 or j==0:continue
            k=j*pow(1728-j,-1,n)%n;A,B=3*k%n,2*k%n
            yield A,B
            d=self.nonresidue(n)
            if d is not None:yield A*d*d%n,B*d**3%n
