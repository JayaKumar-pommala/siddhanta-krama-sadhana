# SC-32-R2-V15 — प्रतिचक्र + बहुचक्र + अभेद

## Reverse dependency mathematical determination

**Status:** Implemented and validated as experimental. Stable default remains V14 small symmetry plus V13 larger symmetry. No new rotational period, no modern reference inside runtime, no persistent rank lookup, no enumeration of all preceding primes. Domain unchanged: $0\le x\le10^{11}$, $1\le N\le4,118,054,813$. The maximum supported prime is 99,999,999,977. These mathematical transformations are contemporary SC research, not claimed as Sanskrit-source theorems.

### 1. Reverse dependency derivation

Let $r=\lfloor\sqrt{x}\rfloor$, $c=\lfloor\sqrt r\rfloor$, and $p_1<\cdots<p_m\le c$ be the prime rows not included in the physical/virtual wheel. The low chart supplies the exact row-dependent count $L_{j-1}(v)$; the high coordinate $H_j(d)$ represents the partially excluded count at $\lfloor x/d\rfloor$ after row $j$. All high coordinates have $d\le r$ and all early primes satisfy $p_j^2\le r\le\lfloor x/d\rfloor$. Define $B_j=L_{j-1}(p_j-1)$. For a required high state:

$$H_j(d)=H_{j-1}(d)-S_{j-1}(d,p_j)+B_j,$$

$$S_{j-1}(d,p_j)=\begin{cases}H_{j-1}(dp_j),&dp_j\le r,\\ L_{j-1}(\lfloor x/(dp_j)\rfloor),&dp_j>r.\end{cases}$$

The V13 symmetric late contraction consumes only the primary high state and the high coordinates of remaining prime denominators through $r$. Therefore set

$$R_m=\{1\}\cup\{q:c<q\le r,\ q\text{ prime and wheel-compatible}\}.$$

The required predecessor set is

$$R_{j-1}=R_j\cup\{dp_j:d\in R_j,\ dp_j\le r\}.$$

This is evaluated from $j=m$ down to 1. New states are not reused during the same reverse row (a separate pending marker enforces this); that would incorrectly include repeated factors in the dependency set. Since each root has at most one prime factor above $c$, and a product of two primes above $c$ exceeds $r$, the closure consists of squarefree wheel-compatible denominators. Every such denominator can be reconstructed by attaching its distinct early factors in decreasing order. This characterizes the closure for the selected recurrence, not a proof of global minimum work across all counting algorithms. The implementation marks composite wheel-compatible coordinates only through $r$ to identify the root basis; it does not sieve to $x$ or to the requested prime.

In forward row $j$, only destinations in $R_j$ are updated. Its high source belongs to $R_{j-1}$ and contains $p_j$, whereas the destinations do not; hence the source is not modified by the same row. The low chart must still be updated sequentially to retain exact row states and final divisor basis for local rank repair. Induction on the row index establishes equality with the retained V13 high states. All omitted seeds are never read in the chosen schedule.

### 2. Implementations

- `reverse`: reverse expansion, nested prefix of coordinate indices, ordinary exact reciprocal division.
- `reverse_bitmap`: sorted bitmap snapshots per early row, set-bit traversal.
- `reverse_cached`: query-local seed quotient stored for each required coordinate; no per-coordinate reciprocal preparation.
- `reverse_bitmap_cached`: both bitmap and shared seed quotient.
- `stable` (default nth route): V14 fixed small symmetry and V13 larger route.

The cached quotient uses $\lfloor x/(dp)\rfloor=\lfloor\lfloor x/d\rfloor/p\rfloor$. The low-source branch implies $d>r/p$, so $x/d<xp/r<(r+2)p$ with $r\le316227$ and $p\le562$; this fits in 32 bits. The primary state is handled separately; stored truncated values for other high-source coordinates are never used in the low-source branch. The high count still uses arithmetic modulo $2^{32}$, with the final count uniquely lifted within the existing domain. Small positions with no sufficiently large early-row region delegate to V14. Bounded local rank repair is unchanged, with exact V9 fallback if necessary. No numerical extension is attempted.

The existing dense high buffer remains allocated so coordinate lookup stays compatible with the low map and V13 tail. V15 initializes only required high seeds and updates only required row states; it does **not** yet pack those states into a smaller physical high buffer. Bitmap snapshots add storage. The retained low map and low states are necessary for current exact correction.

### 3. Maximum-domain counting example

At $x=10^{11}$, using wheel 9,699,690 with virtual row 23, the closure has 27,192 roots and 24,098 additional dependencies: 51,290 of 51,728 high states are required; 438 (0.85%) are omitted. Exact output is 4,118,054,813. On the initial matched count check V13 used 8,454,415 counted contributions and V15 used 6,649,965. The distinct roots and dependencies are not cached across queries.

### 4. Fresh rank benchmark

Seed 32153179; 111 arbitrary ranks in six groups; five rotated warm rounds, sum of group median batch query times. Small groups deliberately delegate to the same V14 stable path in every profile; their differences are timing variability. Larger queries use matching wheel thresholds and virtual row choices. Every returned prime agreed across all five modes and both independent Lehmer endpoints. All five modes needed 113 complete count calls for 111 requests, with 110 single-chart requests and one three-chart fallback. Timing excludes independent validation and stats collection; immutable wheel construction excluded.

| Rank group | Queries | V14_stable | reverse | reverse_bitmap | reverse_cached | reverse_bitmap_cached |
|---|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.03317 | 0.03528 | 0.03472 | 0.03865 | 0.03484 |
| medium | 50 | 0.19795 | 0.17956 | 0.16491 | 0.16243 | 0.16920 |
| large | 16 | 1.76295 | 1.97751 | 1.87190 | 1.59277 | 1.75937 |
| very_large | 8 | 6.37552 | 7.24127 | 7.68692 | 7.08537 | 6.68639 |
| extended | 4 | 8.44091 | 9.92153 | 10.91256 | 8.87530 | 9.45565 |
| upper | 3 | 18.45098 | 27.20669 | 28.17658 | 20.65733 | 22.44935 |
| Total ms | 111 | 35.26148 | 46.56185 | 48.84759 | 38.41185 | 40.55480 |

All reverse modes eliminate 4,754,357 counted updates (19.10%). Planning separately performs 126,507 scans and 104,064 composite marks. There are 134,260 roots, 96,773 added dependencies and 2,184 omitted initial high seeds on reverse-planned calls. The best reverse profile is 8.93% slower overall; retain V14 stable. Peak counted storage (bytes): V14_stable 1,740,248, reverse 1,912,924, reverse_bitmap 2,391,388, reverse_cached 1,741,116, reverse_bitmap_cached 2,219,580. These are instrumented allocations, not process RSS.

### 5. Validation and pending work

`validation.json` records the executed tests. Five V15 tests and 45 documentation checks passed. Full rank-family regression reached its 15-second limit (exit 124); no pass is asserted. Full integrated suite not run. Actual primecount/primesieve absent on a fresh availability check; LMO, Deléglise–Rivat and Gourdon comparison remains pending. No modern performance figures inferred from other implementations. Next investigation: eliminate repeated early-state source computations with quotient-run intervals and low-row reuse, rather than simply adding planning metadata. The reverse closure is exact for this recurrence but cannot omit most initial seeds. Changing the recurrence itself is the likely route to larger gains. Preserve all prior versions.

### 6. Reproduce

```sh
make -C native rank rank-reference
PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank2_v15.py' -q
PYTHONPATH=. python tools/benchmark_sc32_rank2_v15.py
PYTHONPATH=. python tools/benchmark_sc32_rank2_v15_external.py
python tools/check_documentation_examples.py
```

```python
from src.siddhanta_cakra.rank2_v15 import Rank2V15
m=Rank2V15()
print(m.nth(123456789)) # stable default
print(m.nth(123456789, strategy='reverse_cached', stats=True))
m.close()
```
