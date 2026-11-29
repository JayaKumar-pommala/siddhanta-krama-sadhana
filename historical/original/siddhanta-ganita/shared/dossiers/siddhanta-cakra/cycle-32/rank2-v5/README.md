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
