# SC-24 — समन्वयचक्र — Synchronized direct determination

## Scope and provenance

SC-only research on the existing SC23 source. Native LP64 unsigned 64-bit input, existing small-divisor coverage and conditional power/trace tests, no recursive certificate generation. This cycle adds derived schedule and algebraic predecessor rules, not authenticated Sanskrit historical primality rules. Modern GMP and bounded Miller–Rabin are only comparison and validation controls; they are not called as classifiers in the SC query. GMP arithmetic is reused. Status 1 exact within configured divisor coverage B² (100 million by default), 2 candidate beyond, 0 composite, 3 invalid. Prior profiles and defaults retained.

## Mathematical results

For odd N, e=(N−1)/2 and f=(N+1)/2 are consecutive. When 3 does not divide N, one and only one is a multiple of 3. N mod 840 determines eligibility for the original odd-index power triple rule, extended trace triple rule, odd-index trace fifth rule and new odd-index trace seventh rule. Existing adaptive direction and sign are obtained from the same residue. Fallback direction uses existing SC23 fallback. Priority is 3, 5, 7; do not replace a stronger existing rhythm with an alternative. There is no claim of shared numerical power/trace states: different bases and recurrences preclude simply equating them. Lookup synchronization is the implemented interaction. 

For v=V_j and s∈{−1,1}, V_(7j)=v⁷−7v⁵+14v³−7v, and V_(7j)−2s=(v−2s)(v³+s v²−2v−s)². Thus a prime modulus requires at least one factor to vanish. A composite can satisfy a product condition via distinct prime factors, so the predecessor rule can strengthen screening. Only use this for an odd trace index divisible by seven; otherwise maintain the earlier chain. This implies the original endpoint and cannot reject primes satisfying the original condition. It is not a complete primality theorem.

## Measured benchmark

Median ms of five alternating rounds; same numerical buffers, initialization/packing and independent validation excluded. Initial run overlapped unit test execution in part; clean repeat retained as primary, both datasets generated with seed 240029. Prime-only subset repeats prime inputs from random batch. All controls independently labelled before timing; bounded Python exact check on union of passed inputs after timing. No false positive/negative in either run. The modern controls provide different guarantees. Native-prefix profile uses existing native arithmetic, not a new primality algorithm.

| Dataset | Inputs | Prime labels | SC22 conditional | SC23 extended | SC24 sync | SC24 seven | SC24 prefix | SC24 native prefix | GMP | Exact MR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1,000,000 | 22,940 | 81.022 | 82.425 | 81.389 | 82.495 | 81.396 | 93.390 | 224.864 | 145.390 |
| prime_only | 22,940 | 22,940 | 27.828 | 26.978 | 27.165 | 27.290 | 26.740 | 28.314 | 154.500 | 79.182 |
| fresh_odd_u64 | 1,000,000 | 46,385 | 160.072 | 157.030 | 155.720 | 158.110 | 153.884 | 173.861 | 437.703 | 282.050 |
| mixed_64bit | 10,000 | 2,560 | 2.646 | 2.590 | 2.559 | 2.770 | 2.601 | 2.482 | 9.199 | 7.260 |
| adversarial | 489 | 0 | 0.265 | 0.229 | 0.226 | 0.233 | 0.227 | 0.203 | 0.696 | 0.235 |
| fresh_carmichael | 1,181 | 0 | 0.656 | 0.689 | 0.656 | 0.687 | 0.691 | 0.693 | 1.833 | 0.643 |
| changing_workload | 21,181 | 893 | 3.501 | 3.723 | 3.643 | 3.815 | 4.001 | 4.098 | 10.277 | 6.124 |
| dense_small | 1,000,000 | 78,498 | 18.606 | 19.898 | 19.136 | 19.524 | 19.417 | 19.841 | 136.157 | 128.509 |

The synchronized profiles are not consistently faster than SC22 or SC23. The sevenfold operation shortens the ladder but introduces cubic evaluation; native prefix helps the selected adversarial subset and hurts large random workloads. Keep experiments optional.

## Arithmetic eligibility analysis

- primes: 22,940
- eligible_table_directions: 21,516
- power_triple: 5,721
- trace_triple: 10,802
- trace_fifth: 1,058
- trace_seventh: 713
- seventh_ladder_products_saved_before_terminal: 3,954

Ladder product savings are estimated from bit lengths (two products per eliminated full step), not measured complete modular-operation counts, and exclude the cubic check and other overhead. All 713 seventh-eligible positions use the existing table direction. No full proof constructed in determination.

## Reproduce

`make -C native`; `python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`; `PYTHONPATH=. python tools/benchmark_sc24.py`; `PYTHONPATH=. python tools/analyze_sc24_synchronization.py`. New sources: `native/derived/sc24_samanvaya.inc`, `src/siddhanta_cakra/samanvaya.py`, `tests/test_sc24_samanvaya.py`. Python API: `Samanvaya().run([n], mode='seven')`; `sync`, `prefix`, `native_prefix`, `live`, `live_all` and other ablations. Build requires GCC-compatible uint128 and GMP. 299 tests and 45 doc arithmetic checks passed. No live GitHub commit.

## Next direction

Stop expanding higher-order endpoint identities without a cost model. Explore synchronized support/direction lookup and trace arithmetic only where savings exceed construction or polynomial cost; stress-test prime-rich and composite-rich inputs with the same exact-label validation.
