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
