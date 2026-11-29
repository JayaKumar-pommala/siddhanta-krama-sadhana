# SC-32-R2-V16 — लय + सम्बन्ध + अभेद + प्रतिचक्र

## Scope and decision
Bidirectional mathematical dependency recurrence contraction: forward smallest-factor lifetimes meet reverse output requirements. The default remains V14 stable, which uses V14 fixed-coordinate symmetry for small ranks and V13 for larger ranks. Five V16 experimental profiles are implemented; sorted split buckets are the fastest V16 profile on both workloads but not an overall improvement over stable. Modern algorithms remain independent references. No historical attribution or new prime theorem is asserted. No remote repository publication.

## Exact derivation
Let $r=\lfloor\sqrt{x}\rfloor$, $c=\lfloor\sqrt r\rfloor$, and $p_1<\cdots<p_m\le c$ be early primes not excluded by the effective wheel. The chart coordinates are wheel-compatible positive integers $d\le r$. For high count state $H_j(d)$ after row $p_j$ and low state $L_j(v)$, the early recurrence is

$$H_j(d)=H_{j-1}(d)-S_{j-1}(d,p_j)+L_{j-1}(p_j-1),$$
$$S_{j-1}(d,p)=\begin{cases}H_{j-1}(dp),&dp\le r\\ L_{j-1}(\lfloor x/(dp)\rfloor),&dp>r.\end{cases}$$

All early rows satisfy $p^2\le r$, so $dp^2\le r^2\le x$ for every $d\le r$; the update is active. Final high roots for V13's symmetric tail are $R_m=\{1\}\cup\{q:c<q\le r,\ q\text{ prime and wheel-compatible}\}$. V15 recursively expands $R_{j-1}=R_j\cup\{dp_j:d\in R_j,dp_j\le r\}$. V16 uses instead the closed description

$$R_j=\{d\le r:\gcd(d,W)=1,\ d\text{ squarefree},\ \gcd(d,\prod_{i=1}^{j}p_i)=1\}.$$

Here $W$ denotes the effective physical and virtual wheel; the product is not constructed at runtime. Proof: no denominator can contain two prime factors greater than $c$, including repeated factors, because $(c+1)^2>r$. Every squarefree denominator factors uniquely as distinct early factors and a terminal root (1 or one prime greater than $c$). Backward expansion attaches early factors in decreasing row order, and cannot attach the same prime twice. Conversely, every allowed factorization can be reached by that expansion with all partial products at most $r$. Thus the forward squarefree/SPF classification equals the backward closure at every row. This is a finite arithmetic identity, not an independent primality theorem. The high source of a destination in $R_j$ belongs to $R_{j-1}$ and is not overwritten in row $j$. Low updates remain the original sequential recurrence.

Define lifetime $\ell(d)=\min\{i:p_i\mid d\}$, or $m+1$ if no early factor divides $d$. Then $d\in R_j\iff d\in R_0\land \ell(d)>j$. Bucket $B_k=\{d\in R_0:\ell(d)=k\}$; $R_j=\bigcup_{k>j}B_k$. Runtime encoding uses zero for terminal roots. The active prefix consists of terminal roots followed by buckets $m,m-1,\ldots,j+1$. Each bucket is sorted by denominator; prefix length is $|R_j|$. This replaces V15's repeated backward dependency scans with forward factor marking and two full coordinate passes (histogram and scatter). An envelope variant includes squareful denominators as a safe superset; no exact root is lost, but extra work is performed.

## लय — shared correction streams
For each sorted bucket and row $p$, split at $d\le\lfloor r/p\rfloor$. High-source and low-source subloops have no per-cell branch distinguishing source type. The split position is found by binary search of the sorted coordinates, not binary search for the Nth prime. For low-source states, $Q_d=\lfloor x/d\rfloor$ and $\lfloor x/(dp)\rfloor=\lfloor Q_d/p\rfloor$. When $dp>r$, $Q_d< xp/r$ (where $xp=x\cdot p$), which is below $2^{32}$ in this configured domain ($r\le316227,p\le562$; $x<(r+1)^2$). Only low-source states consume the 32-bit seed quotient. The main state is stored modulo $2^{32}$ as in V13; final count is below $2^{32}$ by the fixed verified domain limit. A grouped variant remembers the previous mapped low count and correction value; repeated-value checks are slower in practice. An uncached variant uses original coordinate reciprocals. The symmetric tail and exact bounded rank repair remain unchanged. The preserved fallback is invoked if correction fails; no guarantee of one chart for all ranks.

## Profiles
- `bidirectional`: squarefree lifetime buckets, cached quotient, per-coordinate source branch.
- `bidirectional_envelope`: same but retains squareful denominator states.
- `bidirectional_grouped`: caches repeated mapped low-source corrections.
- `bidirectional_uncached`: no cached seed quotient.
- `bidirectional_split`: squarefree lifetime buckets with split high/low loops.
- `stable`: inherited V14 stable; default. Explicit experimental profiles support the original API wheel/extra controls. Benchmark delegates ranks <=100000 to stable for every experimental profile, so timings there are wrapper/noise differences, not algorithmic gains.

## Benchmark
Two independently seeded workloads (111 ranks each, seeds 32163181 and 32163183); seven rotated warm timing rounds; small groups repeated inside timer; stats and endpoint checks outside timing. No concurrent test process in the retained timing runs. The earlier concurrent exploratory run is not used as performance evidence. Timing sums are sums of group medians; no confidence intervals. Each returned prime checked with independent Lehmer at $p,p-1$. All 222 query occurrences and all profiles agree. All used one complete count in these samples.

| Profile | Exploration ms | Confirmation ms |
|---|---:|---:|
| V14_stable | 37.335898 | 32.398890 |
| reverse_cached | 43.025590 | 37.481224 |
| bidirectional | 42.465468 | 39.463411 |
| bidirectional_envelope | 42.321049 | 36.903592 |
| bidirectional_grouped | 62.070640 | 56.454107 |
| bidirectional_uncached | 50.432230 | 42.820181 |
| bidirectional_split | 38.308659 | 33.412118 |

| Confirmation group | Queries | V14 stable ms | V15 reverse cached ms | V16 split ms |
|---|---:|---:|---:|---:|
| small | 30 | 0.032502 | 0.038798 | 0.039040 |
| medium | 50 | 0.188968 | 0.189952 | 0.185773 |
| large | 16 | 2.092942 | 2.071739 | 1.915441 |
| very_large | 8 | 4.382710 | 4.633258 | 4.073346 |
| extended | 4 | 6.014061 | 6.627191 | 5.809999 |
| upper | 3 | 19.687707 | 23.920285 | 21.388519 |

## Counted operations (confirmation)
| Metric | Stable | V15 reverse cached | V16 split |
|---|---:|---:|---:|
| calls | 111 | 111 | 111 |
| updates | 24,578,234 | 19,700,923 | 19,700,923 |
| roots | 0 | 133,950 | 133,950 |
| dependencies | 0 | 96,649 | 96,649 |
| omitted_seeds | 0 | 2,174 | 2,174 |
| dependency_scans | 0 | 126,269 | 465,546 |
| basis_marks | 0 | 104,089 | 128,443 |
| early_rows | 0 | 975 | 975 |
| seed_cells | 465,546 | 463,372 | 463,372 |
| symmetric_terms | 931,239 | 931,239 | 931,239 |

`dependency_scans` in V16 counts the two full coordinate passes; in V15 it counts backward expansion candidate visits, so they are not identical kinds of work. `basis_marks` counts factor and square-factor marking attempts, including repeated marks. `updates` counts high/low destinations and contracted late correction contributions, not all instructions. Split-search comparisons are not counted by this statistic. The grouped variant does not reduce destination updates. Peak counted chart allocation (not RSS, excludes persistent wheels and allocator overhead) is reported in raw JSON; planning peak is a conservative accounting estimate. Dense backing storage retained. The retained benchmarks show that split buckets improve on V15, not on stable overall.

## Validation and reproduction
```
make -C native rank rank-reference
PYTHONPATH=. python -m unittest discover -s tests -p test_sc32_rank2_v16.py -q
PYTHONPATH=. python tools/benchmark_sc32_rank2_v16.py --seed 32163183
PYTHONPATH=. python tools/check_documentation_examples.py
python tools/benchmark_sc32_rank2_v16_external.py
```
Six new tests pass, including explicit reverse-set vs forward-lifetime identities for 12 chart/wheel combinations and all their early rows, bounded sieve checks, independent large counts and rank endpoints. Maximum count 4,118,054,813 at x=10^11; maximum rank returns 99,999,999,977. Broad regression and full integrated suite not rerun. Primecount/primesieve absent; external harness records absence rather than surrogate timings. No expanded numerical domain or enlarged physical wheel. No precomputed Nth-prime answers. All earlier source files preserved except additive include/build and documentation registration changes.

## Further investigation
Use contiguous forward correction intervals intersected with lifetime buckets (possibly compressed bit masks or run boundaries) to reuse quotient *calculations*, not merely values. Keep the stable route unless independent benchmarks confirm a net improvement. External optimized primecount remains outstanding.
