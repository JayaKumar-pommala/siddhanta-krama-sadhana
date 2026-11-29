# SC-32-R — पूर्णसंयुक्तचक्र: arbitrary Nth-prime determination

## Objective (frozen)
Input arbitrary positive integer N; return the exact Nth prime P(N), not N arbitrary primes and not the first N primes. No prior index-to-prime lookup, no preceding full prime enumeration, no external primality/counting algorithm invoked in SC query. The old SC32 `Purna` primality API is untouched. This is a derived chart experiment: the counting recurrence is mathematically equivalent to established combinatorial prime counting (smallest-prime-divisor exclusion), not a novel closed form, historical Sanskrit theorem, or proof of superiority. The user’s earlier source-first distinction is preserved: derived contemporary mathematics, no Sanskrit attribution. The old SC primality-screening methods alone cannot establish rank.

## Exact mathematics
Let C_j(v) count integers 2..v with no prime divisor among the first j primes, together with the prime rows themselves when they are <=v. Initially C_0(v)=max(v−1,0). After prior rows, the multiples to remove for the next prime p are p*k, with k>=p and k not divisible by smaller primes. Hence for v>=p²:

C_new(v) = C_old(v) − [C_old(floor(v/p)) − C_old(p−1)].

For v<p² the cell does not change. After all prime rows through floor(sqrt(x)), C(x)=pi(x), because every composite <=x has a smallest prime divisor <=sqrt(x). The prime row p can be recognized by C_old(p)−C_old(p−1)=1. This constructs only a small divisor basis, never the list of primes through x.

For a wheel W=30,210,2310, initialize using the exact coprime count including the retained wheel primes, C(v)=floor(v/W)*phi(W)+prefix(v mod W)−1+number of wheel primes <=v for v>=1 (v=0 is separate). It is the same exclusion rule, grouped into a periodic chart. Since floor(floor(x/i)/p)=floor(x/(ip)), the state space consists of low values 1..sqrt(x) and quotient cells floor(x/i), i<=sqrt(x). Store two arrays; update high cells in ascending i (descending quotient), then low cells in descending v. Equal quotient groups share a subtraction. Chart space O(sqrt(x)); not a full range sieve. Wheel size controls constant-factor work, not an asymptotic breakthrough.

## Rank recovery
Use the input bit length only to choose a starting numeric probe; grow if needed. Use exact count comparisons to bracket N. Integer interpolation or a secant step chooses the next probe; periodically bisect to prevent stagnation. Once pi(x)=N, recover the largest prime <=x by exact local divisor checks against the chart’s already computed basis through sqrt(x). This is exact because the largest prime at or below x has index pi(x). It does not enumerate prior primes; it may examine a few nearby odd integers. No previous query results are reused. `Rank.nth(N)` defaults to wheel 210 / secant. This default is a practical compromise, not a universal optimum.

## Supported domain
Numeric chart x<=100,000,000,000. Both SC32-R and independent native Lehmer count agree pi(100,000,000,000)=4,118,054,813. Thus ranks 1..4,118,054,813 are supported by the exact mathematics and implementation domain, not exhaustively benchmarked. Out-of-range indices raise an error. Rank zero and non-integers rejected. There is no closed-form P(N) discovered.

## Arbitrary index examples
| N | P(N) | Count calls | Local odd checks |
|---:|---:|---:|---:|
| 250 | 1,583 | 3 | 6 |
| 570 | 4,139 | 4 | 3 |
| 71,543 | 903,781 | 5 | 3 |
| 1,782,973 | 28,712,641 | 8 | 1 |
| 72,192,871 | 1,446,531,319 | 6 | 10 |
| 123,456,789 | 2,543,568,463 | 8 | 7 |

## Benchmarks
Fixed seed 320250570; 63 independent arbitrary ranks (two user examples and 61 randomly drawn values, no milestone grid). All five SC configurations and the independent Lehmer reference agree on every result. Exact independent validation checks pi(p)=N and pi(p−1)=N−1. SymPy 1.14.0 `prime` independently checked three samples per stratum (15 total). Three alternating rounds; reported total median query time per stratum, small group repeated five times per round. SC creates its wheel/chart inside each query. Native Lehmer reference uses a precomputed sieve/phi table and clears its memo for each query; constructor measured separately. This reference is a separate compiled implementation, not called by SC. SymPy timing samples are not full-stratum medians and not directly comparable to those totals. No `primecount`/`primesieve` installed; not benchmarked. Modern MR proves primality within a bound, not rank by itself, so excluded as a competing rank engine.

| Random index range | Queries | SC plain | SC wheel30 | SC wheel210 | SC wheel2310 | SC bracket210 | Native Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–999 | 20 | 0.199 | 0.186 | 0.187 | 0.274 | 0.177 | 0.033 |
| 1,000–99,999 | 20 | 7.789 | 8.445 | 8.238 | 8.337 | 7.264 | 1.165 |
| 100,000–9,999,999 | 12 | 134.565 | 138.190 | 124.934 | 132.027 | 156.744 | 22.295 |
| 10,000,000–99,999,999 | 8 | 583.465 | 565.107 | 562.486 | 552.171 | 717.875 | 201.348 |
| 100,000,000–499,999,999 | 3 | 979.161 | 984.759 | 977.995 | 977.339 | 1105.236 | 402.407 |

Times in milliseconds. Native Lehmer is faster in all five warm rank strata. It initializes a fixed sieve/phi table of 9,653,524 bytes, excluding prime list, memo and allocator overhead; measured initialization 48.261 ms. SC wheel210 uses two quotient arrays, largest sample peak 240,320 cells ×8 bytes plus the 844-byte wheel prefix; no persistent prime-index table. At the configured numerical limit the arrays use 5,059,648 bytes. The two engines trade memory and query time; no universal speed advantage established. At the limit one separately measured single count (not repeated benchmark) took 247.029 ms SC and 335.349 ms Lehmer. Do not infer general superiority from this single count.

## Validation and integration
333 integrated unit tests passed, 45 documentation example checks passed. New tests: 1,616 rank comparisons against an independently constructed bounded sieve, 800 count comparisons, large ranks and input contracts. The 63-rank benchmark gives 315 SC results across configurations, all equal to native Lehmer; 126 independent endpoint count checks and 15 SymPy direct rank checks. Previous 79 Python source modules preserved byte-for-byte. Build `make -C native all rank rank-reference`; tests `PYTHONPATH=. python -m unittest discover -s tests -q`; benchmark `PYTHONPATH=. python tools/benchmark_sc32_rank.py`. Source `native/derived/sc32_rank.c`, `src/siddhanta_cakra/rank.py`, reference-only `native/modern/sc32_rank_reference.cpp`, `src/siddhanta_cakra/rank_reference.py`. No GitHub commit. Raw [benchmark](benchmark.json), [boundary](boundary.json), [validation](validation.json).

## Next research priorities
Optimize repeated chart construction *within a single independent rank query* via nested quotient-state reuse, adaptive wheel choice, and exact rank-step bounds. Measure against native Lehmer and (when available) primecount/Gourdon without changing the frozen objective. Do not optimize contiguous generation or misrepresent a rank-count identity as a new historical theorem.
