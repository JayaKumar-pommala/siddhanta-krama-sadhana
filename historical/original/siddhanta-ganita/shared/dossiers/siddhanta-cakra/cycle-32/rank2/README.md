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
