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
