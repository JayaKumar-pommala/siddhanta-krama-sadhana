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
