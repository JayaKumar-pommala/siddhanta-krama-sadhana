"""Cycle 14: derived polynomial shared evaluation of square-block products.

This is an independent computational extension, NOT an attested Sanskrit
primality procedure. The source-based operations are retained separately in
Cycles 09–13. Carry-free positional packing uses Python big-integer arithmetic
as an implementation accelerator; it is not a new Sanskrit source rule.
All polynomial coefficients are residues in Z/NZ; monic division and Newton
reversal require no modular inverses and work also for composite N.
See research/PRIME_MULTIPOINT_PRODUCTS.md for proof and benchmark scope.
"""
from .roots import square_root
from .kuttaka import mutual_divisor
from .prime_square_screen import RESIDUES, SMALL
from .prime_group_products import group_offset_squares
from .prime_modular_products import _first_divisor


def _trim(a):
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a


def _mul(a,b,n):
    """Exact convolution mod n by schoolbook or carry-free positional packing."""
    if min(len(a),len(b))<=8:
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): c[i+j]+=x*y
        return [v%n for v in c]
    # All coefficients reduced to 0..N-1. No digit in the convolution can
    # reach the byte-aligned packing base; there is no inter-digit carry.
    width=( (min(len(a),len(b))*(n-1)**2).bit_length()+7)//8
    aa=int.from_bytes(b''.join(v.to_bytes(width,'little') for v in a),'little')
    bb=int.from_bytes(b''.join(v.to_bytes(width,'little') for v in b),'little')
    raw=(aa*bb).to_bytes(width*(len(a)+len(b)-1),'little')
    return [int.from_bytes(raw[i:i+width],'little')%n for i in range(0,len(raw),width)]


def _linear_product(roots,n):
    if not roots:return [1]
    if len(roots)==1:return [(-roots[0])%n,1]
    h=len(roots)//2
    return _mul(_linear_product(roots[:h],n),_linear_product(roots[h:],n),n)


def _inverse_series(f,k,n):
    """Truncated reciprocal of a polynomial with constant coefficient 1."""
    g=[1]
    while len(g)<k:
        t=min(k,2*len(g))
        fg=_mul(f[:t],g,n)[:t]
        correction=[(-x)%n for x in fg]
        correction[0]=(correction[0]+2)%n
        g=_mul(g,correction,n)[:t]
        g += [0]*(t-len(g))
    return g


def _monic_rem(a,b,n):
    """Return remainder on division by monic b, without modular inverses."""
    d=len(b)-1
    if d==0:return [0]
    if len(a)<=d:return a
    if d<=12 or len(a)-d<=8:
        a=a[:]
        for j in range(len(a)-1,d-1,-1):
            v=a[j]
            if v:
                for i in range(d):a[j-d+i]=(a[j-d+i]-v*b[i])%n
        return _trim(a[:d])
    k=len(a)-d
    ar=a[::-1][:k]; br=b[::-1]
    qr=_mul(ar,_inverse_series(br,k,n),n)[:k]
    qr += [0]*(k-len(qr))
    qb=_mul(qr[::-1],b,n)
    return _trim([(a[i]-qb[i])%n for i in range(d)])


def _point_tree(points,n):
    if len(points)==1:return ([(-points[0])%n,1],None,None)
    h=len(points)//2
    left=_point_tree(points[:h],n); right=_point_tree(points[h:],n)
    return (_mul(left[0],right[0],n),left,right)


def _evaluate_tree(a,tree,n,out):
    b,left,right=tree
    a=_monic_rem(a,b,n)
    if left is None:out.append(a[0]);return
    _evaluate_tree(a,left,n,out);_evaluate_tree(a,right,n,out)


def polynomial_values(coefficients,points,modulus):
    """Evaluate a polynomial (constant coefficient first) at many points.

    Build a tree of monic products (X-point), pass remainders down the tree.
    Valid for integer modulus >=2 even when points repeat or differences are
    nonunits. Empty point set returns empty tuple. Uses exact convolution;
    no floating transforms, field-only interpolation, or modular division.
    """
    if type(modulus) is not int or modulus<2:raise ValueError('integer modulus >=2')
    a=list(coefficients); pts=list(points)
    if not a or any(type(v) is not int for v in a+pts):raise ValueError('integer coefficients and points required')
    if not pts:return ()
    n=modulus; a=_trim([x%n for x in a]);pts=[x%n for x in pts]
    out=[]; _evaluate_tree(a,_point_tree(pts,n),n,out)
    return tuple(out)


def balanced_group_blocks(bound):
    """Choose m near sqrt((B+1)/120), balancing 4m degree and B/(30m) points.

    A planning heuristic derived from Cycle 12 dimensions, not a guarantee
    of fastest wall-clock time. Uses the existing exact integer root.
    """
    if type(bound) is not int or bound<0:raise ValueError('nonnegative integer bound')
    return max(1,square_root((bound+1)//120).root)


def shared_group_residues(start_block,blocks,count,modulus):
    """Evaluate G_m(k+j*m) mod N for j=0..count-1 using ONE polynomial.

    Construct degree-4m polynomial ∏(Q-d²); evaluate at each centre square
    using the monic remainder tree. No direct 4m-factor scan per point.
    Returns the complete group residues in ascending interval order.
    """
    if type(start_block) is not int or start_block<0 or type(blocks) is not int or blocks<1 or type(count) is not int or count<0 or type(modulus) is not int or modulus<2:
        raise ValueError('invalid group interval or modulus')
    if count==0:return ()
    n=modulus; off=group_offset_squares(blocks)
    f=_linear_product([v%n for v in off],n)
    x=(30*start_block+15*blocks)%n; h=(30*blocks)%n; q=x*x%n; h2=h*h%n
    pts=[]
    for _ in range(count):
        pts.append(q); q=(q+2*h*x+h2)%n; x=(x+h)%n
    out=[]; _evaluate_tree(f,_point_tree(pts,n),n,out)
    return tuple(out)


def _tail_product(n,start,b):
    acc=1
    for k in range(start//30,b//30+1):
        for r in RESIDUES:
            d=30*k+r
            if d>b:break
            if d>=start:acc=acc*(d%n)%n
    return acc


def shared_interval_product(bound,modulus,blocks=None):
    """Product of all coprime-to-30 candidates <= bound, reduced modulo N.

    Full groups evaluated together; a final clipped tail is scanned directly.
    Default width balances degree and point count. Correct for any N>=2,
    any bound>=0 and any positive group width; no prime table required.
    """
    if type(bound) is not int or bound<0 or type(modulus) is not int or modulus<2:raise ValueError('invalid bound or modulus')
    m=balanced_group_blocks(bound) if blocks is None else blocks
    if type(m) is not int or m<1:raise ValueError('positive group width')
    full=(bound+1)//(30*m); acc=1
    for v in shared_group_residues(0,m,full,modulus):acc=acc*v%modulus
    return acc*_tail_product(modulus,full*30*m,bound)%modulus


def shared_factor(n,blocks=None,*,least=False):
    """Exact standalone proper factor (None for prime), no prime list.

    Screen 2,3,5, then perfect squares (unless least=True). Evaluate all
    complete groups via one shared polynomial; inspect gcds in ascending
    order. Replay a nonunit group if gcd=n or least requested. Clip tail
    exactly at floor sqrt(n). The default balanced group size reduces the
    number of separately generated offsets and centre points to O(n^1/4),
    but polynomial arithmetic has its own nonconstant cost. No claim of
    constant-time primality or universal performance superiority.
    """
    if type(n) is not int or n<2 or (blocks is not None and (type(blocks) is not int or blocks<1)):
        raise ValueError('integer n>=2 and positive group width required')
    p=SMALL[n%30]
    if p:return None if p==n else p
    rr=square_root(n); b=rr.root
    if rr.remainder==0 and not least:return b
    m=balanced_group_blocks(b) if blocks is None else blocks
    width=30*m; full=(b+1)//width
    for j,v in enumerate(shared_group_residues(0,m,full,n)):
        g=mutual_divisor(n,v) if v else n
        if g>1:return g if g<n and not least else _first_divisor(n,j*width,(j+1)*width-1)
    v=_tail_product(n,full*width,b);g=mutual_divisor(n,v) if v else n
    if g==1:return None
    return g if g<n and not least else _first_divisor(n,full*width,b)


def adaptive_shared_factor(n,*,least=False,cutoff_bound=100000):
    """Combine early native screens, streaming for small bounds and shared evaluation.

    For non-least requests, test four consecutive square-difference positions
    starting at ceil sqrt(n). Check one initial 30-block group of eight blocks
    before shared evaluation. With least=True, skip square/difference exits
    and preserve the first dividing candidate. Threshold is an empirical
    policy, not a source rule or universally optimal crossover. The shared
    evaluator repeats the first group if the inexpensive precheck is clean.
    """
    from .prime_modular_products import streaming_factor
    if type(n) is not int or n<2 or type(cutoff_bound) is not int or cutoff_bound<0:
        raise ValueError('integer n>=2 and nonnegative cutoff required')
    p=SMALL[n%30]
    if p:return None if p==n else p
    rr=square_root(n);b=rr.root
    if not least:
        if rr.remainder==0:return b
        a=b+1
        # Fast necessary residue check before native square root.
        for _ in range(4):
            diff=a*a-n
            if diff%16 in (0,1,4,9):
                s=square_root(diff)
                if s.remainder==0 and 1<a-s.root<n:return a-s.root
            a+=1
    if b<=cutoff_bound:return streaming_factor(n,8,1,least=least)
    end=min(b,239);v=_tail_product(n,0,end);g=mutual_divisor(n,v) if v else n
    if g>1:return g if g<n and not least else _first_divisor(n,0,end)
    return shared_factor(n,least=least)
