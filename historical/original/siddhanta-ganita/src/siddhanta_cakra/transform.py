"""SC15: invertible diagonal coordinates, signed square-class chart and
transposed child-neighbor preparation. Search-only transformations; no new
primality test. The original mixed certificate verifier remains authoritative.
"""
from functools import lru_cache
from math import gcd, isqrt, prod
from .dynamic import DynamicCurveSearch
from .rotation import CM_KERNELS
from ..prime_dual_certificates import jacobi
from ..prime_expanded_elliptic import DISCRIMINANTS, CM2_MAP


def diagonal_axes(a,b,p):
    if p<2:raise ValueError('modulus')
    return (a+b)%p,(a-b)%p


def inverse_axes(u,v,p):
    if p<3 or p%2==0:raise ValueError('inverse requires odd modulus')
    h=(p+1)//2
    return (u+v)*h%p,(u-v)*h%p


def transform_hits(a,b,p):
    u,v=diagonal_axes(a,b,p)
    return v==0,u==0


def transport_axes(a,b,p,*,shift=(0,0),scale=1,transpose=False,reflect=False):
    """Affine coordinate transport, tracking the original zero-axis offsets.
    Unit scaling only; swaps and reflections relabel signs without new proof evidence.
    Return transformed axes and corresponding shifted origins.
    """
    if p<2 or gcd(scale,p)!=1:raise ValueError('unit scale required')
    if transpose:a,b=b,a
    if reflect:b=-b
    h,k=shift
    return diagonal_axes(scale*a+h,scale*b+k,p),diagonal_axes(h,k,p)


def scale_curve_point(A,B,x,y,u,n):
    """Unit coordinate scaling of an elliptic point, no twist equivalence assumed."""
    if n<2 or gcd(u,n)!=1:raise ValueError('unit scale required')
    return A*pow(u,4,n)%n,B*pow(u,6,n)%n,x*pow(u,2,n)%n,y*pow(u,3,n)%n


def prime_support(d):
    out=[];p=2
    while p*p<=d:
        if d%p==0:
            out.append(p)
            while d%p==0:d//=p
        p+=1
    if d>1:out.append(d)
    return tuple(out)

# Exact small-square-class decomposition of the 29 fixed Hilbert
# polynomial discriminants. No approximate factor or root is accepted.
CLASS_PARAMETERS={}
for D,(a,b) in CM2_MAP.items():
    delta=a*a-4*b
    for s in range(1,500):
        if delta%s==0 and isqrt(delta//s)**2==delta//s:
            f=isqrt(delta//s);CLASS_PARAMETERS[delta]=(s,f);break
    else:raise ArithmeticError('unresolved fixed class discriminant')
ROOT_PARAMETERS={a:(-s,f) for a,(s,f) in CM_KERNELS.items()} | CLASS_PARAMETERS
SIGNED_VALUES=tuple(sorted({s for s,f in ROOT_PARAMETERS.values()}))
SIGNED_INDEX={s:i for i,s in enumerate(SIGNED_VALUES)}
BASIS=(-1,)+tuple(sorted({p for s in SIGNED_VALUES for p in prime_support(abs(s))}))
BITS={p:1<<i for i,p in enumerate(BASIS)}
MASK={s:int(s<0)|sum(BITS[p] for p in prime_support(abs(s))) for s in SIGNED_VALUES}

class CharacterChart:
    """A signed square-class chart for one odd parent. Zero symbols retained.
    chi(s*f^2)=chi(s) as a signed product of basis symbols, provided f is a unit; otherwise zero.
    """
    def __init__(self,n,stats):
        if n<3 or n%2==0:raise ValueError('odd parent required')
        self.n=n;self.stats=stats;self.signs={};self.negative=0;self.zero=0;self.done=0
    def character(self,a):
        s,f=ROOT_PARAMETERS[a];mask=MASK[s]
        self.stats['character_requests']+=1
        if f!=1 and gcd(f,self.n)!=1:return 0
        missing=mask&~self.done
        while missing:
            bit=missing&-missing;missing^=bit;p=BASIS[bit.bit_length()-1]
            value=jacobi(p,self.n);self.stats['character_basis_calls']+=1
            if value==0:self.zero|=bit
            elif value<0:self.negative|=bit
            self.done|=bit
        if mask&self.zero:return 0
        return -1 if (mask&self.negative).bit_count()%2 else 1

class RootBasis:
    """Independent rows in the signed parity chart. Each row carries the
    original verified roots whose product realizes it. Elimination is XOR;
    actual root construction is checked modulo n, with unit divisor required.
    """
    def __init__(self,n,stats):
        self.n=n;self.stats=stats;self.rows={};self.roots={}
    def reduce(self,mask):
        used=0
        while mask:
            row=self.rows.get(mask.bit_length()-1)
            if row is None:break
            m,c=row;mask^=m;used^=c
        return mask,used
    def insert(self,s,r):
        if r*r%self.n!=s%self.n:raise ArithmeticError('bad root')
        if s in self.roots:return
        m,c=self.reduce(MASK[s]);self.roots[s]=r
        if m:self.rows[m.bit_length()-1]=(m,c^(1<<SIGNED_INDEX[s]))
    def derive(self,s):
        m,c=self.reduce(MASK[s])
        if m or not c:return None
        ss=[]
        while c:
            bit=c&-c;c^=bit;ss.append(SIGNED_VALUES[bit.bit_length()-1])
        d=prod(ss)
        if d%s or d//s<1:raise ArithmeticError('signed class mismatch')
        f=isqrt(d//s)
        if d!=s*f*f:raise ArithmeticError('class relation mismatch')
        if gcd(f,self.n)!=1:return None
        r=prod(self.roots[k] for k in ss)*pow(f,-1,self.n)%self.n
        if r*r%self.n!=s%self.n:raise ArithmeticError('bad composed root')
        self.stats['basis_compositions']+=1
        self.stats['basis_terms']+=len(ss)
        self.stats['basis_max_terms']=max(self.stats['basis_max_terms'],len(ss))
        return r

class TransformCurveSearch(DynamicCurveSearch):
    """Use one signed chart per modulus, with optional full parity composition.
    For probable prime parents roots differ at most by sign if actually prime.
    Composite inputs can yield different proposals; no acceptance relies on it.
    """
    def __init__(self,backend,stats,compose=True,character=True,cross_chart=True):
        super().__init__(backend,stats,enabled=False);self.charts={};self.bases={};self.use_character=character
        native=lru_cache(maxsize=2048)(self._sqrt);known={}
        @lru_cache(maxsize=2048)
        def transformed(a,n):
            sf=ROOT_PARAMETERS.get(a) if cross_chart or a<0 else None
            if sf is None:return native(a,n)
            self.stats['cm_root_requests' if a<0 else 'class_root_requests']+=1
            calls='cm_kernel_calls' if a<0 else 'class_kernel_calls'
            s,f=sf;row=known.setdefault(n,{})
            if gcd(f,n)!=1:
                before=native.cache_info().misses;r=native(a,n);self.stats[calls]+=native.cache_info().misses-before;return r
            if s not in row:
                if character and self.chart(n).character(a)==-1:
                    self.stats['character_root_exclusions']+=1;row[s]=None
                else:
                    use_basis=compose is True or (compose=='class' and a>0)
                    if use_basis and n not in self.bases:
                        self.bases[n]=RootBasis(n,stats)
                        for old,r0 in row.items():
                            if r0 is not None:self.bases[n].insert(old,r0)
                    basis=self.bases.get(n);r=basis.derive(s) if use_basis else None
                    if a>0 and r is not None:self.stats['class_root_compositions']+=1
                    if r is None:
                        before=native.cache_info().misses;r=native(s,n);self.stats[calls]+=native.cache_info().misses-before
                        if r is not None and basis is not None:basis.insert(s,r)
                    row[s]=r
            else:self.stats['root_reuses']+=1
            if a>0 and row[s] is not None:self.stats['class_root_successes']+=1
            r=row[s]
            if r is None:return None
            z=f*r%n
            if z*z%n!=a%n:raise ArithmeticError('bad transformed root')
            return z
        self.sqrt=transformed
    def chart(self,n):
        if n not in self.charts:self.charts[n]=CharacterChart(n,self.stats)
        return self.charts[n]
    def signs(self,n,ds):
        return {D:self.chart(n).character(-(-D//4 if D%4==0 else -D)) for D in ds}
    @lru_cache(maxsize=8192)
    def descent(self,target,r):
        self.stats['descent_unique']+=1
        a,b=target,r
        while b and b*b>target:a,b=b,a%b
        return b
    def orders(self,n,D):
        if n<5 or n%2==0 or D not in DISCRIMINANTS:return ()
        d=-D//4 if D%4==0 else -D;z=self.sqrt(-d,n)
        if z is None:return ()
        traces=set()
        for target in ((n,) if D%4==0 else (n,4*n)):
            roots={z,n-z}
            if target==4*n:roots={r+k*n for r in roots for k in range(4) if (r+k*n)%2}
            roots={r for r in roots if 0<r<target};self.stats['descent_original']+=len(roots)
            roots={min(r,target-r) for r in roots};self.stats['descent_actual']+=len(roots)
            for r in roots:
                b=self.descent(target,r)
                if not b:continue
                v2,rem=divmod(target-b*b,d)
                if rem or v2<0:continue
                v=isqrt(v2)
                if v*v!=v2:continue
                t=b if target==4*n else 2*b;traces.update((t,-t))
                if D==-4:traces.update((2*v,-2*v))
                if D==-3:
                    vv=v if target==4*n else 2*v
                    for u in (t+3*vv,t-3*vv):
                        if u%2==0:traces.update((u//2,-u//2))
        return tuple(sorted(n+1-t for t in traces if n+1-t>0))


def neighbor_support(qs,levels,stats):
    """Transpose a batch of child q rows into one common prime-support chart.
    All actual q±1 values are recovered exactly, including overlaps.
    """
    qs=sorted(set(qs));P=levels[-1][0]
    if not qs:return {}
    hs=[q*q-1 for q in qs];G=gcd(P,prod(hs));stats['neighbor_batch_roots']+=1
    stats['neighbor_batch_children']+=len(qs)
    out={}
    for q,h in zip(qs,hs):
        g=gcd(G,h)
        for v in (q-1,q+1):out[v]=gcd(g,v)
    return out
