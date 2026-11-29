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
