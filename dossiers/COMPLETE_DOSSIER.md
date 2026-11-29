# Complete available rank-cycle dossiers

Original archived texts reproduced with source locations. V17–V25 source unavailable in current session; see recovery status. Relative links inside original reports refer to their original locations.

---

## rank

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank/README.md`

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


---

## rank2

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2/README.md`

# SC-32-R2 — पूर्णसंयुक्तचक्र: optimized arbitrary Nth prime

## Frozen objective and provenance
Return the exact P(N) for arbitrary positive integer rank N, not N arbitrary primes and not the full prime prefix. Independent queries; no persistent prime-index table, no modern counting/primality library called by SC query. Derived contemporary chart arithmetic; no historical Sanskrit claim or new closed form. Existing Rank and Purna APIs unchanged. The bounded local correction is conventional segmented divisor marking adapted to the existing exclusion chart, not a novel sieve. It may enumerate primes in a short local interval, never needs to generate the entire preceding prime sequence. For tiny ranks the short window may overlap the beginning of the range.

## Exact odd quotient closure
Initial wheel 30,210 or 2310 includes 2, so after initialization all remaining prime divisor rows p are odd. For v>=3 the count C(v) equals C(v-1) when v is even (exception v=2 is handled separately). Thus low states can be stored only at odd v=2i+1. For high states H(i)=C(floor(x/i)), only odd i are required: H(1) is the desired result and H(i) depends on H(ip) for odd p, if ip<=floor(sqrt(x)); otherwise the same quotient is a low state. Multiplication preserves odd denominator closure. Apply the unchanged exact subtraction C(v)-[C(floor(v/p))-C(p-1)] for v>=p² in descending v order. Low state groups share a subtraction. Low counts fit uint32; high counts uint64. At a given x the old two uint64 arrays used 16*(floor(sqrt(x))+1) bytes; new arrays use 12*ceil(floor(sqrt(x))/2) bytes, approximately 62.5% less. Cells are reduced by about half. Temporary divisor basis and local marks add storage; peak_bytes includes allocated chart arrays, local mark bytes and allocated basis but excludes wheel prefix, allocator overhead and Python objects.

## Rank-guided local correction and reuse
Let c=pi(x) from the exact chart and delta=N-c. For delta>0, seek the delta-th prime strictly above x; for delta<=0, seek the (c-N+1)-th prime in descending order at or below x. Mark composites in a bounded odd interval using the low chart's divisor basis, extending that small basis exactly by trial division if a forward interval crosses a square boundary. Mark from max(p²,ceil(lo/p)*p), adjusted to an odd multiple; preserve the divisor prime itself. Every composite has a divisor <=sqrt(hi), hence interval ranks are exact. If not enough surviving positions, do not return a result; continue the exact monotone bracket. The interval sizing is heuristic: at most 65,536 or 1,048,576 integers depending on profile, also at most x/16+32 (minimum 32), estimated by rank difference and x/c density. The repair is not required to succeed. Full rank probes still rebuild their values; memory allocation is reused within a query, not full incremental chart state across probes.

Guided profile: heuristic initial x=N*(3*bit_length(N)+2)/4 using integer arithmetic. Existing high cell H(3)=pi(floor(x/3)) gives an exact extra bracket anchor; use this to guide interpolation or a conservative forward estimate. Exact counts, not the heuristic, decide the bracket. Default `Rank2.nth(n)` uses guided with wheel30 below rank1000, wheel210 below100000 and wheel2310 otherwise. Thresholds selected from exploratory timing and tested separately on a fresh holdout. Optional explicit `compressed`, `local`, `wide`, `guided` profiles. Compressed still uses local repair when pi(x)=N, so it is not a pure count-only ablation. No cross-query result cache. The supported domain remains x<=10^11; boundary independently verified pi(10^11)=4,118,054,813 and P(4,118,054,813)=99,999,999,977. Not every rank exhaustively tested.

## Timing and precision
Both reference and SC run single-threaded native code on the same machine; Python dispatch included, each query independently reset. All R2 construction and local work included in query time. Warm native Lehmer precomputes its counting/phi tables; constructor separate (see raw JSON). Same reference implementation as prior cycle; not benchmarked against optimized primecount/Gourdon, and no global fastest claim. Exact rank check outside timing: pi(p)=N, pi(p-1)=N-1 from independent native Lehmer. Three alternating rounds on 75 exploratory rank occurrences (64 newly selected including user examples plus 11 prior ranks), five on 88 fresh holdout occurrences. Possible repeats; counts are occurrences not globally unique. All outputs agreed. No benchmark profiles selected from holdout.

### Exploratory results (ms, total median time per group)
| Group | Queries | Prior SC32-R | Compressed | Local | Wide | Guided 210 | Guided 30 | Guided 2310 | Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| small | 20 | 0.210 | 0.140 | 0.126 | 0.105 | 0.111 | 0.083 | 0.223 | 0.027 |
| medium | 20 | 4.559 | 1.719 | 1.150 | 1.238 | 0.630 | 0.727 | 0.977 | 1.218 |
| large | 12 | 120.899 | 33.805 | 18.055 | 20.752 | 22.010 | 13.509 | 13.183 | 20.175 |
| very_large | 8 | 648.299 | 186.050 | 98.862 | 79.238 | 72.205 | 71.329 | 68.603 | 192.265 |
| extended | 4 | 1013.209 | 305.021 | 153.146 | 142.312 | 107.457 | 108.399 | 102.589 | 384.915 |
| prior_very_large | 8 | 522.355 | 179.170 | 102.607 | 84.634 | 71.295 | 68.196 | 66.028 | 194.855 |
| prior_extended | 3 | 909.517 | 251.487 | 137.641 | 128.812 | 101.218 | 105.089 | 98.118 | 363.601 |

### Holdout (ms, total median time per group)
| Group | Queries | Prior SC32-R | R2 adaptive | Lehmer |
|---|---:|---:|---:|---:|
| small | 30 | 0.276 | 0.147 | 0.042 |
| medium | 30 | 9.035 | 1.134 | 1.045 |
| large | 16 | 162.895 | 17.889 | 29.636 |
| very_large | 8 | 531.875 | 61.507 | 173.910 |
| extended | 4 | 1130.397 | 144.062 | 540.795 |

Sum of holdout group medians 1834.477 ms prior, 224.740 ms R2, 745.429 ms Lehmer (not one timed combined batch). R2 is 8.16x faster than prior and 3.32x faster than the tested warm Lehmer across this deliberately stratified workload; still slower on small and medium holdout groups. Large-index speedup 1.66x, very-large 2.83x, extended 3.75x vs Lehmer. Holdout rank probes 532→149, chart updates 594,457,597→104,306,734, with 5,365,165 additional local mark writes and 2,709,923 local odd cells allocated across queries. These operations are different kinds, not identical-cost work. Largest holdout old count array 1,877,120 bytes, R2 chart and local peak 823,225 bytes; Lehmer table baseline >=9,653,524 bytes before other overhead. Not RSS measurements. Cold setup separate. Small-index query timing sensitive to Python dispatch and precomputed reference tables. Larger-domain scaling remains untested beyond x=10^11.

## Validation and reproduction
336 integrated unit tests; 45 documentation checks; 4,236 bounded rank comparisons and 1,563 bounded count comparisons for R2, plus large rank/limit checks and input contract. 163 benchmark occurrences, 326 independent endpoint checks, zero observed errors. 81 earlier src Python modules unchanged byte-for-byte. `make -C native all rank rank-reference`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_holdout.py`. Source [Rank2](../../../../../src/siddhanta_cakra/rank2.py), [native kernel](../../../../../native/derived/sc32_rank2.inc), [tests](../../../../../tests/test_sc32_rank2.py). [Exploration](benchmark.json), [Holdout](holdout.json), [Validation](validation.json). No GitHub commit. Next: retain exact low-memory closure, reduce small-query overhead, investigate wheel-compatible further compression and independent optimized rank libraries; avoid changing the frozen objective.


---

## rank2-v1

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v1/README.md`

# SC-32-R2-V1 — पूर्णसंयुक्तचक्र: wheel-compatible rank compression

## Frozen objective and version policy
Return the exact Nth prime for any positive supported N, no full prime-prefix enumeration or precomputed rank-to-prime table. Continue SC-32-R2-Vn; no new individual chakra. Preserve R2 and earlier APIs. The mathematics is a contemporary derived chart application of established combinatorial prime counting and bounded segmented exclusion, not an authenticated historical Sanskrit formula. Modern Lehmer reference remains separate and is never called by SC. No closed-form index relationship is claimed.

## आवर्त + सममिति: wheel closure
With W in {30,210,2310}, let S(v) count surviving integers >1 after excluding all multiples of wheel primes; the wheel primes themselves are excluded from S and added back explicitly at output. For each surviving divisor prime p, the unchanged recurrence subtracts S(floor(v/p))−S(p−1) for v>=p². For high state i, H(i)=S(floor(x/i)), only gcd(i,W)=1 is needed because the next dependency i*p also has gcd(i*p,W)=1. For low states, S(v) is constant between wheel survivors, so store only v coprime to W. Map arbitrary v>=1 to the greatest survivor <=v; the index is floor(v/W)*phi(W)+prefix(v mod W)−1, implemented by a per-query direct index array. Initial low state at the k-th zero-based survivor is k (1 is excluded); high initial state is wheel count minus 1. When all necessary rows through floor(sqrt(x)) are complete, add the number of wheel primes <=x. Keeping the wheel primes separate is essential; attempting to include them in compressed low cells without preserving their rank boundaries was rejected in preliminary tests (x=49 with W=30). For x<3 return directly.

High states are updated in ascending denominator order (dependencies have larger denominator); low states in descending value order, using grouped equal subtraction values. Low counts fit uint32; high counts uint64. Wheel2310 retains 480/2310 positions, versus 1155/2310 odd positions: 58.44% fewer counting cells. Map entries and survivor coordinates add storage. V1's arrays require approximately 16*(r*phi(W)/W)+4*(r+1) bytes, versus R2's 12*ceil(r/2) bytes; wheel2310 yields ~7.32r versus 6r bytes. Peak storage stats include arrays, local marks and allocated basis, not wheel prefix, allocator overhead, Python or RSS. Fewer cells does not imply lower memory.

## Exact rank search
Preserve R2 bounded local repair and exact bracket/interpolation, using the smallest retained denominator greater than one instead of H(3) for the extra anchor. All wheel primes are explicitly included in the reconstructed small-divisor basis, plus retained low primes. If necessary, extend only that basis past the last root by exact trial division. Rank difference determines a bounded local interval; exact marking and counting there may resolve the target, otherwise continue rank probes. Every query starts independently. Maximum local span and existing domain limit x<=10^11 unchanged. At tiny ranks the interval may include some or all preceding primes incidentally, but the algorithm does not require full-prefix enumeration. No changes to SC32 primality screening.

## Benchmark protocol
Two seeds 3202352 (exploration) and 3202353 (fresh holdout), 91 arbitrary rank occurrences each, including upper rank stratum 500M–4,118,054,813. Five alternating rounds, matched inputs on same machine. Median total query time per stratum; SC construction, mapping, local repair and Python dispatch included. Independent native Lehmer reference uses warm precomputed small counting and phi tables, its initialization excluded (recorded in JSON). No persistent SC result caching. All outputs agreed with reference; independent endpoint checks pi(p)=N and pi(p−1)=N−1 after timing. The auto wheel thresholds (30 below 1000; 210 below 100000; 2310 otherwise) are inherited unchanged from R2, not tuned on holdout. No optimized primecount/Gourdon library benchmark; reference is the existing native implementation, not the fastest possible modern library.

### Fresh holdout — milliseconds (group median)
| Rank range | Queries | R2 | V1 auto | Native Lehmer | R2/V1 |
|---|---:|---:|---:|---:|---:|
| small | 30 | 0.156 | 0.119 | 0.038 | 1.31x |
| medium | 30 | 1.065 | 0.819 | 0.915 | 1.30x |
| large | 16 | 18.671 | 11.291 | 24.609 | 1.65x |
| very_large | 8 | 55.006 | 28.723 | 160.567 | 1.92x |
| extended | 4 | 136.176 | 57.061 | 476.989 | 2.39x |
| upper | 3 | 352.442 | 151.976 | 1986.277 | 2.32x |
| Sum of medians | 91 | 563.517 | 249.989 | 2649.395 | 2.25x |

V1 is 2.25x faster than R2 and 10.60x faster than this tested Lehmer reference on this weighted workload; upper indices dominate total time. Small group still favors Lehmer. Holdout full probes 172 → 175; counting updates 279,507,707 → 117,466,933 (57.97% reduction); local mark writes 5,605,340 → 7,030,249. The gain comes from cheaper charts, not fewer rank probes. Peak allocated chart/temporary storage 2,170,193 → 2,529,235 bytes. No asymptotic or universal modern superiority claim.

### Exploration — milliseconds (group median)
| Rank range | Queries | R2 | V1 auto | W30 | W210 | W2310 | Native Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.127 | 0.121 | 0.116 | 0.128 | 0.286 | 0.041 |
| medium | 30 | 1.505 | 1.092 | 1.221 | 1.035 | 1.155 | 1.424 |
| large | 16 | 16.285 | 11.496 | 11.865 | 11.844 | 11.285 | 23.280 |
| very_large | 8 | 62.473 | 29.542 | 37.867 | 32.525 | 29.617 | 163.794 |
| extended | 4 | 128.739 | 53.137 | 71.268 | 58.269 | 54.444 | 433.436 |
| upper | 3 | 466.528 | 196.087 | 234.637 | 199.449 | 183.028 | 2771.653 |

## Reproduction and limits
`make -C native all rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v1.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v1.py --holdout`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`. All previous versions are preserved. Source: [Rank2V1](../../../../../src/siddhanta_cakra/rank2_v1.py), [native chart](../../../../../native/derived/sc32_rank2_v1.inc), [tests](../../../../../tests/test_sc32_rank2_v1.py). [Exploration](benchmark.json), [Holdout](holdout.json), [Validation](validation.json). Next V2: reuse wheel position maps across rank probes within one query, investigate full count-state reuse (not yet implemented), and compress map storage without sacrificing speed. No GitHub commit.

## Final validation
339 integrated tests and 45 documentation checks passed; 4,236 independently checked bounded ranks, 1,563 bounded counts, 182 benchmark occurrences and 364 independent endpoint checks. Maximum supported rank 4,118,054,813 returns 99,999,999,977, verified against native Lehmer; next rank rejected. All 82 earlier src Python modules preserved byte-for-byte. No observed rank discrepancies. Preliminary 3,300 R2 count comparisons are separate from independent checks.


---

## rank2-v2

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v2/README.md`

# SC-32-R2-V2 — पूर्णसंयुक्तचक्र: invariant map reuse

## Scope
Exact arbitrary Nth prime, x<=10^11; no enumeration of all preceding primes required, no precomputed rank-to-prime table, no cross-query result cache. SC-32-R2-V1 preserved. Established combinatorial counting, wheel exclusion and bounded local marking are computationally derived SC arrangements, not authenticated historical Sanskrit primality theorems. Modern Lehmer only an independent reference. No new general closed form.

## Mathematical and implementation findings
For even W, all retained values are odd. The map I(v) to the greatest wheel-coprime value <=v satisfies I(2k+1)=I(2k+2) for k>=0. Store one index per pair using floor((v-1)/2). At root r the map occupies 4*ceil(r/2) bytes instead of 4*(r+1). Within a query, wheel survivor coordinates and the predecessor map depend only on W and the largest root encountered, not on x. Build them through the first root and extend only when a later root exceeds that high-water mark. The low initial states are reset to their coordinate index and high states to the new quotient wheel count; the full *count* recurrence is still recomputed. Do not reuse final high counts as intermediate row states. No full numerical count-state reuse is claimed.

`compact` uses identical V1 guided probe and local-repair policies with the compressed map and reuse. `reuse` retains the full map for ablation. Exact local basis allocation now uses the final low count plus wheel-prime count, one spare entry and an upper bound on new odd positions if the local interval extends beyond the original root. V1 allocated for every odd position through the root. This saves memory without changing divisor tests.

Other profiles vary local repair cap and span. `wide` allows up to 4 Mi positions; `adaptive` cap derived from root; `tight` uses density+density/3+4 rather than 2*density+8; combined variants available. `balanced` uses a scale-aware cap max(1024,min(2097152,r*floor(sqrt(r))/8)), with r=floor(sqrt(x)); `balanced_tight` additionally uses tighter span. These are cost heuristics, not proof conditions. If local repair fails, exact bracket counting continues. Each query is independent. The scale-aware profile was selected before holdout for speed evaluation. After holdout, compact is the optional V2 default, to preserve V1 probe sequence and reduce memory; neither profile established a consistent speed improvement. Earlier defaults unchanged.

## Benchmarks
Two distinct seeds 3202452 (exploration) and 3202453 (holdout); 91 arbitrary indices each. Five alternating rounds; matched query inputs, native SC count/chart preparation and local correction included, independent endpoint validation outside timing. Warm Lehmer setup separately recorded; no optimized primecount/Gourdon benchmark. Counts are occurrences. Values below are group median total milliseconds, not average query time.

| Range | Queries | R2 | V1 | V2 compact | V2 balanced | Lehmer |
|---|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.135 | 0.120 | 0.131 | 0.142 | 0.041 |
| medium | 30 | 1.239 | 0.926 | 1.128 | 0.872 | 1.556 |
| large | 16 | 14.667 | 9.663 | 10.116 | 7.950 | 19.705 |
| very_large | 8 | 42.596 | 20.903 | 21.286 | 21.106 | 115.250 |
| extended | 4 | 90.517 | 39.605 | 39.496 | 40.400 | 293.929 |
| upper | 3 | 275.941 | 114.382 | 113.777 | 117.950 | 1496.740 |
| Sum of medians | 91 | 425.095 | 185.599 | 185.935 | 188.420 | 1927.221 |

| Holdout work | V1 | Compact | Balanced |
|---|---:|---:|---:|
| Full rank probes | 173 | 173 | 210 |
| Counting updates | 95,895,122 | 95,895,122 | 96,892,688 |
| Local mark writes | 4,538,095 | 4,538,095 | 987,668 |
| Peak counted allocated bytes | 2,413,383 | 1,472,967 | 1,472,967 |

The compact profile constructs 1,162,073 numerical coordinate positions cumulatively and reuses 2,027,154 positions across probes (not numbers of distinct map cells). Same probe and chart update counts as V1. Peak counted bytes fall from 2,413,383 to 1,472,967, a 38.97% reduction. Storage measures chart arrays plus applicable local temporary buffers, not total RSS or wheel tables. Both V2 variants are essentially tied with V1 overall; balanced trades more full rank probes for fewer local marks, not a net speed win. Aggregate speed relative to warm native Lehmer is 10.37x, weighted toward larger ranks. No universal advantage or improvement in asymptotic complexity established. Small-index disadvantage and x<=10^11 limit remain.

## Validation and reproduction
343 integrated tests, 45 documentation checks, 3,126 independently checked bounded count comparisons and 9,531 bounded rank comparisons (new V2 test methods). 182 benchmark rank occurrences and 364 independent exact endpoint checks pi(p)=N and pi(p-1)=N-1; zero observed discrepancies. All 83 previous src Python modules preserved. Maximum rank P(4,118,054,813)=99,999,999,977 verified against Lehmer; next rank rejected. `make -C native all rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v2.py`; repeat with `--holdout`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`. [Implementation](../../../../../src/siddhanta_cakra/rank2_v2.py), [native kernel](../../../../../native/derived/sc32_rank2_v2.inc), [tests](../../../../../tests/test_sc32_rank2_v2.py), [exploration](benchmark.json), [holdout](holdout.json), [validation](validation.json). No GitHub commit. Next: exact reuse of intermediate low counting states with an explicit memory budget; reduce full chart probes without over-expanding local marking.


---

## rank2-v3

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v3/README.md`

# SC-32-R2-V3 — पूर्णसंयुक्तचक्र: grouped corrections and exact low-row reuse

## Scope
Exact arbitrary Nth prime with numerical boundary 10^11, no preceding-prime enumeration, no rank-to-prime lookup table, no cross-query cache. Previous engines remain unchanged. The SC chart is a derived implementation of established combinatorial prime counting and wheel exclusion, not a claim of historical Sanskrit primality algorithms. Native Lehmer is a separate modern reference only. No new closed form.

## Mathematical improvements
For the existing wheel W, denote the ordered surviving coordinates by v_i. The high chart at row p uses q=I(floor((x/p)/v_i)), where I returns the wheel predecessor index. All consecutive denominators v_i through floor((x/p)/v_q) share the same q, because their quotient remains at or above v_q and cannot increase. Consequently their correction lo[q]−lo[I(p−1)] is identical. Compute it once and subtract from the complete contiguous high-array run. Use grouping only beyond a scale-dependent cutoff v_i>k*floor(sqrt(x/p)); k=1,2,4 tested, k=4 chosen for `grouped_late`. Direct 32-bit quotient arithmetic when x/p fits, otherwise uint64. High cells are still written individually, so group cells do not equal avoided arithmetic updates. Counted groups use two quotient divisions instead of one per grouped cell, so the approximate reduction within grouped region is group_cells−2*group_runs, excluding other arithmetic. The mathematical recurrence is unchanged.

Low chart states after each p row depend only on the completed divisor rows and wheel, not on x, provided the coordinates lie within the available root. `snapshots` and `combined*` retain exact low-row vectors from the first suitable probe, with at most 1 MiB payload and 64 rows. On subsequent probes with root no larger than snapshot root, reuse the cached state after the matching row and skip that row's low updates. For larger roots fall back to ordinary recurrence; do not extend a cached row with unverified values. Copy the last reused state to the mutable low array when needed, including at local repair. The high chart is still reconstructed for each probe. No cross-query result reuse, no external primality calls. Snapshots incur memory and copying costs. The grouped-late profile (without snapshots) was selected from exploratory results before holdout, preserving V2 memory. `combined_late` remains optional.

## Fresh holdout (seed 3202463)
91 arbitrary indices in six groups, five alternating rounds, identical rank queries. Time includes chart construction/local correction; excludes independent exact endpoint verification. Native Lehmer precomputation measured separately. Exploration seed 3202462; the first exploration recorded before optimizing division width and threshold. Group medians in milliseconds:

| Group | Queries | R2 | V1 | V2 compact | V3 grouped late | V3 combined late | Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.134 | 0.119 | 0.130 | 0.143 | 0.152 | 0.040 |
| medium | 30 | 1.401 | 1.096 | 1.072 | 1.065 | 1.153 | 1.243 |
| large | 16 | 15.115 | 9.810 | 11.015 | 10.152 | 10.174 | 24.202 |
| very_large | 8 | 63.460 | 30.711 | 31.737 | 27.878 | 26.604 | 175.199 |
| extended | 4 | 81.461 | 34.449 | 36.399 | 30.140 | 28.323 | 277.033 |
| upper | 3 | 406.420 | 166.780 | 167.006 | 119.149 | 120.350 | 2424.787 |
| Sum of medians | 91 | 567.991 | 242.965 | 247.358 | 188.528 | 186.755 | 2902.504 |

| Work | V2 compact | V3 grouped late | V3 combined late |
|---|---:|---:|---:|
| calls | 175 | 175 | 175 |
| updates | 135,136,925 | 135,136,925 | 129,012,535 |
| group_runs | 0 | 1,041,299 | 1,041,299 |
| group_cells | 0 | 51,456,207 | 51,456,207 |
| reused_cells | 0 | 0 | 6,124,390 |
| snapshot_cells | 0 | 0 | 4,241,633 |
| local_marks | 5,987,540 | 5,987,540 | 5,987,540 |
| peak_bytes | 1,697,836 | 1,697,836 | 2,680,012 |

Grouped-late is 1.31x faster than V2 on the sum of holdout medians, and 15.40x faster than the tested warm native Lehmer. Aggregate heavily weighted by large ranks. Combined-late is slightly faster overall but requires additional memory; difference between V3 variants is small. Peak bytes refer to chart arrays/local temporary buffers and optional snapshot payload, not RSS. Exact numerical low-state reuse avoids 6,124,390 low updates; snapshot copy count is 4,241,633 cells. All 175 complete rank probes still reconstruct high states. Grouping removes repeated quotient calculations, not actual high chart writes. The local interval policy is unchanged. Small ranks still favor Lehmer. Optimized primecount/Gourdon were not benchmarked.

## Validation and reproduction
182 final benchmark rank occurrences, 364 exact endpoints independently checked with Lehmer, no discrepancies. Three new test methods pass (6,504 bounded count and 4,872 bounded rank comparisons against a separately generated test sieve; explicit reuse and boundary checks). All 16 rank-family regression methods passed. 45 documentation checks passed. Full integrated suite attempted twice but exceeded execution limit; no full-suite pass asserted. Earlier 84 src Python modules byte-for-byte preserved. Max rank verified P(4,118,054,813)=99,999,999,977; next rank rejected. `make -C native all rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v3.py`; repeat `--holdout`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`; `python tools/check_documentation_examples.py`. [Native](../../../../../native/derived/sc32_rank2_v3.inc), [Python API](../../../../../src/siddhanta_cakra/rank2_v3.py), [tests](../../../../../tests/test_sc32_rank2_v3.py), [exploration](benchmark.json), [first exploration](first_benchmark.json), [holdout](holdout.json), [validation](validation.json). No GitHub commit.

## Next
V4: reuse high quotient differences between probes where dependencies can be certified, or reduce complete probe count via verified anchor selection; retain exact endpoints and independent queries. Do not add a modern counting engine inside SC.


---

## rank2-v4

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v4/README.md`

# SC-32-R2-V4 — पूर्णसंयुक्तचक्र: high-chart rank anchors

## Scope
Exact arbitrary Nth-prime determination through numerical position 10^11; no preceding-prime enumeration, persistent prime-index lookup or cross-query cache. Preserve SC32-R2-V3 and all earlier versions. Native Lehmer remains separate reference only. Derived combinatorial counting and wheel exclusion, not a historical Sanskrit primality theorem or a new closed form.

## Exact high-state reuse and numerical probe selection
After completing the V3 exclusion chart, every high cell at wheel-compatible denominator v_i contains the exact count of surviving primes through q_i=floor(x/v_i), excluding the initial wheel primes. Add only those wheel primes <=q_i. Reuse that exact count as a bracket anchor when it lies within the active bracket. V4 does not transfer stale high-row arithmetic to another x. Instead it uses the actual final high count at v_1 together with pi(x) to choose a more efficient next probe. Define d=x/pi(x), s=(d-q/pi(q))/log(x/q), and solve y=n*(d+s*log(y/x)) with five fixed-point iterations. This is a numerical interpolation heuristic using chart-derived observations; the logarithm model is not an exact prime-counting theorem. Reject invalid slopes and nonfinite/out-of-domain proposals. Subsequent exact full probes may instead use a secant of their measured counts. Bracketing remains exact, and periodic bisection and local exact exclusion ensure progress. No modern counting engine participates. If a nearby exact rank permits the existing bounded local correction, return the corresponding prime; otherwise continue exact counting. Numerical proposal is never accepted as rank evidence. No complete high-row snapshot reuse is claimed. All charts retain the V3 grouped-late kernel and V2 coordinate reuse.

Eight scheduling profiles: anchor (default), pilot at n, pilot4 at 4n, pilot4_tight (tight local repair), pilot_half, pilot_eighth, pilot_32, pilot_128. Pilot charts may cost more than their improved estimates save. Freeze anchor-only profile following the preliminary 18 large-rank experiment (50 vs 36 complete chart calls, 293,766,302 vs 197,450,867 updates) before fresh holdout. The later full exploratory benchmark also retained all pilot alternatives. No change in exact counting recurrence. No hardcoded rank answers except trivial 1st prime boundary already used by preceding engines.

## Fresh holdout, seed 3202473
91 independent arbitrary indices, five alternating rounds, identical queries across modes; chart construction and bounded local repair included, exact validation excluded. Lehmer setup measured separately. Times are milliseconds, group median totals.

| Group | Queries | V1 | V2 compact | V3 grouped late | V4 anchor | Native Lehmer |
|---|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.127 | 0.132 | 0.155 | 0.150 | 0.043 |
| medium | 30 | 0.790 | 0.893 | 0.849 | 0.852 | 1.271 |
| large | 16 | 12.862 | 13.161 | 12.921 | 8.848 | 31.770 |
| very_large | 8 | 22.848 | 24.349 | 22.131 | 13.430 | 112.129 |
| extended | 4 | 63.185 | 63.184 | 51.979 | 35.248 | 554.117 |
| upper | 3 | 125.440 | 126.085 | 94.737 | 64.206 | 1699.594 |
| Sum of medians | 91 | 225.253 | 227.804 | 182.772 | 122.734 | 2398.925 |

| Operation | V3 grouped late | V4 anchor |
|---|---:|---:|
| calls | 170 | 160 |
| updates | 115,470,239 | 79,266,092 |
| local_marks | 8,084,023 | 2,039,334 |
| peak_bytes | 1,375,328 | 1,351,973 |
| anchors_used | 0 | 138 |
| predict_calls | 0 | 69 |

V4 is 1.489x faster than V3 on the sum of holdout medians (32.85% lower time); 19.55x faster than this tested native Lehmer reference. Large ranks dominate aggregate times. Chart update count decreased 31.35%, local mark writes 74.77%. Peak chart/buffer storage only, not RSS. Calls still reconstruct high rows; reduced work reflects more accurate probe scheduling and smaller correction intervals, not full high-row state sharing. Very small ranks remain slower than Lehmer. Benchmark not a comparison against optimized primecount or Gourdon.

## Full exploratory comparison, seed 3202472
- V1: 306.876 ms (sum of medians)
- V2_compact: 318.530 ms (sum of medians)
- V3_grouped_late: 226.241 ms (sum of medians)
- V4_anchor: 149.923 ms (sum of medians)
- Lehmer: 3556.709 ms (sum of medians)
- V4_pilot: 142.720 ms (sum of medians)
- V4_pilot4: 153.568 ms (sum of medians)
- V4_pilot4_tight: 152.591 ms (sum of medians)
- V4_pilot_half: 156.244 ms (sum of medians)
- V4_pilot_eighth: 146.833 ms (sum of medians)
- V4_pilot_32: 174.557 ms (sum of medians)
- V4_pilot_128: 167.932 ms (sum of medians)

## Validation and limitations
182 benchmark rank occurrences, all outputs matched independent Lehmer and 364 exact rank endpoints. New V4 test methods 3/3 passed (4,944 bounded rank comparisons against separately generated test sieve, >800 final high-anchor comparisons, 48 boundary endpoint checks). Verified maximum rank 4,118,054,813 -> 99,999,999,977; next rank rejected. The broader rank-family regression invocation exceeded its execution limit; no full-suite pass asserted. 45 documentation checks passed. Previous Python source modules preserved byte-for-byte; prior benchmark records restored byte-for-byte after correcting the new benchmark script destination. No new historical claim, no GitHub commit.

## Reproduction
`make -C native rank rank-reference`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank2_v4.py' -v`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v4.py`; repeat with `--holdout`. [Native kernel](../../../../../native/derived/sc32_rank2_v4.inc), [Python API](../../../../../src/siddhanta_cakra/rank2_v4.py), [Tests](../../../../../tests/test_sc32_rank2_v4.py), [Exploration](benchmark.json), [Holdout](holdout.json), [Validation](validation.json).

## Next
V5: target the remaining high-array updates directly, investigate actual differential state propagation or exact multi-anchor local repair. Continue arbitrary-index benchmarks and preserve exactness.


---

## rank2-v5

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v5/README.md`

# SC-32-R2-V5 — पूर्णसंयुक्तचक्र: single-chart exact rank determination

## Scope and policy
Arbitrary independent positive rank n; exact output through x=10^11. No Wilson experiment, loose logarithmic bound experiment, or ordinary binary-search benchmark. Primecount is reference only; stronger published bounds evaluated separately. No previous prime enumeration, runtime index-to-prime lookup table, modern reference engine in SC query, or claimed new closed-form theorem. The scheduling model is an empirical fit to SC chart results, not historically attested Sanskrit mathematics or a certified bound. Earlier default implementations unchanged. User did not explicitly authorize statistical fitting as a strategy; this is an optional new experimental profile and all calibration data are recorded. If strict no-calibration policy is desired, retain V4. Exactness does not depend on the fit.

## Single-chart design
Use SC V4 to generate 64 log-spaced calibration ranks in each of three intervals [32,10000], [10000,10000000], [10000000,4118054813]. Fit p_n/n by degree-8 Chebyshev polynomial on the normalized log-index t=(2 log n−log lo−log hi)/(log hi−log lo). The three sets of nine coefficients (216 bytes before compiler alignment) are used solely to schedule an initial count. Calibration records (192 occurrences, shared boundary ranks) are kept as research evidence; no rank-pair table is loaded by query. Logarithm and polynomial fitting are generic numerical tools, not new SC primality rules. n<32 retains existing V4 initial estimate; n=1 uses trivial boundary. Clamp to supported position. One exact V3 grouped-late counting chart gives c=pi(x), then exact bounded local correction using already constructed divisor basis recovers n-th prime. If correction fails, continue with unchanged V4 high-anchor interpolation and exact bracket. No predicted output is accepted as a prime or rank. Profiles: calibrated (original local budget), tight (tighter interval, 1 Mi numerical span cap), wide (tight interval, 2 Mi span cap). Freeze tight before holdout based on exploratory aggregate times. Complete differential high-row reuse not implemented.

## Benchmarks
Five alternating rounds, same independent indices, no timed reference validation, chart construction and local repair included; native Lehmer constructor separate. Calibration ranks excluded from random sampling; exploratory explicitly requested samples 250,570,2350 included (not selected by holdout). 91 exploratory and 91 fresh holdout ranks, all independently validated against native Lehmer, with pi(p)=n and pi(p−1)=n−1. Aggregate sums of medians are dominated by high ranks. No optimized primecount executable/library available in the runtime; no claim of benchmark against Gourdon.

| Group | Queries | V4 ms | V5 tight ms | Lehmer ms | V4 single count | V5 single count |
|---|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.146 | 0.151 | 0.051 | 4 | 29 |
| medium | 30 | 0.942 | 0.627 | 1.190 | 9 | 30 |
| large | 16 | 9.793 | 3.733 | 22.791 | 5 | 16 |
| very_large | 8 | 20.470 | 11.451 | 204.947 | 0 | 8 |
| extended | 4 | 36.912 | 18.639 | 545.163 | 0 | 4 |
| upper | 3 | 108.508 | 55.311 | 3234.231 | 0 | 3 |

Total V4 176.770 ms vs V5 89.912 ms vs tested Lehmer 4008.373 ms. 90/91 holdout and 91/91 exploratory exactly one count (holdout n=18 required two). Counts 164 -> 92; chart updates 108,418,740 -> 53,924,975; local marks 2,596,142 -> 500,529. Peak counted bytes 1,642,004 -> 1,681,924; not RSS. No exactness or performance guarantee for untested input distributions.

## Stronger bound evaluation (reference only)
Source: [Axler, New Estimates for the nth Prime Number, JIS 22 (2019), Article 19.4.2, p. 3](https://cs.uwaterloo.ca/journals/JIS/VOL22/Axler/axler17.pdf). Let L=ln n, l=ln L, H=L+l−1+(l−2)/L. Dusart lower n(H−0.1/L), valid n>=3, upper nH, valid n>=688383. Axler lower n(H−(l²−6l+11.25)/(2L²)), valid 2<=n<=pi(10^19). Axler upper n(H−(l²−6l+10.667)/(2L²)), valid n>=46254381; corollary 2 uses constant 0 instead and valid n>=3468. Use 50 decimal digits for reference numerical evaluations, outward integer rounding for displayed intervals. All applicable holdout bounds verified. Compare median widths and absolute midpoint errors only on same ranks where both bounds applicable. None of these formulas are called from SC.

| Group | Ranks | Dusart width | Axler width | Dusart midpoint error | Axler midpoint error | V5 initial error |
|---|---:|---:|---:|---:|---:|---:|
| large | 14 | 34,985.0 | 126,904.0 | 1,185.0 | 53,976.5 | 1,081.5 |
| very_large | 8 | 366,293.5 | 66,845.0 | 20,332.0 | 7,310.0 | 2,985.5 |
| extended | 4 | 1,903,746.0 | 280,612.0 | 48,663.0 | 57,658.5 | 10,084.0 |
| upper | 3 | 14,785,608.0 | 1,968,206.0 | 63,383.0 | 692,333.0 | 101,969.0 |

Axler can be much tighter at large ranks, but not uniformly across the entire interval; the midpoint of a tighter interval need not be a closer estimate. These inequalities are useful independent mathematical checks, not exact rank formulas. Primecount reference [source](https://github.com/kimwalisch/primecount/blob/master/src/nth_prime.cpp): chooses an inverse approximation, exact pi count and local segmented correction. Retain for future independent benchmark, not linked or executed in SC. Neither Wilson nor the excluded loose bounds or binary-search experiment are revisited.

## Validation
22/22 rank-family regression tests including 3 new V5 methods passed. V5 bounded rank comparisons: 284 ranks × 3 wheels × 3 profiles = 2556; 54 independent boundary endpoint checks (9 ranks × 3 profiles × 2 counts); 364 benchmark endpoint checks. 45 documentation checks passed. Complete integrated repository suite not rerun. Earlier Python sources and all earlier benchmark files preserved. No GitHub commit.

## Reproduction
`make -C native rank rank-reference`; `PYTHONPATH=. python tools/calibrate_sc32_rank2_v5.py`; rebuild rank library; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v5.py`; repeat with `--holdout`; `PYTHONPATH=. python tools/evaluate_sc32_rank2_v5_bounds.py`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`. Calibration requires NumPy, bounds script mpmath. [Source](../../../../../native/derived/sc32_rank2_v5.inc), [Python API](../../../../../src/siddhanta_cakra/rank2_v5.py), [tests](../../../../../tests/test_sc32_rank2_v5.py), [calibration](calibration.json), [bounds](bounds_reference.json), [exploratory](benchmark.json), [holdout](holdout.json), [validation](validation.json).

## Next
Improve the first-probe scheduling without increasing calibration complexity; reduce the remaining single-chart cost and local repair. Continue modern primecount reference comparison when available. True differential high-row reuse remains unresolved.


---

## rank2-v6

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v6/README.md`

# SC-32-R2-V6 — पूर्णसंयुक्तचक्र: live-column retirement and exact word arithmetic

## Scope
Exact arbitrary positive-index nth prime, independently queried; no preceding prime enumeration or precomputed nth-prime table. Preserve V5's 27-coefficient empirical scheduler and exact bounded local correction. The coefficients are scheduling only. All old Python source files are unchanged; the common native wheel struct grows its internal prime array from five to seven entries to allow the optional extended wheels. Earlier native algorithms and public wheel modes remain unchanged. Modern primecount is reference only and unavailable locally; native Lehmer is the measured independent reference, not a proxy for all modern implementations. Wilson, earlier loose bounds and binary-search experiments are excluded. Stronger bounds are preserved in the V5 reference dossier only. This cycle adds no modern primality or prime-counting engine to the SC path.

## 1. अभेद + दृष्टि: last-use high-chart retirement
Write H[d] for the high cell at wheel-compatible denominator d, representing the current exclusion count at floor(x/d). At prime row p, a high source is H[dp] when dp<=floor(sqrt(x)); otherwise the source is in the low chart. Thus any later row q>p can read a high cell at d only if q divides d. If d<=p, no later row reads that cell. A stronger criterion is largest prime factor of d <= p. Keep H[1] and H[v_1] (the second denominator, for V4/V5 fallback) fully updated. For all other cells, once their last possible reader has passed, stop updating them. Ascending high-row evaluation preserves the previous state for the current row's larger-denominator sources. Retired cells stay allocated and are not exposed as final count anchors. Low rows remain unchanged and retain their exact basis for local repair.

`retire` and `early_group` implement the cheap prefix rule, with different grouping thresholds. `last_reader` and `last_reader_early` construct the largest-prime-factor map within sqrt(x) using existing wheel positions and divisor multiplication; then compact the ordered active list. They eliminate more updates but introduce marking, memory and indirection costs. This is not a full predecessor enumeration, and the map is temporary within a query.

## 2. संक्षेप + परिवर्तन: exact reciprocal quotient
For odd wheel denominator d>1 define u=floor(2^64/d)=UINT64_MAX/d. For 0<=z<2^64 compute q0=floor(z*u/2^64). Since u is the floor of the reciprocal scale, q0 is the exact quotient or one below. Return q0 + [z-q0*d>=d]. Denominator 1 is handled directly. This substitutes one double-width product and exact integer correction for repeated variable division. No floating-point approximation. Build one reciprocal per wheel coordinate for the current complete chart. All calculations remain exact; 40,064 diagnostic comparisons include full-width numerator boundaries.

## 3. सममिति + अभेद: 32-bit high count residues
The high recurrence is addition/subtraction only, with no branching on its intermediate count values. Evaluating it modulo 2^32 is therefore algebraically equivalent modulo 2^32. For this fixed domain x<=10^11, the exact upper count pi(10^11)=4,118,054,813 < 2^32 (independently established in the earlier rank dossier and rechecked here). All required final high counts, including the retained anchor, lift uniquely to ordinary integers. Initial intermediate high values can exceed 2^32, but their wrap does not alter the final result. The low chart remains exact throughout and supplies all primality/basis decisions. The implementation uses a 32-bit view of the inherited high allocation, then restores only the two final 64-bit values needed by V5. It does NOT reduce the actual inherited allocation size. Do not extend LIMIT without rechecking or widening this representation. Modes `word`, `word_reciprocal`, `word_retire`, `word_all` respectively combine this with reciprocal and retirement options.

## 4. आवर्त + वेध: extended wheel choices
The additional optional wheel periods are 30,030 (adds 13, phi=5,760) and 510,510 (adds 17, phi=92,160). The surviving denominators remain closed under multiplication by subsequent divisor rows. Restore all initial wheel primes separately. Initialize the wheel prefix by marking multiples and counting survivors, not by testing every number against every prime. Larger wheels reduce counting cells but incur extra initialization and memory. V6 default `auto` was fixed before the independent holdout: use unchanged V5 tight for N<100,000 (unless explicit extended wheel); otherwise word_all with wheel 2310, changing to 30030 at N>=500,000,000. Explicit wheel and strategy overrides available. 510510 and full last-reader remain experimental. The decision is empirical from exploratory timings and not an asserted universal optimum.

## 5. Measured results
Five alternating rounds, same indices, independent reference endpoint checks after timing. Native chart allocation, construction, local correction and Python call overhead included. Lehmer setup excluded from timed warm queries and recorded in JSON. Seeds 3202672/3202673; 91 exploratory and 91 fresh holdout occurrences, V5 calibration ranks excluded. The two fixed small exploratory examples and the existing predictor are not independent calibration samples. No earlier engine modified to make the benchmark easier.

| Group | Queries | V5 tight (ms) | V6 auto (ms) | Native Lehmer (ms) |
|---|---:|---:|---:|---:|
| small | 30 | 0.140 | 0.150 | 0.044 |
| medium | 30 | 0.707 | 0.551 | 1.337 |
| large | 16 | 3.854 | 3.011 | 23.642 |
| very_large | 8 | 9.067 | 7.594 | 144.561 |
| extended | 4 | 15.232 | 12.177 | 426.530 |
| upper | 3 | 46.988 | 37.125 | 2722.242 |

| Metric | V5 | V6 auto |
|---|---:|---:|
| ms | 75.988 | 60.608 |
| calls | 91 | 91 |
| updates | 46,509,529 | 41,473,001 |
| retired_updates | 0 | 2,250,315 |
| local_marks | 372,513 | 372,513 |
| local_span | 171,680 | 171,680 |
| single_count_actual | 91 | 91 |
| peak_bytes | 1,433,553 | 1,654,208 |

Holdout aggregate (sum of group medians): 75.988 ms to 60.608 ms; 1.254x throughput; 20.24% less time. Counting updates reduced by 5,036,528 (10.83%), including 2,250,315 explicit dead-cell skips; remaining savings come from the larger wheel. V5 and V6 each used one complete chart for all 91 fresh queries; same local correction span and mark count. The small groups use the same V5 kernel, so apparent timing differences are not algorithmic gains. Reciprocal/retirement implementation and additional wheel improve larger queries. Peak counted array and temp memory increased: 1,433,553 to 1,654,208 bytes, excluding wheel prefix; including the prefix the measured per-query peak estimates are 1,442,797 and 1,774,332 bytes. Not process RSS. Reciprocal allocation and chart initialization overhead remain. The exploratory full last-reader profile saved 6,614,515 updates but took 79.693 ms versus V5 70.107 ms; not selected. The 510510 wheel was slower overall over the tested large groups despite fewer counting cells.

## 6. Validation
182 benchmark rank occurrences across two sets, all outputs matched independent Lehmer. 364 benchmark endpoint checks pi(p)=N, pi(p-1)=N-1. Four new V6 methods, 3,552 independent bounded count comparisons, 2,664 bounded rank comparisons against V5, 24 large-rank endpoint checks, five maximum-count wheel checks, and 40,064 reciprocal comparisons. 26/26 rank-family tests passed and 45/45 documentation examples passed. Maximum configured rank P(4,118,054,813)=99,999,999,977 remains exact. Full integrated repository suite was not rerun. 87 previous Python source modules preserved byte-for-byte. The 32-bit representation relies on the fixed domain bound, so no extension beyond 10^11. Complete high-chart differential reuse is not implemented. No GitHub commit.

## Reproduce
`make -C native rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v6.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v6.py --holdout`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`; `python tools/check_documentation_examples.py`. Source: `native/derived/sc32_rank2_v6.inc`, `src/siddhanta_cakra/rank2_v6.py`; tests `tests/test_sc32_rank2_v6.py`. [Exploratory](benchmark.json) · [Holdout](holdout.json) · [Validation](validation.json).


---

## rank2-v7

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v7/README.md`

# SC-32-R2-V7 — पूर्णसंयुक्तचक्र: late-row contraction

## Objective and provenance
Exact arbitrary Nth prime, not N arbitrary primes or contiguous generation. Preserve V5 calibration and V6 exact arithmetic/retirement. No previous prime enumeration, precomputed prime-index table, external counting algorithm, Wilson formula, or analytical reference bounds in runtime. The following is a derived rearrangement of the existing SC quotient recurrence, mathematically grounded in classical combinatorial prime counting, not a historically attested Sanskrit formula or new general prime formula. Modern Lehmer is independent reference only. Primecount/Gourdon remain untimed (primecount executable not available). Earlier modules and defaults preserved.

## Row contraction (अभेद + वेध + सम्बन्ध)
Let x be the current probe, r=floor(sqrt(x)), H[d] the high count at floor(x/d), and C(v) the low chart count excluding wheel primes. Complete ordinary rows through t=max(floor(sqrt(r)),h), where h is the second retained wheel denominator (if present). Every later prime row q has q²>r; hence all low states have their final exact values. For any ordinary high destination d still needed at a later row, d>t and d*q>r. Its correction is therefore low-only. More specifically, if an ordinary live destination in row q has d>q>t, then d*q>r, so it cannot consume any high source. Only the permanently retained destinations 1 and h can consume high sources. For their future row p>t, these sources have denominators d=p or d=h*p (when d<=r). They were not retired during the earlier rows, since d>t.

Write P[k] for the zero-based ordered list of primes outside the wheel through r; C(P[k]-1)=k. For a future source d used at row p=P[j], let y=floor(x/d), a=C(t), b=min(j,C(min(p-1,floor(sqrt(y))))). Then the source at the beginning of row p is exactly

    H_p[d] = H_after_t[d] - sum_{k=a}^{b-1} (C(floor(y/P[k]))-k).

An empty interval makes no correction. The cutoff b enforces the original p² eligibility rule and excludes row p itself. Since all later sources for these intermediate updates are low, reordering them by destination is exact. Accumulate only these required sources, then update the retained states 1 and h. If h*p>r, its original correction already reads the final low chart. The retained states are exact after all rows; other high states are deliberately stale and are not used as anchors. The existing low basis remains exact for local correction. The first two final high counts lift uniquely from the inherited 32-bit modular representation for x<=10^11. The method does not eliminate every later prime visit: it replaces the repeated full high-row traversal with sparse destination-specific sums.

## Tail arithmetic (लय + संक्षेप)
All late source denominators d satisfy d>floor(sqrt(r)), so d^4>x and y<x^(3/4)<=10^8.25<2^32. The word-tail profile uses precomputed 32-bit reciprocal floor((2^32-1)/P[k]), multiplication/high-half and one exact correction to recover floor(y/P[k]). Sum the low counts and subtract the arithmetic progression of ranks in one operation per source. The grouped-tail profile also combines consecutive k with the same low count: if k runs over [a,b), the correction is (b-a)*C-(b-a)*(a+b-1)/2. It reduces counted terms but extra division/search costs exceed savings on tested workloads. Four profiles: `tail`, `grouped_tail`, `word_tail`, `divide_tail`. The fixed auto selection uses the V6 route for rank <100000, word_tail thereafter, with inherited 2310 wheel and 30030 at rank >=500 million. No tuning to holdout ranks.

## Reproduction and measurement
`make -C native rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v7.py`; repeat with `--holdout`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`; `python tools/check_documentation_examples.py`. Five alternating rounds with identical arbitrary ranks; construction, native call, and exact local correction included. Independent reference preparation and endpoint verification excluded. Calibration ranks omitted, and holdout indices excluded from exploratory index set; each SC query has only query-local state. Small group repeats ten times per round. Sum of group medians, not median of a single aggregated run. `updates` is an accounting of early individual updates plus tail logical subtraction contributions (groups and retained-output corrections); it is not a count of all CPU instructions. Tail rows are prime visits handled by contraction, not wholly skipped prime visits. Peak bytes uses the inherited chart/temporary counters plus prime and reciprocal arrays; excludes wheel prefix, allocator overhead, and total process memory. The 30,030-wheel prefix is allocated by both automatic modes at large rank; not included in the counted bytes. No modern algorithms in the SC query. The reference is our native Lehmer, not optimized primecount.

## Fresh holdout (ms)
| Group | Queries | V6 | V7 auto | V7 word | Lehmer |
|---|---:|---:|---:|---:|---:|
| small | 30 | 0.173 | 0.186 | 0.169 | 0.042 |
| medium | 30 | 0.710 | 0.669 | 0.508 | 1.383 |
| large | 16 | 3.130 | 2.941 | 2.914 | 21.661 |
| very_large | 8 | 6.483 | 6.264 | 8.166 | 134.028 |
| extended | 4 | 12.281 | 12.220 | 12.623 | 455.997 |
| upper | 3 | 35.184 | 32.603 | 30.672 | 2579.252 |
| Total | 91 | 57.961 | 54.883 | 55.052 | 3192.362 |

V7 auto reduces runtime by 5.31% and counted updates by 12.52% on the fresh holdout. Tail prime-row visits 131,543; sources 142,694; logical terms 6,253,833; retained outputs 170,288. The auto route is faster in aggregate but small differences are noisy; it adds counted memory (2,087,296 to 2,305,504 bytes). Both V6 and V7 auto use 95 complete probes, 89/91 queries single-count, and identical local marking totals. The exploratory grouped profile takes 206.422 ms vs 52.487 ms for word_tail, despite fewer counted updates. Retain as experimental. No general superiority over optimized modern libraries established. Configured bound remains x<=10^11, rank<=4,118,054,813; 32-bit high counts and tail arithmetic must be reconsidered before extension.

## Validation
182 benchmark rank occurrences; 364 exact Lehmer endpoint checks; 1712 independent bounded count comparisons; 1320 bounded ranks versus V6; 24 large-rank endpoint checks; maximum-count check in five wheels. Zero observed errors. 30 rank-family tests passed including four new V7 methods, 45 documentation checks passed; full integrated suite not rerun. All 88 previous Python source modules preserved byte-for-byte. No GitHub commit.

## Evidence
[Exploratory benchmark](benchmark.json), [holdout](holdout.json), [validation](validation.json). Native implementation `native/derived/sc32_rank2_v7.inc`; API `src/siddhanta_cakra/rank2_v7.py`; tests `tests/test_sc32_rank2_v7.py`.

## Next priority
V8 should target early divisor rows (before sqrt(r)), where dense updates remain. Investigate fused corrections for adjacent rows and lower-cost coordinate generation; preserve exactness and avoid increasing the number of counting probes. Optimized primecount comparison remains pending.


---

## rank2-v8

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v8/README.md`

# SC-32-R2-V8 — पूर्णसंयुक्तचक्र

## Scope
Exact arbitrary Nth-prime determination in the existing numerical domain x≤100,000,000,000, with maximum rank 4,118,054,813. Preserve V5 empirical predictor, exact count and bounded local repair, V6 retirement and word arithmetic, V7 contracted tail, and prior APIs. No new modern counting algorithm in SC; no preceding-prime enumeration or Nth-prime lookup table. The wheel is a standard coprimality representation reorganized for the existing SC chart, not a historically attested Sanskrit primality method or new closed form. Modern bounds and primecount remain reference only. The installed environment does not contain a primecount executable/library; no benchmark against it or Gourdon is claimed.

## Early-row consolidation — आवर्त + वेध + सन्धि
Let W be the product of the first k prime divisors. Let R_W(v) count positive integers <=v coprime to W. Initially the compressed chart contains R_W(v)-1 (the subtraction removes 1); wheel primes are added individually at the final count and when reconstructing the local prime basis. No additional prime-divisor row for a prime of W is needed. The closure of the coordinates follows because the product of two residues coprime to W is also coprime to W. For a new prime p not dividing W, R_(Wp)(v)=R_W(v)-R_W(floor(v/p)), by a bijection between multiples of p coprime to W and reduced quotients. This folds the initial exclusion rows into arithmetic initialization, not a different prime-counting recurrence. The rest of the V7 early and late operations are unchanged apart from coordinate/initial count representation. Larger W also changes the fallback anchor denominator, so probe counts can differ in principle.

## Compact wheel — अभेद + दृष्टि
Represent odd residues 2i+1, 0<=i<W/2, by one bit each. Define prefix P[j] as the number of set bits before word j. For v=qW+t, 0<=t<W, let a=floor((t+1)/2), j=floor(a/64), b=a mod 64. Then R_W(v)=q*phi(W)+P[j]+popcount(bits[j] & (2^b-1)), with the last term omitted when b=0. This is exact, including word/period boundaries. Use the previously verified exact reciprocal division for v/W. Build Wp by repeating W's odd-residue mask p times, with two-word shifts when a period is not word aligned, then clear positions of multiples of p. Prefix counts are constructed by popcount. The immutable wheel is cached on the engine object; it stores no prime ranks or query-specific count states. Every query creates its own fresh chart arrays. `close()` frees cached wheels; the object can prepare them again. Peak query chart bytes exclude the wheel, so wheel bytes are reported separately. Setup timings include arithmetic wheel preparation but exclude Python object initialization; transient recursive wheel allocations are not included in persistent wheel-byte figures.

| Wheel | phi(W) | Persistent bytes | Final setup median ms (holdout) |
|---|---:|---:|---:|
| 30 | 8 | 104 | 0.003513 |
| 210 | 48 | 116 | 0.002934 |
| 2310 | 480 | 320 | 0.003436 |
| 30030 | 5760 | 2912 | 0.005833 |
| 510510 | 92160 | 47960 | 0.027204 |
| 9699690 | 1658880 | 909440 | 0.433629 |

The initial full-marking construction of the largest wheel took 4.593 ms median in the first exploratory run; folded construction took 0.539 ms in the final exploratory run and 0.434 ms in the holdout setup run. These are separately timed runs, not a controlled cold-cache microarchitecture comparison. V8 expands the C wheel's prime capacity from seven to eight in `sc32_rank.c`; all earlier Python modules are preserved and earlier C algorithms unchanged. The previous native entry points are recompiled with the enlarged internal structure.

## Frozen route
For automatic ranks below 1,000, use V7; ranks 1,000 to below 10 million use W=30,030, ranks 10 million to below 500 million use W=510,510, and ranks 500 million and above use W=9,699,690. Explicit wheel choices allow 30, 210, 2310, 30030, 510510, 9699690. All use the exact V7 word-tail kernel with the new compact wheel. Larger wheels trade preparation/memory for fewer recurrence updates. The same-wheel ablation isolates part of the representation/setup benefit; it is not a perfect instruction-by-instruction attribution.

## Benchmark and exactness
Three alternating rounds on independent arbitrary rank groups, fixed seeds 3202882 and 3202883. The fresh holdout excludes previous recorded rank samples and V5 calibration indices. First exploratory run used full wheel marking and the initial selector; final exploratory repeats its seed with folded construction and final selector, so these are not independent samples. Setup and independent verification are outside warm timing; all query charts, local repair and Python query calls are included. Native Lehmer is the existing reference, not optimized primecount. Each returned rank was independently checked at both endpoints pi(p)=n and pi(p-1)=n-1. All tested profiles match the reference. Totals are sums of group medians, dominated by large-rank queries. The cold-object profile also constructs a new Python wrapper on each query; its comparison to warm V7 is not like-for-like. The separately repeated cold-wheel test charges wheel construction on every query with both wrappers prepared outside timing.

### Fresh holdout (milliseconds)

| Group | Queries | V7 | V8 auto warm | V8 matched wheel | V8 new object | Lehmer |
|---|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.186 | 0.193 | 0.194 | 4.805 | 0.038 |
| medium | 30 | 0.642 | 0.443 | 0.422 | 5.626 | 1.396 |
| large | 16 | 4.156 | 3.037 | 3.317 | 6.532 | 34.139 |
| very_large | 8 | 8.653 | 6.874 | 8.847 | 9.966 | 199.361 |
| extended | 4 | 11.846 | 9.661 | 10.556 | 12.365 | 464.299 |
| upper | 3 | 29.794 | 25.379 | 27.980 | 30.600 | 2302.897 |
| Total | 91 | 55.278 | 45.587 | 51.317 | 69.894 | 3002.129 |

### Wheel-cold repeat on the same holdout (milliseconds)

| Group | V7 | V8 warm | V8 wheel-cold |
|---|---:|---:|---:|
| small | 0.201 | 0.210 | 0.195 |
| medium | 0.512 | 0.348 | 0.456 |
| large | 3.894 | 3.036 | 3.151 |
| very_large | 9.141 | 6.792 | 6.918 |
| extended | 11.790 | 9.849 | 9.840 |
| upper | 27.393 | 23.009 | 24.535 |
| Total | 52.932 | 43.244 | 45.095 |

The holdout warm runtime is 45.587 ms versus V7 55.278 ms, a 17.53% reduction. Cold wheel repeat gives 45.095 ms against V7 52.932 ms, with the same Python setup convention. Cold-object timing is slower than V7 warm, and is not presented as a gain. The holdout recurrence contributions declined from 34,319,690 to 30,017,110; these counts do not include wheel setup and chart initialization. V8 explicitly initialized 501,998 counting cells in folded charts. Both had 92 complete count calls and 90/91 single-count queries. Final exploratory had 91/91 single-count queries. Total 182 benchmark occurrences, 364 endpoint checks, no observed rank errors. V8 max per-query counted chart/temporary memory 1,873,296 bytes vs V7 2,010,712, plus up to 909,440 persistent wheel bytes for V8. Automatic route may retain multiple wheels (sum of the three chosen wheel sizes = 960,312 bytes). V7's flat wheel prefix is separate from chart memory. No universal speed claim, no support above LIMIT and no complete integrated repository regression rerun.

## Validation and reproduction
Four new test methods passed: 1,308 inclusion–exclusion wheel rank comparisons (including UINT64_MAX); 840 independent bounded count comparisons against an ordinary test sieve; 660 bounded nth comparisons against V7; 18 large-rank endpoint checks against Lehmer; six maximum-count wheel checks; invalid input and cache-reinitialization checks. All 34 rank-family tests and 45 documentation examples passed. All 89 prior src Python modules preserved. Reproduce: `make -C native rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v8.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v8.py --holdout`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v8_cold.py`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`. No GitHub push.

Files: [implementation](../../../../../src/siddhanta_cakra/rank2_v8.py), [kernel](../../../../../native/derived/sc32_rank2_v8.inc), [tests](../../../../../tests/test_sc32_rank2_v8.py), [first experiment](first_benchmark.json), [final exploratory](benchmark.json), [holdout](holdout.json), [cold benchmark](cold_benchmark.json), [validation](validation.json).


---

## rank2-v9

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v9/README.md`

# SC-32-R2-V9 — पूर्णसंयुक्तचक्र

## Scope
Exact arbitrary Nth-prime rank, x<=10^11. V8 source and APIs preserved; only common internal wheel metadata capacity expanded from 8 to 11 primes. No expanded periodic wheel allocated, no rank-result lookup or enumeration of all predecessors, no external prime-counting engine in the SC query. Prior chart-calibrated V5 scheduling is unchanged. Established inclusion-exclusion algebra and wheel mathematics, not a historical Sanskrit primality formula. Primecount/Gourdon remain reference-only and not timed.

## Virtual multi-row contraction
For physical wheel W and distinct additional primes S={p1,...,pk} outside W, exact initial survivor count is R_(W*S)(x)=sum over T subset S of (-1)^|T| R_W(floor(x/product(T))). Keep only coordinates coprime to W and every extra prime; subsequent prime rows preserve quotient closure. Restore all initial wheel/virtual primes separately, including for x smaller than a virtual prime. Up to three next primes through 31; 2,4,8 inclusion-exclusion terms. Full period 9,699,690*23*29*31=200,560,490,130 is never allocated or traversed. Physical wheel descriptor remains same period and bitmap, expanded prime metadata only. All V8 exact low and high recurrence, late-row contraction, correction and fallback logic retained. Domain-limited uint32 count arithmetic retained.

## Bounded virtual window
The virtual initializer has an optional temporary prefix window of size min(4*floor(sqrt(x)),W) numerical positions. Copy the physical odd-residue bitmap prefix, mark only virtual-prime multiples, build word prefix counts. The most frequent initial quotient arguments can use a single prefix plus popcount; outside the window use the exact inclusion-exclusion identity. Free the window before divisor-row evaluation. No preceding prime list, no new physical wheel. Stats count recurrence contributions separately from seed cells, base-wheel rank terms, window hits and marking writes. New default `window_auto`: for N<1,000,000 delegate V8; otherwise choose the same physical wheel as V8 and add one virtual prime plus bounded window. This conservative choice was made after the second holdout, then tested on a separate third confirmation sample. Fixed one-/two-/three-row virtual/window variants remain experimental.

## गति + श्रेष्ठपथ — cost-aware rotational selection
Two new optional selectors: `auto`/`warm_auto` interpolate median per-query costs at eight log-rank knots for 12 physical-wheel/virtual-row configurations; `guarded`/`warm_guarded` also consider window variants and change route only when estimated cost is at least 8% below the existing V8 route. For cold-aware variants add measured setup cost if the immutable wheel handle is absent. Both delegate small ranks to V8. Model uses only timing measurements on 40 calibration ranks, not their prime answers; coefficients are machine dependent. Warm variants assume wheel preparation is excluded. First calibration excludes window, second uses the same calibration indices with window variants. The first selector does not reliably outperform V8 and neither selector is the default. This is an empirical scheduling strategy rather than a new mathematical rank theorem.

## Reproducible performance
Five alternating rounds of independent warm queries; 91 fresh arbitrary ranks in each of three groups of experiments (seeds 3202991, 3202996, 3202997). Exclude earlier benchmark and calibration indices; second and third also exclude previous V9 holdouts. Exact endpoints validated independently with native Lehmer. Wheel-cold repeats use 3 rounds, already-constructed Python objects, clear immutable wheel caches before each query. No reference work in timer. Timings are sum of per-group medians, not wall-clock total of all runs. First holdout measured earlier pre-window kernel; later window experiment and confirmation use final window implementation. Different datasets and timing environments mean compare only within each run. The second holdout shows timing noise in small and large groups; report raw repeats, not universal speed claims. Third holdout is confirmatory for fixed window route; default picked before this confirmation.

### holdout.json — milliseconds

| Group | Queries | V8 | V9_auto | V9_virtual_1 | V9_virtual_2 | V9_virtual_3 | Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.167 | 0.184 | 0.177 | 0.177 | 0.195 | 0.044 |
| medium | 30 | 0.369 | 0.486 | 0.374 | 0.511 | 0.522 | 1.322 |
| large | 16 | 2.277 | 2.517 | 2.520 | 2.611 | 3.192 | 25.262 |
| very_large | 8 | 7.064 | 6.614 | 6.545 | 7.475 | 8.808 | 202.787 |
| extended | 4 | 11.259 | 11.150 | 10.826 | 11.120 | 11.324 | 518.576 |
| upper | 3 | 22.712 | 23.776 | 23.923 | 27.779 | 29.587 | 2324.880 |
| Total | 91 | 43.847 | 44.727 | 44.364 | 49.673 | 53.629 | 3072.871 |

Wheel-cold totals: V8_cold=47.325 ms, V9_cold=51.634 ms.

### window_holdout.json — milliseconds

| Group | Queries | V8 | V9_auto | V9_guarded | V9_window_1 | V9_window_3 | Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.397 | 0.402 | 0.381 | 0.359 | 0.262 | 0.160 |
| medium | 30 | 0.392 | 0.509 | 0.455 | 0.427 | 0.459 | 1.340 |
| large | 16 | 5.721 | 6.362 | 6.011 | 5.624 | 6.917 | 67.394 |
| very_large | 8 | 10.954 | 13.752 | 11.269 | 7.369 | 8.575 | 299.977 |
| extended | 4 | 8.713 | 7.712 | 6.839 | 7.673 | 7.687 | 342.599 |
| upper | 3 | 28.339 | 26.034 | 28.347 | 25.792 | 29.067 | 2583.849 |
| Total | 91 | 54.515 | 54.770 | 53.303 | 47.244 | 52.966 | 3295.320 |

Wheel-cold totals: V8_cold=53.358 ms, V9_cold=56.526 ms.

### confirmation.json — milliseconds

| Group | Queries | V8 | V9_window_auto | V9_guarded | Lehmer |
|---|---:|---:|---:|---:|---:|
| small | 30 | 0.187 | 0.207 | 0.211 | 0.042 |
| medium | 30 | 0.382 | 0.515 | 0.422 | 1.350 |
| large | 16 | 2.667 | 2.308 | 2.359 | 22.356 |
| very_large | 8 | 6.847 | 6.629 | 6.535 | 207.275 |
| extended | 4 | 8.258 | 7.954 | 8.061 | 353.129 |
| upper | 3 | 36.895 | 35.135 | 36.857 | 3765.861 |
| Total | 91 | 55.235 | 52.747 | 54.445 | 4350.013 |

Wheel-cold totals: V8_cold=56.646 ms, V9_cold=52.081 ms.

## Final interpretation
Confirmation V8 55.235 ms, V9 default 52.747 ms (~4.50% less elapsed time, 1.047x throughput), guarded 54.445 ms. Wheel-cold default 52.081 ms vs V8 56.646 ms. All 91 exact, 90 single-chart, 92 probes. The first unguarded selector slowed warm total (44.727 vs 43.847 ms); three virtual rows cut recurrence updates by ~13.8% but increased time (53.629 ms), because inclusion-exclusion seed evaluation costs increase. On second sample a fixed one-row window takes 47.244 vs 54.515 ms but should not be treated as confirmed magnitude. On final confirmation default reduces contributions from 38,656,852 to 36,647,892; 194,164 window hits, 134,224 physical rank terms, 146,743 window marking writes. Same local correction and rank prediction. These counts are not interchangeable operation types. Peak counted query allocation 1,952,168 bytes vs 2,004,784; largest temporary window 110,584 bytes; largest physical wheel 909,456 bytes including expanded metadata. Excludes total process RSS; retained multiple wheel handles may sum. The warm improvement is modest and machine dependent; no general superiority to optimized modern libraries. Modern bounds remain evaluation only.

## Reproduce
`make -C native rank rank-reference`; `PYTHONPATH=. python tools/calibrate_sc32_rank2_v9.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v9.py`; `PYTHONPATH=. python tools/calibrate_sc32_rank2_v9_window.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v9_window.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v9_confirm.py`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`. Archived first-stage data precede the bounded-window code and rankbase optimization timing conditions may vary on replay. All files retained locally; no repository push.

## Validation
38/38 rank-family tests (four new V9 tests), 45/45 documentation checks; 273 benchmark rank occurrences, 546 independent endpoints, zero observed errors. All 90 earlier src Python files preserved byte-for-byte. Full integrated suite not rerun.


---

## rank2-v10

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v10/README.md`

# SC-32-R2-V10 — पूर्णसंयुक्तचक्र

## Scope and provenance
Exact arbitrary Nth prime, x<=10^11; no lookup of prime-index answers, no enumeration of all preceding primes, no new physical wheel period, no modern counting engine in the SC path. Established sieve recurrence and integer algebra; not an attested Sanskrit primality formula. V5 prediction, V9 wheel/window construction, exact local correction and fallback retained. Modern Lehmer is an independent comparison only. Primecount/Gourdon not timed. Prior Python sources and APIs unchanged.

## Adjacent row contraction
For the pre-row count C, write b_p=C(p-1), b_q=C(q-1) for successive eligible primes p,q with q<p². Then b_q is unchanged by row p. For y>=q², two sequential rows yield C(y)-C(floor(y/p))-C(floor(y/q))+b_p+b_q, plus C(floor(y/(pq)))-b_p if floor(y/q)>=p². This uses only pre-row sources. Apply the fused high update in ascending denominator order so the larger-denominator high sources have not yet been updated; smaller low sources remain unmodified until afterward. Pair only when q²<=floor(sqrt(x)); hence all represented high states satisfy y>=q². Retire all ordinary denominators <=q after pairing, retaining the two required output states. The low chart remains sequential with grouped updates. The optimized implementation uses reciprocal division and separates the mixed-high region from the low-source region; the experimental guarded pair additionally requires p³>4*floor(sqrt(x)). Fewer destination writes are not equivalent to fewer source reads. Paired source reads are recorded separately.

## Shared tail quotient
For late-row source calculations at d=p and d=h*p, the common index q gives v=floor(x/(pq)) and v_h=floor(v/h)=floor(x/(hpq)). Here h is the first wheel-compatible prime coordinate. If a is the greatest wheel survivor <=v, the greatest survivor <=floor(v/h) equals the greatest survivor <=floor(a/h): for any eligible k, h*k is wheel compatible. Thus either precompute the corresponding low-count transform indexed by the primary low index, or use exact word reciprocal division by h directly on v. The two tail sums retain their separate limits. This saves repeated quotient calculations, not the contributions themselves. No additional witness or external algorithm. All default new routes use no additional transform array.

## Scheduling
Exploratory sample: 32 arbitrary ranks, 8 per group from seed 320310. Fixed before fresh holdout: below 1 million and at/above 500 million delegate V9; 1M–10M use combined_direct; 10M–100M use paired; 100M–500M use shared_direct. Optional shared, paired, combined, shared_direct, combined_direct, guarded_pair, guarded_combined and control profiles. No claim that every range threshold is globally optimal. Explicit small-rank calls without wheel delegate V9; pass a wheel to test new kernels at small values. V9 unchanged. The full pair and combined kernels are slower on aggregate; the default gains are small and susceptible to timing noise.

## Fresh holdout
91 ranks sampled with seed 32031091, excluding indices recovered from earlier benchmark records. Five alternating warm rounds and three wheel-cold rounds; same prepared Python objects, wheel-cold resets immutable wheel handles before each query. Timings include chart construction and local correction but not independent exact validation or Python constructor. Sum of per-group medians, not total wall time across repetitions. All profiles agree with native Lehmer; both pi(p) and pi(p-1) independently checked. All 91 queries use one complete chart. The upper group uses V9 in the automatic profile, so timing differences there are noise rather than algorithm changes.

| Group | Queries | V9 | V10_auto | V10_paired | V10_shared_direct | V10_combined_direct | Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.217 | 0.203 | 0.228 | 0.231 | 0.205 | 0.041 |
| medium | 30 | 0.390 | 0.444 | 0.349 | 0.396 | 0.409 | 1.190 |
| large | 16 | 2.798 | 2.725 | 2.462 | 2.723 | 2.798 | 30.173 |
| very_large | 8 | 6.219 | 5.477 | 6.355 | 5.627 | 5.918 | 164.920 |
| extended | 4 | 7.618 | 7.313 | 7.780 | 7.592 | 7.779 | 337.977 |
| upper | 3 | 27.032 | 27.492 | 30.072 | 30.835 | 32.002 | 2996.205 |
| Total | 91 | 44.274 | 43.655 | 47.246 | 47.405 | 49.110 | 3530.505 |

Times in milliseconds. Wheel-cold totals: V9 54.133 ms; V10 auto 50.247 ms. Warm auto improvement 1.40%; cold improvement 7.18%. Small differences should be treated cautiously.

## Work counters
The updates counter counts destination writes plus late correction groups/outputs, not all arithmetic source accesses. Pairing removes a write but adds overlap reads; shared_terms counts avoided second quotient calculations. Counters of different operation types must not be summed as equivalent work.

| Profile | Updates | Shared terms | Paired rows | Paired destinations | Paired source reads | Peak counted query bytes |
|---|---:|---:|---:|---:|---:|---:|
| V9 | 31,175,558 | 0 | 0 | 0 | 0 | 1,718,652 |
| V10_auto | 30,254,254 | 34,444 | 518 | 921,045 | 2,019,504 | 1,718,652 |
| V10_paired | 23,856,636 | 0 | 962 | 7,318,441 | 15,987,142 | 1,718,652 |
| V10_shared_direct | 31,175,558 | 159,745 | 0 | 0 | 0 | 1,718,652 |
| V10_combined_direct | 23,856,636 | 159,745 | 962 | 7,318,441 | 15,987,142 | 1,718,652 |

Default removes 921,304 counted updates; paired removes 7,318,922, but is slower. All local marking counts unchanged. Peak allocated query charts/temporary buffers for V9 and auto: 1,718,652 bytes; wheel memory separate. The default does not introduce a transform array. No new persistent wheel storage.

## Validation
41/41 rank-family tests passed, including 3 new V10 methods, and 45 documentation arithmetic checks. New independent bounded count comparisons: 3,552 (37 x values × 4 wheels × 3 extra settings × 8 profiles); 144 additional larger count comparisons (including 48 maximum-domain comparisons), 64 rank comparisons against V9; 182 independent holdout endpoint checks. Zero observed errors. Full integrated suite not rerun. 92 prior src Python files byte-for-byte unchanged. No repository push.

## Reproduce
`make -C native rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v10.py`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`; `python tools/check_documentation_examples.py`. [Exploratory data](exploratory.json) · [Holdout](holdout.json) · [Validation](validation.json). [Native implementation](../../../../native/derived/sc32_rank2_v10.inc) · [Python API](../../../../src/siddhanta_cakra/rank2_v10.py).

## Next investigation
Retain V9 as stable speed baseline; V10 optional auto. Next V11: replace repeated high-source reads with compressed row-local correction streams, accounting for memory reads, divisions and overlap terms, not only destination writes. Keep all prior versions and exact rank semantics.


---

## rank2-v11

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v11/README.md`

# SC-32-R2-V11 — पूर्णसंयुक्तचक्र

## Scope and decisions
Small-rank latency is the primary target: 1–999 and 1,000–99,999. The V10 source and earlier APIs are preserved; V11 delegates ranks above 100,000 to V10 by default. The optional dense late-correction stream is experimental. No new prime formula, modern primality algorithm, or historical Sanskrit attribution. Modern reference is the existing native Lehmer implementation, used outside SC. No Wilson formula, binary-search experiment or prime-position bounds enter this path. Primecount/Gourdon are reference only and are not benchmarked in this run.

## Fixed-coordinate small chart
For x<=4,194,304, floor(sqrt(x))<=2048. Wheel-compatible quotient coordinates and their reciprocal constants can be stored as immutable coprimality tables. These are counts of integers coprime to W and their coordinates, not prime counts or prime-index results. The generator `tools/generate_sc32_rank2_v11_wheels.py` uses only gcd. Fixed arrays for W=30,210,2310,30030 occupy 83,878 bytes excluding alignment. The small query uses stack-only low and high counting arrays, no heap allocation or coordinate-map rebuilding. Both counting arrays have capacity 548 uint32 cells; actual wheel-30 coordinates through 2048 number 546, so all other wheels fit. With precomputed wheel prefixes the rank index of each required low/source coordinate is immediate. Exact recurrence from earlier SC: C_p(y)=C(y)-C(floor(y/p))+C(p-1) for y>=p². Restore wheel primes separately. Retire ordinary high destinations d<=p after row p, preserving primary state d=1. Existing reciprocal correction is exact over the small integer domain. The V5 predictor is reused solely as a scheduling heuristic, not an exact rank formula. Each rank uses one full count followed by a bounded local correction. For small ranks use wheel 210 with reciprocal/retirement and local division; for medium ranks use wheel 30030 with reciprocal/retirement and stack-only marking of a short local interval (at most 4096 odd positions). If local marking cannot resolve the target, bounded local divisor testing continues; if that fails, the earlier exact V10 path is called. The small route tests or marks new odd divisors beyond floor(sqrt(x)) when the forward repair crosses a square-root boundary. For n=1 return 2 as the trivial case without a counting chart. Stack array accounting is conservative: 4,384 bytes for chart arrays, plus 4,096 bytes for mark buffer if used. Static coordinate storage is separate. Local mark writes are not instrumented for this small route; zero in inherited benchmark fields does not mean zero marking operations.

## Dense late-correction stream
After the low chart is complete, D[i]=lo[map[i]] for the odd-coordinate index i. Then every late correction directly reads D[(v-1)/2] rather than two dependent reads. The array is built only when final low counts fit uint16 (explicit check). It costs up to about 316 KiB at the numerical limit. Allocation failure retains original source evaluation. The mathematical contributions are unchanged. The measured runtime advantage is inconsistent; keep `stream` optional, and do not use it by default. This is a derived representation change, not a different counting algorithm.

## Fresh benchmark
Five alternating rounds, matched public nth APIs without stats in the timed query. Small and medium repeated loops to reduce timer noise. Immutable wheels prepared before timing, exact chart and local correction included. Collect operation statistics separately. Each returned rank checked at pi(p)=n and pi(p-1)=n-1 using independent native Lehmer. Final seed 321112; 361 indices absent from earlier recorded benchmark samples, although the small ranks were included in exhaustive correctness tests. Earlier first holdout seed 321111 (before medium interval marking) preserved. Final upper group resumed separately after the first invocation timed out; compare methods within each group, not total timings across invocations. Above rank 100000 default is literally the V10 route: any timing differences there are noise or wrapper overhead, not a new algorithmic speedup.

| Group | Queries | V9 ms | V10 ms | V11 ms | Lehmer ms | Optional stream ms |
|---|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.238932 | 0.282032 | 0.083355 | 0.162667 | — |
| medium | 300 | 7.608975 | 7.741527 | 4.083027 | 25.469771 | — |
| large | 16 | 4.824973 | 6.011479 | 4.319650 | 55.518584 | 6.842116 |
| very_large | 8 | 12.266047 | 10.407400 | 12.561337 | 304.877393 | 11.442164 |
| extended | 4 | 16.610598 | 17.473848 | 17.807926 | 792.031360 | 16.373999 |
| upper | 3 | 22.894772 | 22.196588 | 22.550495 | 2175.471869 | 21.339776 |

Small 1–999: 3.38x faster than V10, 2.87x than V9, 1.95x than tested Lehmer. Medium 1K–100K: 1.90x faster than V10, 1.86x than V9, 6.24x than Lehmer. These are actual matched public API measurements in this run. For both groups all 330 queries used one complete chart. No claim of overall large-rank improvement. First benchmark medium route without stack marking was only modestly faster than V10 and slightly slower than V9. Optional stream was tested for 31 larger ranks in each holdout; it has no consistent gain. Source and raw evidence: [final holdout](holdout.json), [first holdout](first_holdout.json), [validation](validation.json).

## Validation and limitations
Four V11 unit methods passed. Independent conventional sieve oracle, used only in test setup, checked all ranks 1–100000 (with all 12 profiles on 1503 rank occurrences, and 99001 additional medium default checks), 3240 count comparisons; stream checked at 20 numerical positions including 1e11 across wheels, and seven exact rank results (14 endpoints). All 361 final and 361 first holdout results matched Lehmer. All 45 documentation arithmetic checks passed. The broader rank-family invocation timed out; full integrated regression was not run. Earlier Python modules byte-identical. No live GitHub changes. Numerical limit unchanged at 1e11. Memory for static coprime/reciprocal tables is an explicit speed tradeoff. No assertion of a closed-form index formula or universal superiority over optimized primecount.

## Reproduce
`make -C native rank rank-reference`; `PYTHONPATH=. python -m unittest discover -s tests -p test_sc32_rank2_v11.py -q`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v11.py`. Public API `Rank2V11().nth(n)`; optional `strategy='stream'`; small variants `fast210`, `mark30030` and other wheel ablations. Native source `native/derived/sc32_rank2_v11.inc`; generated constants `native/derived/sc32_rank2_v11_wheels.inc`.


---

## rank2-v12

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v12/README.md`

# SC-32-R2-V12 — पूर्णसंयुक्तचक्र: primary-only chart and broader modern references

## Scope and decision
Arbitrary exact Nth-prime determination; no enumeration of all preceding primes or precomputed Nth-prime table in SC. Modern reference algorithms stay separate. Preserve V11 as the stable recommendation: V12 does not establish a robust overall runtime improvement. `Rank2V12` provides primary-only, tail-only and paired-primary experimental routes and an exploratory automatic selector. Earlier source and default APIs remain unchanged. Configured x<=10^11, maximum rank 4,118,054,813. No new historical attribution or claimed closed-form prime formula.

## Native mathematical changes
The final main count uses denominator 1. The second retained high cell is only needed for fallback prediction. In a late row p, the required high sources have denominator p (and, for the old anchor, h*p), whereas the second anchor h cannot be read as a source after the row h. Thus the anchor-specific tail corrections can be omitted. In primary-only mode the early high destination h is also retired after its final consumer, with the V10 paired variant retaining the old paired early-row updates. The low chart is still fully finalized. The final count is exact, under the existing domain and 32-bit modular high-count representation. The local correction uses the completed divisor basis and the V5 scheduling estimate. If local correction fails, release the partial chart and restart the preserved V9 exact fallback; never use a retired anchor. Rank 18 exercises this fallback (three count calls including two fallback calls). Fallback statistics aggregate count calls and updates; other detailed counters refer to the first chart only. No fallback on the final 105-query sample.

## Benchmark methods
First sample seed 321212; confirmation seed 321219, 105 ranks each, three alternating rounds. Same scalar inputs within each group; median sum of query timings, warmed setup, no stats collection or independent validation inside timed queries. Each result checked against native Lehmer and both exact count endpoints. Earlier V11 has an independent warm Lehmer implementation with small-pi and phi tables and an exact rank search. For a stronger controlled comparison, `Lehmer_same_seed`, `Meissel_same_seed`, `Legendre_same_seed` use the same V5 initial estimate (its call included in timing), then their own count and conventional independent local segmented exclusion. These are independently implemented references, not optimized primecount internals. The Meissel/Legendre references share the native reference small-pi and phi tables; Meissel/Legendre rank measurements restricted to small and medium groups. Standalone segmented enumeration tested only small and medium. SymPy 1.14.0 `prime` measured in small group with warm sieve state; not a no-cache comparison. Separate count benchmark clears SymPy expression cache before each timed call; other library immutable initialization remains outside timing. Numerical position probes in `count_benchmark.json` are count-only tests, not Nth-prime queries. No parallelism used by the measured native implementations. Group size 30,50,12,6,4,3. Different samples across versions mean cross-run totals are not matched comparisons.

## Confirmation: rank times in ms
| Group | Queries | V11 | V12 | Lehmer | Lehmer same seed | Meissel same seed | Legendre same seed | Segmented enumeration | SymPy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.035 | 0.037 | 0.045 | 0.054 | 0.055 | 0.053 | 0.789 | 0.038 |
| medium | 50 | 0.232 | 0.324 | 1.876 | 0.522 | 0.224 | 0.311 | 73.849 | — |
| large | 12 | 1.919 | 1.979 | 23.522 | 4.023 | — | — | — | — |
| very_large | 6 | 4.355 | 5.188 | 132.745 | 27.153 | — | — | — | — |
| extended | 4 | 11.419 | 10.959 | 626.607 | 117.857 | — | — | — | — |
| upper | 3 | 30.214 | 29.943 | 3212.419 | 757.730 | — | — | — | — |

Sum of group medians: V11 48.174 ms, V12 48.429 ms, previous native Lehmer 3997.215 ms, matched-seed Lehmer 907.339 ms. V12 is approximately tied with V11, not a confirmed speed gain. V12 is 18.74x faster than matched-seed Lehmer on this particular workload; earlier unseeded Lehmer comparisons conflate scheduling and counting. No universal superiority over modern methods. The confirmation V12 selector delegates below 10M and 100M–500M to V11, uses paired-primary for 10M–100M, primary-only for >=500M. Timing differences on delegated groups are noise/wrapper differences. The confirmation does not validate a robust gain from the new selection. Keep experimental. First sample used a different V12 selector, preserved for audit.

## Operation counts
Confirmation: V11 34,096,498 counted updates, V12 33,940,134; V11 6,995,980 late terms, V12 6,859,804. Both 105 complete charts, zero fallback; V12 discarded 9 anchors. Actual count savings small because the anchor represents a relatively small fraction of the work and because the early-row choices differ. No memory reduction claim.

## Modern methods including primecount
The documented primecount C API includes `primecount_nth_prime`, `primecount_pi` and thread control (https://github.com/kimwalisch/primecount/blob/master/include/primecount.h). Its default counting algorithm is Gourdon; its Nth-prime routine combines counting with a local sieve. The CLI offers Legendre, Meissel, Lehmer, LMO, Deleglise–Rivat, Gourdon and sieve counting (https://github.com/kimwalisch/primecount). Primesieve supplies exact nth-prime and segmented generation APIs (https://github.com/kimwalisch/primesieve/blob/master/doc/C_API.md). Actual libraries and CLI not installed in the execution container; direct network DNS failed and Debian package download attempts failed. No timings for primecount, primesieve, LMO, Deleglise–Rivat or Gourdon were obtained. `external.json` records the missing dependencies. No substitution of the local reference for the actual library. MR, BPSW, AKS, ECPP and GMP primality do not determine rank by themselves; they are not the same task and were not used to benchmark exact Nth-prime determination. A complete modern ranking remains pending.

## Reproduce
`make -C native rank rank-reference rank-v12-reference`

`PYTHONPATH=. python tools/benchmark_sc32_rank2_v12.py`

`PYTHONPATH=. python tools/benchmark_sc32_rank2_v12_counts.py`

`PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank2_v12.py' -q`

For actual modern library comparisons, install primecount and primesieve in a network-enabled environment. Debian example: `sudo apt install primecount-bin libprimecount-dev libprimesieve-dev primesieve-bin`. The reference-only script detects actual installed libraries or accepts `PRIMECOUNT_LIB`/`PRIMESIEVE_LIB` absolute paths. Run `PYTHONPATH=. python tools/benchmark_sc32_rank2_v12_external.py --threads 1`. It reads exactly the same ranks and expected outputs as the final benchmark; actual primecount endpoints checked if available. Also times the count algorithms through CLI with process startup clearly included, at one sample per rank group and practical scale caps for slower algorithms; timeouts marked, not silently dropped. Optional multi-thread reference runs must be labelled separately. This harness was run here and recorded unavailable libraries, not performance.

## Validation
Four new unit tests passed: 4,644 bounded count comparisons, 832 bounded rank comparisons, 12 maximum count checks, 8 boundary endpoints, and actual fallback at rank 18. Two samples total 210 rank occurrences, 420 independent count endpoints, zero observed rank errors. All 45 documentation arithmetic checks passed. Complete rank-family invocation timed out; full integrated suite not run. All 94 prior source Python modules unchanged. No live GitHub commit.


---

## rank2-v13

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v13/README.md`

# SC-32-R2-V13 — पूर्णसंयुक्तचक्र: symmetric late-row contraction

## Scope
Exact arbitrary Nth-prime rank determination, not preceding-prime enumeration or a precomputed answer table. Preserves V5 scheduling and V11 small-rank paths; V13 default uses V11 below 100,000, symmetric primary-only counting otherwise. Existing wheel selection and virtual rows unchanged. Optional `symmetric_paired` combines V10 paired early rows with the new tail; it reduces writes but is not the default. Modern algorithms are reference-only. These are derived counting relationships, not claims of historical Sanskrit primality algorithms. Numerical position limit remains 10^11, maximum rank 4,118,054,813. No domain expansion: the existing 32-bit modular high-count storage must be revalidated or widened before that.

## Derivation — सममिति + बहुचक्र + अभेद
Let r=floor(sqrt(x)). Let the low chart finish through divisor rows <=cut, with cut at least floor(sqrt(r)). Let `ps` be the ordered primes outside the wheel through r, `j` their zero-based ranks, and `start` the first index after cut. For a retained high source denominator p in the late rows, the old tail corrects its early state by the sum of C(floor(x/(p*q))) - index(q) over cut<q<p and q²p<=x. All arguments are <=r because p*q>=r+1 and x<(r+1)^2. This counts triples with cut<q<p, q<=k, p*q*k<=x. Interchanging the finite sum fixes q. Separate k=q: its contribution is max(0,C(min(r,floor(x/q²)))-index(q)-1). For k>q and p>q the admissible (p,k) region is symmetric. Count the half p<=k twice, subtract the diagonal once. For fixed q, sum over q<p<=min(r,floor(sqrt(x/q))) of 2*(C(floor(x/(q*p)))-index(p))-1. Thus one shorter triangular traversal plus boundary counts yields precisely the former triple correction. The base late source sum is unchanged. Accumulate modulo 2^32 for retained high state; final count lifts uniquely within the unchanged domain. The low divisor basis and repair remain exact. No new prime-counting algorithm is called inside SC. This is a finite combinatorial rearrangement of the existing SC recurrence, akin to ordered factor-product counting. It does not establish a new asymptotic complexity bound.

## Fresh holdout
111 arbitrary ranks, seed 321391, three alternating rounds. Warm immutable wheel/reference setup outside timing, all counting and local rank correction included. Independent Lehmer endpoint checks outside timing. Matched Lehmer uses same V5 prediction with independent count/repair. Meissel/Legendre matched only tested in small and medium groups. Exact same ranks, all results agree. Default symmetric route was selected before this holdout; paired is a comparison. Sum of group median times, not the median of one aggregate run. All times ms.

| Group | Queries | V11 | V12 | V12 primary | V13 symmetric | V13 paired | Matched Lehmer | Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.029167 | 0.036199 | 0.075304 | 0.036134 | 0.034123 | 0.050103 | 0.042886 |
| medium | 50 | 0.301511 | 0.288684 | 0.615765 | 0.300380 | 0.278800 | 0.519442 | 1.959178 |
| large | 16 | 2.616784 | 2.809584 | 2.731475 | 2.137325 | 2.026942 | 5.044925 | 32.512841 |
| very_large | 8 | 5.307215 | 5.085683 | 5.507730 | 4.460754 | 4.328318 | 28.169116 | 151.846092 |
| extended | 4 | 8.495421 | 7.645519 | 7.045522 | 6.073316 | 6.290195 | 68.343969 | 339.278558 |
| upper | 3 | 23.126175 | 24.771832 | 22.653047 | 19.280417 | 22.613990 | 525.025027 | 2639.915663 |
| Total | 111 | 39.876273 | 40.637501 | 38.628843 | 32.288326 | 35.572368 | 627.152582 | 3165.555218 |

## Operation totals
| Operation | V12 primary | V13 symmetric | V13 paired |
|---|---:|---:|---:|
| calls | 119 | 111 | 111 |
| one_chart | 109 | 111 | 111 |
| updates | 27739775 | 23114024 | 16555290 |
| tail_terms | 5537189 | 877675 | 877675 |
| tail_sources | 135194 | 128565 | 128565 |
| symmetric_terms | 0 | 877675 | 877675 |
| boundary_groups | 0 | 3945 | 3945 |
| fallback_calls | 8 | 0 | 0 |

Late terms count low-count lookups in the tail; boundary groups and other overhead are separate. V12 primary includes fallback probes on two small ranks; for a clean tail-only example P(4,118,054,813)=99,999,999,977, 2,025,525 old tail terms vs 280,738 new symmetric terms with same wheel and no fallback. V13 default uses the V11 route for small ranks; no claimed new small-rank speedup. Peak counted per-query memory for holdout remains 1,838,292 bytes (excludes persistent wheels and total process RSS). Fully paired profile reduces destination updates further but is slower overall.

## Independent count-only diagnostic
| x | pi(x) | V12 | V13 symmetric | V13 fixed | Lehmer | Meissel | Legendre | SymPy |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 271849 | 23792 | 0.031224 | 0.007223 | 0.004675 | 0.002156 | 0.001974 | 0.001165 | 0.732797 |
| 1934789 | 144448 | 0.016194 | 0.011423 | 0.009604 | 0.011023 | 0.004222 | 0.003769 | 1.764610 |
| 7931759 | 535489 | 0.030129 | 0.023208 | — | 0.016965 | 0.009792 | 0.009955 | 4.530775 |
| 83492761 | 4861227 | 0.146228 | 0.119477 | — | 0.256213 | 0.036839 | — | 22.002587 |
| 932547131 | 47586796 | 0.645350 | 0.616980 | — | 3.272410 | — | — | — |
| 7164382591 | 331052359 | 2.624542 | 1.809672 | — | 24.728493 | — | — | — |
| 91822715133 | 3794665700 | 10.874843 | 8.465259 | — | 297.285253 | — | — | — |

Three warm runs, same positions as V12 count diagnostic, SymPy cache cleared. Fixed chart is inherited V11 stack count exposed explicitly, not a new algorithm. Meissel and Legendre remain faster on smaller tested positions; larger symmetric counts improve. Actual primecount and primesieve still missing. `curl` attempt to GitHub failed DNS resolution. No timings for LMO, Deleglise–Rivat, Gourdon or optimized library nth-prime. Reference harness retained and updated to use exactly V13 holdout ranks; only real installed library timings are recorded.

## Validation and reproducibility
Five new test methods passed; 3,096 bounded count comparisons, 624 bounded rank comparisons, six explicit triple-symmetry examples, 72 larger-count comparisons, boundary and actual fallback checks. 222 holdout endpoint checks. 45 documentation checks passed. Broader rank family timed out after 25 seconds; no full-suite pass claimed. All 95 earlier src Python files unchanged. No GitHub commit.

`make -C native rank rank-reference rank-v12-reference`

`PYTHONPATH=. python -m unittest discover -s tests -p test_sc32_rank2_v13.py -q`

`PYTHONPATH=. python tools/benchmark_sc32_rank2_v13.py`

`PYTHONPATH=. python tools/benchmark_sc32_rank2_v13_counts.py`

`PYTHONPATH=. python tools/benchmark_sc32_rank2_v13_external.py --threads 1`

[Benchmark](benchmark.json) · [Count benchmark](count_benchmark.json) · [External status](external.json) · [Validation](validation.json).


---

## rank2-v14

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v14/README.md`

# SC-32-R2-V14 — पूर्णसंयुक्तचक्र

## Scope and release decision
Exact arbitrary scalar Nth prime; same V5 predictor, same exact local correction and fallback. No prior-prime enumeration or stored prime answers in SC. No expansion beyond x=100,000,000,000, maximum rank 4,118,054,813. Modern algorithms are independent references only. Derived mathematical arrangements, not claims of historical Sanskrit algorithms. V14 auto is experimental; recommended strategy="stable" uses the new small chart through rank 100,000 and V13 above that. No GitHub changes.

## Mathematical relationships

### अभेद + दृष्टि — sparse early high-state retirement
The high recurrence reads state d*p for destination d at row p. In the reverse dependency expansion from final primary denominator 1 and late prime denominators, each added divisor row is earlier than the already-selected rows. Consequently, a needed denominator cannot contain a prime from a row that has already completed, except the terminal retained prime denominator (which belongs to a later row). At the start of row p, retain only d>p with lo[i]!=lo[i-1], plus the primary state. This low difference identifies coordinates not excluded by preceding rows. The source d*p for a retained destination is still live in the preceding row, and the primary source p is retained until used. The implementation compacts the active index array, leaving current-row composites until the next row. Tested sparse route reduces updates but is slower due to the additional reads and compaction; optional only.

### सम्बन्ध + संक्षेप — reuse seed quotient
Let Q[d]=floor(x/d). Then floor(x/(d*p))=floor(Q[d]/p), exactly. In the low-source region, d>r/p where r=floor(sqrt(x)), hence Q[d] < p*(r+1); p<=max(floor(sqrt(r)), first eligible prime). In the configured domain this is below 2^32. Store 32-bit seed quotients and use a shared row-wide reciprocal plus integer correction, rather than rereading a reciprocal per coordinate. Values for other regions are truncated but never consumed by this low-source loop. The cached values are per query and are freed after early rows. The grouped endpoint still uses original reciprocal arithmetic.

### सममिति + सन्धि — low row range updates and fixed small symmetry
The contiguous equal-correction low-row range can be traversed forward, because the source index lies below the first destination and the delta has already been captured. This permits compiler vectorization but no specific vector ISA is required. The optional group2 profile changes the grouped high-row cutoff from 4 sqrt(x/p) to 2 sqrt(x/p). V14 small uses the existing V11 immutable coprimality coordinates through root 2048, applies V13 finite symmetric triple-tail contraction, and repairs locally with the V11 stack marking routine. No prime ranks or counts are precomputed. The small chart count domain is x<=4,194,304. The small rank domain is N<=100,000.

## Fresh experimental auto holdout
231 arbitrary ranks, seed 32141971, five alternating rounds, group median sums in ms. Wheel/reference initialization and independent endpoint verification outside timing. Public Python calls, not isolated native-kernel timing. Reference uses matching predictor.
| Group | Queries | V13 | V14 | Lehmer_matched | Meissel_matched | Legendre_matched | sparse | vector | quotient_cache |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| small | 50 | 0.055901 | 0.048284 | 0.087061 | 0.083649 | 0.088036 | — | — | — |
| medium | 150 | 0.820090 | 0.602557 | 1.351868 | 0.662833 | 0.680399 | — | — | — |
| large | 16 | 2.083491 | 1.944252 | 5.011438 | — | — | 2.368878 | 1.800285 | 2.008600 |
| very_large | 8 | 4.874400 | 4.872852 | 37.119415 | — | — | 6.381045 | 5.172094 | 5.080402 |
| extended | 4 | 6.996732 | 8.336109 | 85.255023 | — | — | 9.800527 | 7.305558 | 7.367759 |
| upper | 3 | 18.395737 | 17.648245 | 455.181502 | — | — | 25.528669 | 17.969581 | 16.946671 |

V13 total 33.226351 ms; V14 auto 33.452299 ms (0.68% slower); matched Lehmer 584.006307 ms. All 231 ranks exact, one chart each. Small/medium improved, extended regressed. Sparse larger-rank updates 19,091,007 vs V13 23,588,630 (19.07% fewer), but slower in all four large groups. 99,199 coordinates retired. Auto updates 23,736,514 vs 23,790,209, only 53,695 fewer. Peak counted upper query storage 2,087,168 vs 1,899,488 bytes. Counts exclude total process allocation.

## Conservative stable route: independent confirmation
231 further random ranks, seed 32149173. The stable route was selected after the first holdout, before this second sample; larger ranks call the same V13 kernel, so timing differences in those groups are noise rather than an algorithmic gain.
| Group | Queries | V13 | V14_stable |
|---|---:|---:|---:|
| small | 50 | 0.060258 | 0.052025 |
| medium | 150 | 0.889001 | 0.657749 |
| large | 16 | 1.360282 | 1.250581 |
| very_large | 8 | 4.032962 | 3.708002 |
| extended | 4 | 7.584477 | 7.309449 |
| upper | 3 | 21.431541 | 21.967283 |

Total 35.358521 vs 34.945089 ms (1.17% reduction; not strong evidence of whole-workload acceleration). All 231 one-chart, independent endpoints exact. Medium group ~26% reduction in each holdout.

## Count-only diagnostic
Public API/reference wrapper timing, not a pure native kernel comparison. The independent reference uses a prepared small prime-count prefix and phi table (through 316,228 and 64 rows respectively); its results should not be interpreted as universal modern algorithm bounds.
| x | π(x) | V13 | V14 | V13 fixed | Lehmer | Meissel | Legendre |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 271849 | 23792 | 0.004499 | 0.002117 | 0.002556 | 0.008562 | 0.008197 | 0.008769 |
| 1934789 | 144448 | 0.009992 | 0.005024 | 0.007685 | 0.017616 | 0.010097 | 0.010062 |
| 4194304 | 295947 | 0.015020 | 0.008850 | 0.014164 | 0.020451 | 0.011872 | 0.012273 |
| 7931759 | 535489 | 0.021438 | 0.020267 | — | 0.026590 | 0.016209 | 0.016264 |
| 83492761 | 4861227 | 0.111288 | 0.084095 | — | 0.286409 | 0.046996 | — |
| 932547131 | 47586796 | 0.473301 | 0.450129 | — | 3.329495 | — | — |
| 7164382591 | 331052359 | 1.723200 | 1.629410 | — | 23.128123 | — | — |
| 91822715133 | 3794665700 | 8.164219 | 8.555034 | — | 285.070770 | — | — |

Meissel still faster at 7,931,759 and 83,492,761. Primecount/primesieve library and CLI not found; actual external harness executed and recorded missing status. LMO, Deléglise–Rivat and Gourdon pending. No surrogate figures.

## Validation
462 fresh rank occurrences; 924 exact independent Lehmer endpoint checks, all one chart. 100,000 exhaustive small ranks against independent sieve; 1,212 fixed small count comparisons, 5,760 bounded count comparisons, 60 larger count comparisons against V13, 12 additional independent endpoint checks. Five new test methods passed. Full rank-family regression log records 59/59 passed (before addition of conservative stable routing; new test suite and stable holdout passed after routing). 45 documentation checks passed. Full integrated repository suite not rerun. Earlier modules preserved.

## Open work
Retain V13 large chart as stable baseline; pursue more substantial early complexity reduction, e.g. reverse dependency contraction without sparse compaction overhead, and cheaper count-only operations at intermediate x. Domain extension must widen or revalidate 32-bit modular arithmetic and seed quotient limits. Actual primecount comparison remains blocked by missing libraries; harness supplied.


---

## rank2-v15

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v15/README.md`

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


---

## rank2-v16

Source: `historical/original/siddhanta-ganita/shared/dossiers/siddhanta-cakra/cycle-32/rank2-v16/README.md`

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
