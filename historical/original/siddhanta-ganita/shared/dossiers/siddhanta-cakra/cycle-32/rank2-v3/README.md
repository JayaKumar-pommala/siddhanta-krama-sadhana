# SC-32-R2-V3 — पूर्णसंयुक्तचक्र: grouped corrections and exact low-row reuse

## Scope
Exact arbitrary Nth prime with numerical boundary 10^11, no preceding-prime enumeration, no rank-to-prime lookup table, no cross-query cache. Previous engines remain unchanged. The SC chart is a derived implementation of established combinatorial prime counting and wheel exclusion, not a claim of historical Sanskrit primality algorithms. Native Lehmer is a separate modern reference only. No new closed form.

## Mathematical improvements
For the existing wheel W, denote the ordered surviving coordinates by v_i. The high chart at row p uses q=I(floor((x/p)/v_i)), where I returns the wheel predecessor index. All consecutive denominators v_i through floor((x/p)/v_q) share the same q, because their quotient remains at or above v_q and cannot increase. Consequently their correction lo[q]−lo[I(p−1)] is identical. Compute it once and subtract from the complete contiguous high-array run. Use grouping only beyond a scale-dependent cutoff v_i>k*floor(sqrt(x/p)); k=1,2,4 tested, k=4 chosen for `grouped_late`. Direct 32-bit quotient arithmetic when x/p fits, otherwise uint64. High cells are still written individually, so group cells do not equal avoided arithmetic updates. Counted groups use two quotient divisions instead of one per grouped cell, so the approximate reduction within grouped region is group_cells−2*group_runs, excluding other arithmetic. The mathematical recurrence is unchanged.

Low chart states after each p row depend only on the completed divisor rows and wheel, not on x, provided the coordinates lie within the available root. `snapshots` and `combined*` retain exact low-row vectors from the first suitable probe, with at most 1 MiB payload and 64 rows. On subsequent probes with root no larger than snapshot root, reuse the cached state after the matching row and skip that row's low updates. For larger roots fall back to ordinary recurrence; do not extend a cached row with unverified values. Copy the last reused state to the mutable low array when needed, including at local repair. The high chart is still reconstructed for each probe. No cross-query result reuse, no external primality calls. Snapshots incur memory and copying costs. The grouped-late profile (without snapshots) was selected from exploratory results before holdout, preserving V2 memory. `combined_late` remains optional.

## Fresh holdout (seed 3202463)
91 arbitrary indices in six groups, five alternating rounds, identical rank queries. Time includes chart construction/local correction; excludes independent exact endpoint verification. Native Lehmer precomputation measured separately. Exploration seed 3202462; the first exploration recorded before optimizing division width and threshold. Group medians in milliseconds:

| Group | Queries | R2 | V1 | V2 compact | V3 grouped late | V3 combined late | Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.134 | 0.119 | 0.130 | 0.143 | 0.152 | 0.040 |
| medium | 30 | 1.401 | 1.096 | 1.072 | 1.065 | 1.153 | 1.243 |
| large | 16 | 15.115 | 9.810 | 11.015 | 10.152 | 10.174 | 24.202 |
| very_large | 8 | 63.460 | 30.711 | 31.737 | 27.878 | 26.604 | 175.199 |
| extended | 4 | 81.461 | 34.449 | 36.399 | 30.140 | 28.323 | 277.033 |
| upper | 3 | 406.420 | 166.780 | 167.006 | 119.149 | 120.350 | 2424.787 |
| Sum of medians | 91 | 567.991 | 242.965 | 247.358 | 188.528 | 186.755 | 2902.504 |

| Work | V2 compact | V3 grouped late | V3 combined late |
|---|---:|---:|---:|
| calls | 175 | 175 | 175 |
| updates | 135,136,925 | 135,136,925 | 129,012,535 |
| group_runs | 0 | 1,041,299 | 1,041,299 |
| group_cells | 0 | 51,456,207 | 51,456,207 |
| reused_cells | 0 | 0 | 6,124,390 |
| snapshot_cells | 0 | 0 | 4,241,633 |
| local_marks | 5,987,540 | 5,987,540 | 5,987,540 |
| peak_bytes | 1,697,836 | 1,697,836 | 2,680,012 |

Grouped-late is 1.31x faster than V2 on the sum of holdout medians, and 15.40x faster than the tested warm native Lehmer. Aggregate heavily weighted by large ranks. Combined-late is slightly faster overall but requires additional memory; difference between V3 variants is small. Peak bytes refer to chart arrays/local temporary buffers and optional snapshot payload, not RSS. Exact numerical low-state reuse avoids 6,124,390 low updates; snapshot copy count is 4,241,633 cells. All 175 complete rank probes still reconstruct high states. Grouping removes repeated quotient calculations, not actual high chart writes. The local interval policy is unchanged. Small ranks still favor Lehmer. Optimized primecount/Gourdon were not benchmarked.

## Validation and reproduction
182 final benchmark rank occurrences, 364 exact endpoints independently checked with Lehmer, no discrepancies. Three new test methods pass (6,504 bounded count and 4,872 bounded rank comparisons against a separately generated test sieve; explicit reuse and boundary checks). All 16 rank-family regression methods passed. 45 documentation checks passed. Full integrated suite attempted twice but exceeded execution limit; no full-suite pass asserted. Earlier 84 src Python modules byte-for-byte preserved. Max rank verified P(4,118,054,813)=99,999,999,977; next rank rejected. `make -C native all rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v3.py`; repeat `--holdout`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`; `python tools/check_documentation_examples.py`. [Native](../../../../../native/derived/sc32_rank2_v3.inc), [Python API](../../../../../src/siddhanta_cakra/rank2_v3.py), [tests](../../../../../tests/test_sc32_rank2_v3.py), [exploration](benchmark.json), [first exploration](first_benchmark.json), [holdout](holdout.json), [validation](validation.json). No GitHub commit.

## Next
V4: reuse high quotient differences between probes where dependencies can be certified, or reduce complete probe count via verified anchor selection; retain exact endpoints and independent queries. Do not add a modern counting engine inside SC.
