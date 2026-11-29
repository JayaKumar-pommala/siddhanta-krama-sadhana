# SC-25 — एकीकृतचक्र — Unified direct determination

## Scope
SC-only consolidation of SC-22–24; no new primality predicate or certificate construction. Native unsigned 64-bit, exact through B² (100 million by default); beyond that, candidate only. Earlier APIs unchanged. Modern exact MR and GMP are controls, not used inside SC25. The exact small bitmap uses ordinary sieve-style multiple marking of the existing divisor basis, not a newly discovered algorithm.

## Mathematical consolidation
For odd N, the first support condition uses 15015=3×5×7×11×13. Direction and rhythm depend on N mod 840. Their common period is lcm(15015,840)=120120. A single 16-bit code per odd residue holds eligibility, direction x, sign and rhythm schedule; 60,060 entries. Alternatively split into 840 positions and a 143-position support chart (11×13). Both preserve the remaining support tests through 61 and all SC24 predicates. The fused layout removes one remainder lookup, but larger memory may offset savings. Three layouts verified for 60,060 odd inputs (120,120 pairwise comparisons); all 12 exposed profiles tested against SC24 on 70,199 inputs each.

Exact small chart: for odd N≤1,000,000 store one bit at index floor(N/2). Mark odd multiples from p² for each existing prime p≤1000; mark 1 separately. Every composite in the interval has a prime divisor ≤1000, so surviving entries are exact. This is a conventional bounded sieve representation of the earlier divisor-coverage rule; it does not extend its guarantee. Even numbers and 2 handled separately. One million plus one statuses were compared against exact MR. Bitmap uses 62,501 allocated bytes; added SC25 tables and padding total 184,448 bytes. Constructor builds all new tables, even for profiles that do not use the bitmap. The trace alternative retains SC23/24 predecessor rules in Montgomery representation; no change in predicate. Sevenfold cross-representation comparisons: 89,352 (1,241 moduli × 3 traces × 6 indices × 2 signs × 2 prefix settings).

## Benchmark
Median milliseconds of three alternating rounds, seed 250071, identical uint64 buffers. Construction, packing, independent passed-only validation excluded. Known labels obtained outside timing using the existing exact MR control; passed union separately checked using bounded Python primality. No observed errors in any profile. Prime-only subset and changing workload repeat some inputs. No claim of equal mathematical guarantee above B². All profiles enforce SC24 sevenfold except explicit no7 ablation (unit-tested only).

| Dataset | Inputs | Prime labels | SC22 | SC24 seven | SC24 prefix | SC25 separate | SC25 fused | SC25 split+bitmap | SC25 all | GMP | Exact MR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1,000,000 | 23,280 | 84.613 | 85.384 | 83.299 | 89.079 | 85.437 | 82.352 | 89.766 | 222.854 | 143.645 |
| prime_only | 23,280 | 23,280 | 26.236 | 26.981 | 24.988 | 27.043 | 26.294 | 27.648 | 33.947 | 148.565 | 78.094 |
| fresh_odd_u64 | 1,000,000 | 46,398 | 150.934 | 153.626 | 154.212 | 154.436 | 152.506 | 154.252 | 171.285 | 427.894 | 276.681 |
| mixed_64bit | 10,000 | 2,560 | 2.492 | 2.717 | 2.448 | 2.556 | 2.703 | 2.603 | 2.612 | 9.307 | 7.179 |
| adversarial | 489 | 0 | 0.226 | 0.235 | 0.231 | 0.244 | 0.227 | 0.247 | 0.218 | 0.723 | 0.255 |
| fresh_carmichael | 1,181 | 0 | 0.717 | 0.706 | 0.679 | 0.668 | 0.794 | 0.708 | 0.657 | 1.796 | 0.649 |
| changing_workload | 21,181 | 931 | 3.949 | 3.730 | 3.614 | 3.637 | 3.788 | 3.830 | 3.900 | 10.392 | 6.684 |
| dense_small | 1,000,000 | 78,498 | 21.246 | 18.915 | 19.634 | 20.727 | 21.081 | 2.417 | 3.785 | 133.736 | 129.082 |

The full-width gains are not robust. The dense small-number batch shows the main gain: cached exact lookups instead of repeated GCD. This is not a fair comparison with a direct contiguous-range sieve; a sieve should remain preferred for generating all primes in a range. Montgomery trace is slower on prime-rich/random full-width inputs. All-enabled profile is not fastest. Construction medians (9 repetitions, Python prime-basis preparation included): SC24 6.039 ms, SC25 6.039 ms. Added tables 184,448 bytes.

## Reproduce
`make -C native`; `python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`; `PYTHONPATH=. python tools/benchmark_sc25.py`; `PYTHONPATH=. python tools/benchmark_sc25_setup.py`. API `Ekikrta().run([n],mode='split_small')`. Earlier defaults preserved; SC25 API default `fused_small_prefix` is an experimental selection, not proven optimal. No live GitHub changes.

## Next direction
Prioritize exact small-number lookup when a reusable chart fits; for full-width inputs, measure actual modular arithmetic bottlenecks before adding further chart conditions. Keep exact classification distinct from candidate screening.

## Integrated validation
303/303 tests and 45/45 documentation arithmetic checks passed. All 70 prior Python source modules preserved byte-for-byte. 3,056,131 benchmark occurrences; 174,947 independently checked passed occurrences; zero observed label errors.
