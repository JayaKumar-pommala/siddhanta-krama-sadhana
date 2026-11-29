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
