"""Derived number-theory combinations of अङ्कपाश, अपवर्तन, वर्गमूल,
संवर्ग–अन्तर, छन्दश्चिति and चक्रवाल. See research/PRIME_FACTOR_CONSTRUCTIONS.md.

These are new mathematical deductions, not historical Sanskrit prime algorithms.
The tree is an editorial data structure, not a source-text procedure. It uses
only candidate products, division, mutual division and comparison; no prime
list is required. Existing native operations are reused unchanged.
"""
from dataclasses import dataclass
from .roots import square_root
from .kuttaka import mutual_divisor
from .chakravala import chakravala

@dataclass(frozen=True)
class CandidateTree:
    """Immutable, ascending candidate leaves with balanced product levels.

    levels[0] is the candidate row (padding ones only at the end); each
    subsequent level multiplies adjacent pairs. The root covers every prime
    up to floor sqrt(maximum), but construction does not determine primality.
    Only instances returned by build_candidate_tree are trusted by queries.
    """
    maximum: int
    bound: int
    levels: tuple


def build_candidate_tree(maximum):
    """Build a 2/3/5-screened product tree, excluding 2,3,5 themselves.

    Small factors are handled separately on query. For any composite n<=maximum,
    its least prime factor is either 2,3,5 or one of these candidate leaves.
    Composite leaves are deliberately retained; no prime generation is used.
    A one-only tree represents an empty candidate row. Native digit-wise root
    supplies the bound. Storage is smaller than keeping every growing prefix,
    but still scales with the bound; not a scalable arbitrary-size prime oracle.
    """
    if type(maximum) is not int or maximum<2:
        raise ValueError('integer maximum>=2 required')
    b=square_root(maximum).root
    vals=[k for k in range(7,b+1,2) if k%3 and k%5]
    size=1
    while size<len(vals): size*=2
    vals+= [1]*(size-len(vals))
    levels=[tuple(vals)]
    while len(vals)>1:
        vals=[vals[i]*vals[i+1] for i in range(0,len(vals),2)]
        levels.append(tuple(vals))
    return CandidateTree(maximum,b,tuple(levels))


def tree_factor(n, tree, *, least=False):
    """None for prime, otherwise a proper divisor, for 2<=n<=tree.maximum.

    When least=True always return the smallest prime factor. Default may
    return a composite proper divisor. Use fixed root product for all queries,
    independent of n's individual root. If gcd equals n, descend to the first
    nonunit leaf, which must be prime: its smaller prime factors would have
    already occurred otherwise. If that leaf equals n, n is prime. This also
    handles primes at or below the global bound without a false rejection.
    A trusted, complete tree built by build_candidate_tree is required.
    """
    if type(n) is not int or not 2<=n<=tree.maximum:
        raise ValueError('integer within prepared range required')
    for p in (2,3,5):
        if n%p==0: return None if n==p else p
    g=mutual_divisor(n,tree.levels[-1][0])
    if g==1:return None
    if g<n and not least:return g
    idx=0
    # At each level choose the left subtree if it shares a nonunit divisor.
    for level in reversed(tree.levels[:-1]):
        idx*=2
        if mutual_divisor(g,level[idx])==1:idx+=1
    p=mutual_divisor(g,tree.levels[0][idx])
    return None if p==n else p


def tree_factorization(n, tree):
    """Return the sorted complete prime factorization, preserving multiplicity.

    Recursively divide by exact factors; no probable-prime leaves. Use the
    same trusted tree to classify every smaller cofactor. Iterative stack
    avoids recursion limits. E.g. 341 -> (11,31).
    """
    if type(n) is not int or not 2<=n<=tree.maximum:
        raise ValueError('integer within prepared range required')
    todo=[n]; out=[]
    while todo:
        x=todo.pop(); p=tree_factor(x,tree)
        if p is None:out.append(x)
        else:todo.extend((p,x//p))
    return tuple(sorted(out))


def selection_failure(n,tree):
    """Derived shortcut for first nondivisible selection count C(n,k).

    The first k<=floor sqrt(n) with n not dividing C(n,k) is the least prime
    factor p, and C(n,p) mod n = n/p. Return (p,n//p), or None for prime.
    This computes the consequence without constructing huge coefficients.
    It reuses exact least-factor search, so is NOT an independent faster
    primality algorithm. The derivation is documented in the dossier.
    """
    p=tree_factor(n,tree,least=True)
    return None if p is None else (p,n//p)

_SQUARE_RESIDUES=tuple((m,frozenset(a*a%m for a in range(m))) for m in (64,63,65))


def near_square_factor(n, span=64):
    """AB 2.24-derived difference-of-squares search in a bounded interval.

    Search a from ceil sqrt(n) to ceil sqrt(n)+span-1, using only the parity
    compatible with odd n and three necessary square-residue filters.
    Returns (proper factor or None, candidate checks, exact root checks).
    Even n>2 returns 2. Failure is INCONCLUSIVE, not a primality proof.
    Trivial factor 1 is excluded. Filters are derived optimizations.
    """
    if type(n) is not int or n<2 or type(span) is not int or span<1:
        raise ValueError('integer n>=2 and positive search span required')
    if n%2==0:return (None if n==2 else 2),0,0
    r=square_root(n); start=r.root+bool(r.remainder); end=start+span
    # n mod 4 = 1 requires odd a; n mod 4 = 3 requires even a.
    a=start+int(start%2 != (1 if n%4==1 else 0))
    d=a*a-n; checks=roots=0
    while a<end:
        checks+=1
        if all(d%m in vals for m,vals in _SQUARE_RESIDUES):
            roots+=1; b=square_root(d)
            if b.remainder==0:
                f=a-b.root
                return (f if 1<f<n else None),checks,roots
        d+=4*a+4; a+=2
    return None,checks,roots


def cyclic_factor_evidence(n, max_steps=100):
    """Compare completed वर्गप्रकृति unit solution with intermediate states.

    Return (final factor, any state factor, state count, final x bit length,
    composed_negative_one). For each exact state x²−ny²=k, common divisors
    of x or |k| with n can yield proper factors. The final unit solution
    gives common divisors of x−1 and x+1. All factors are independently
    checked. Existing solver runs fully first; this is postprocessing, not
    an early-stop speed claim. Solver errors propagate; missing factors
    are inconclusive. Squares and invalid inputs are rejected by solver.
    """
    result=chakravala(n,max_steps=max_steps); x=result.solution.x
    def proper(z):
        if z==0:return None
        g=mutual_divisor(n,abs(z)); return g if 1<g<n else None
    final=proper(x-1) or proper(x+1)
    state=next((f for s in result.states for z in (s.x,s.k) if (f:=proper(z)) is not None),None)
    return final,state,len(result.states),x.bit_length(),result.composed_negative_one
