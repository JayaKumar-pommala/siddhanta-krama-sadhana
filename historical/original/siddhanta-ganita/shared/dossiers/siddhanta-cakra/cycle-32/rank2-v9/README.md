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
