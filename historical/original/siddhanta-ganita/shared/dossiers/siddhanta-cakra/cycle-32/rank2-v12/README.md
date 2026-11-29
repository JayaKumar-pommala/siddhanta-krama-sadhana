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
