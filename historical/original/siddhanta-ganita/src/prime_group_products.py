"""Derived higher-level वर्गान्तर products and श्रेढी differences.
Not a source-text prime algorithm. See research/PRIME_GROUP_PRODUCTS.md.
All candidate coverage and factor claims are exact within the prepared bound.
"""
from dataclasses import dataclass
from .roots import square_root
from .kuttaka import mutual_divisor
from .prime_square_screen import RESIDUES, SMALL


def group_offset_squares(blocks):
    """Pair the 8*blocks candidates about the centre of 30*blocks integers.
    Return squares of positive distances from that centre; 4*blocks terms.
    Block count is a positive integer. Offsets are reusable across all groups.
    """
    if type(blocks) is not int or blocks<1: raise ValueError('positive integer blocks')
    c=15*blocks
    return tuple((c-30*k-r)**2 for k in range(blocks) for r in RESIDUES if 30*k+r<c)


def group_polynomial(blocks):
    """Coefficients (constant first) of product(q-offset²), by successive
    multiplication of linear factors. Derived exact polynomial, degree 4m.
    No prime table or intermediate 30-block products needed.
    """
    coeff=[1]
    for d in group_offset_squares(blocks):
        nxt=[0]*(len(coeff)+1)
        for i,v in enumerate(coeff): nxt[i]-=d*v; nxt[i+1]+=v
        coeff=nxt
    return tuple(coeff)


def group_product(start_block, blocks, method='paired'):
    """Product of all coprime-to-30 candidates in m complete consecutive
    blocks starting at block k, including neutral 1. k>=0, m>=1.
    Paired: product of 4m square differences. Horner: reusable polynomial
    evaluated at the centre square. Both are derived representations.
    """
    if type(start_block) is not int or start_block<0: raise ValueError('nonnegative integer start')
    q=(30*start_block+15*blocks)**2
    if method=='paired':
        v=1
        for d in group_offset_squares(blocks):v*=q-d
        return v
    if method=='horner':
        v=0
        for a in reversed(group_polynomial(blocks)):v=v*q+a
        return v
    raise ValueError('unknown method')


def group_product_row(blocks, count, method='paired'):
    """Return count complete consecutive grouped products from block zero.
    Each group contains m 30-blocks. The paired and Horner methods reuse
    offsets/coefficients and update the centre square by an arithmetic
    difference. 'differences' uses a degree-8m finite-difference row:
    initial 8m+1 polynomial samples, then additions only per new group.
    For short rows, only required samples are computed. No asymptotic
    sublinear product construction is asserted; exact output grows rapidly.
    """
    offsets=group_offset_squares(blocks)
    if type(count) is not int or count<0:raise ValueError('nonnegative integer count')
    if method not in ('paired','horner','differences'):raise ValueError('unknown method')
    if not count:return ()
    step=30*blocks; x=15*blocks; q=x*x
    vals=[]
    if method=='horner':coeff=group_polynomial(blocks)
    samples=min(count,8*blocks+1) if method=='differences' else count
    for _ in range(samples):
        if method=='horner':
            v=0
            for a in reversed(coeff):v=v*q+a
        else:
            v=1
            for d in offsets:v*=q-d
        vals.append(v)
        q+=2*step*x+step*step;x+=step
    if method=='differences' and samples<count:
        # A forward difference tableau using the last value of each order.
        row=vals[:]; last=[row[-1]]
        while len(row)>1:
            row=[b-a for a,b in zip(row,row[1:])];last.append(row[-1])
        for _ in range(samples,count):
            for j in range(len(last)-2,-1,-1):last[j]+=last[j+1]
            vals.append(last[0])
    return tuple(vals)


@dataclass(frozen=True)
class GroupProductTree:
    """Ascending grouped leaves, neutral padding and exact square bound."""
    maximum:int
    bound:int
    blocks:int
    levels:tuple


def build_group_product_tree(maximum, blocks=4, method='paired'):
    """Construct exact grouped tree covering candidates <= floor sqrt(maximum).
    Full groups are computed directly, without individual 30-block products.
    A final partial group is built from complete 30-blocks and clipped residues;
    neutral padding never introduces a divisor. No known prime list required.
    """
    if type(maximum) is not int or maximum<2:raise ValueError('integer maximum>=2')
    group_offset_squares(blocks)
    b=square_root(maximum).root; width=30*blocks
    full=(b+1)//width
    vals=list(group_product_row(blocks,full,method))
    if full*width<=b:
        start=full*width; v=1; x=start+15; q=x*x
        while start+29<=b:
            v*=(q-196)*(q-64)*(q-16)*(q-4)
            q+=60*x+900;x+=30;start+=30
        for r in RESIDUES:
            if start+r<=b:v*=start+r
        vals.append(v)
    size=1
    while size<len(vals):size*=2
    vals.extend([1]*(size-len(vals)));levels=[tuple(vals)]
    while len(vals)>1:
        vals=[vals[i]*vals[i+1] for i in range(0,len(vals),2)];levels.append(tuple(vals))
    return GroupProductTree(maximum,b,blocks,tuple(levels))


def grouped_factor(n,tree,*,least=False):
    """None for prime or an exact proper divisor. For a trusted complete
    grouped tree, first nonunit group then first dividing candidate returns
    least prime factor. Direct division at leaf is an editorial optimization:
    the smallest prime dividing n occurs before every composite multiple of it.
    A fixed tree may contain n itself; only return None on that leaf if no
    smaller divisor is found. No residue-only prime claim is made.
    """
    if type(n) is not int or not 2<=n<=tree.maximum:raise ValueError('integer within prepared range')
    p=SMALL[n%30]
    if p:return None if p==n else p
    g=mutual_divisor(n,tree.levels[-1][0])
    if g==1:return None
    if g<n and not least:return g
    idx=0
    for row in reversed(tree.levels[:-1]):
        idx*=2
        if mutual_divisor(g,row[idx])==1:idx+=1
    for k in range(idx*tree.blocks,(idx+1)*tree.blocks):
        for r in RESIDUES:
            d=30*k+r
            if d==1:continue
            if d>tree.bound:raise ArithmeticError('inconsistent trusted grouped tree')
            if g%d==0:return None if d==n else d
    raise ArithmeticError('inconsistent trusted grouped tree')
