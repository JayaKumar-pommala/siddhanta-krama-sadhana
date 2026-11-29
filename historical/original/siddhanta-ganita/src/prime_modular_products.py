"""Cycle 13: derived शेष–वर्गान्तर products (not a Sanskrit primality verse).

Use the Cycle 12 reflection identity, retaining residues after each product.
Native mutual division and digit-root extraction provide exact factor checks.
No prime list or full integer product of the candidate interval is required.
See research/PRIME_MODULAR_PRODUCTS.md for proofs, scope and benchmarks.
"""
from functools import lru_cache
from .roots import square_root
from .kuttaka import mutual_divisor
from .prime_square_screen import SMALL, RESIDUES
from .prime_group_products import group_offset_squares


@lru_cache(maxsize=16)
def _offsets(blocks):
    return group_offset_squares(blocks)


def _check_modulus(modulus):
    if type(modulus) is not int or modulus < 2:
        raise ValueError('integer modulus >= 2 required')


def _paired(q, offsets, n):
    acc = 1
    for d2 in offsets:
        acc = acc * ((q-d2) % n) % n
        if acc == 0:
            break
    return acc


def _common(n, residue):
    # mutual_divisor accepts positive inputs only. gcd(n,0)=n by division.
    return n if residue == 0 else mutual_divisor(n, residue)


def modular_group_product(start_block, blocks, modulus):
    """Return G_m(k) mod N from 4m paired factors; never form G_m(k).

    All inputs integers: k>=0, m>=1, N>=2. Reduce centre and offset
    differences before accumulation; every product of residues is <N².
    Cached offset squares depend on the group width, not on N or its primes.
    A zero residue is a valid exact result, not an error or a prime result.
    Example: modular_group_product(0, 1, 77) == 0.
    """
    _check_modulus(modulus)
    if type(start_block) is not int or start_block < 0 or type(blocks) is not int or blocks<1:
        raise ValueError('nonnegative start and positive integer block count required')
    x = (30*start_block + 15*blocks) % modulus
    return _paired(x*x % modulus, _offsets(blocks), modulus)


def modular_group_row(start_block, blocks, count, modulus):
    """Yield residues of consecutive nonoverlapping complete groups.

    Update centre square by श्रेढी: q' = q+2hx+h² (mod N), x'=x+h
    (mod N), h=30m. Each emitted value equals the Cycle 12 exact group
    product reduced modulo N. No full product row is stored.
    """
    _check_modulus(modulus)
    if type(start_block) is not int or start_block<0 or type(blocks) is not int or blocks<1 or type(count) is not int or count<0:
        raise ValueError('invalid group interval')
    off=_offsets(blocks); h=(30*blocks)%modulus
    x=(30*start_block+15*blocks)%modulus; q=x*x%modulus
    h2=h*h%modulus
    for _ in range(count):
        yield _paired(q,off,modulus)
        q=(q+2*h*x+h2)%modulus; x=(x+h)%modulus


def modular_group_row_differences(start_block, blocks, count, modulus):
    """Yield the same group residues using Cycle 12 finite differences.

    Initialize at most 8m+1 samples modulo N, then update by additions
    and remainders. Works over composite N as well: uses no modular
    division. State contains O(m) residues, not unreduced group values.
    When count is short, the initialization alone suffices.
    """
    if type(count) is not int or count<0 or type(blocks) is not int or blocks<1:
        raise ValueError('invalid group interval')
    samples=list(modular_group_row(start_block,blocks,min(count,8*blocks+1),modulus))
    yield from samples
    if len(samples)==count:return
    row=samples; last=[row[-1]]
    while len(row)>1:
        row=[(b-a)%modulus for a,b in zip(row,row[1:])];last.append(row[-1])
    for _ in range(len(samples),count):
        for j in range(len(last)-2,-1,-1):last[j]=(last[j]+last[j+1])%modulus
        yield last[0]


def modular_interval_product(bound, modulus, blocks=8):
    """Product modulo N of all coprime-to-30 candidates <= bound.

    Complete groups use paired products and the final incomplete group
    is clipped explicitly. The integer 1 is neutral. No 2,3,5 factors
    included. The accumulator may be zero; no need to multiply further.
    This is a linear coverage procedure, not a sublinear factorial formula.
    """
    _check_modulus(modulus)
    if type(bound) is not int or bound<0 or type(blocks) is not int or blocks<1:
        raise ValueError('invalid interval bound/group size')
    full=(bound+1)//(30*blocks); acc=1
    for v in modular_group_row(0,blocks,full,modulus):
        acc=acc*v%modulus
        if not acc:return 0
    for k in range(full*blocks,bound//30+1):
        for r in RESIDUES:
            d=30*k+r
            if d>bound:break
            acc=acc*(d%modulus)%modulus
            if not acc:return 0
    return acc


def _first_divisor(n,start,end):
    for k in range(start//30,end//30+1):
        for r in RESIDUES:
            d=30*k+r
            if d> end:break
            if d>=start and d>1 and n%d==0:return d
    raise ArithmeticError('nonunit group must contain a candidate divisor')


def streaming_factor(n, blocks=8, batch_groups=1, *, least=False):
    """Exact prime classification (None) or a proper divisor, no prepared tree.

    Check 2,3,5; use native floor sqrt(n), and return root of a square
    immediately unless least=True. Visit only complete groups contained in
    [1, floor sqrt(n)], and clip the final group. Accumulate up to
    batch_groups group residues before a common-divisor check. If nonunit,
    return a proper gcd (unless least=True); if gcd=n or least requested,
    replay the implicated interval with direct division. Ascending traversal
    guarantees the first dividing candidate is the least prime factor.
    No full integer group or interval product, nor prime table is constructed.
    Example: streaming_factor(77) == 7 (or another proper divisor by contract).
    Worst-case visits O(sqrt(n)) candidates; not a new historical algorithm.
    """
    if type(n) is not int or n<2 or type(blocks) is not int or blocks<1 or type(batch_groups) is not int or batch_groups<1:
        raise ValueError('integer n>=2 and positive group/batch sizes required')
    p=SMALL[n%30]
    if p:return None if p==n else p
    rr=square_root(n); b=rr.root
    if rr.remainder==0 and not least:return b
    width=30*blocks; full=(b+1)//width
    start=0; acc=1; count=0
    for j,v in enumerate(modular_group_row(0,blocks,full,n)):
        acc=acc*v%n;count+=1
        if count==batch_groups or acc==0:
            g=_common(n,acc)
            if g>1:
                return g if g<n and not least else _first_divisor(n,start,(j+1)*width-1)
            acc=1; count=0; start=(j+1)*width
    # Last partial group: explicitly check only candidates <= sqrt(n).
    # Do not include the next complete group; doing so could include n itself.
    for k in range(full*blocks,b//30+1):
        for r in RESIDUES:
            d=30*k+r
            if d>b:break
            acc=acc*d%n
    g=_common(n,acc)
    if g==1:return None
    return g if g<n and not least else _first_divisor(n,start,b)
