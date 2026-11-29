# SC-26 — बहुचक्र — Simultaneous mathematical charts

## Scope and provenance
Continue SC-25's fixed `fused_small_prefix` direct classification (mode 85). No new external primality algorithm, curve search or recursive certificate is used. The Sanskrit names designate independently derived computational structures, not authenticated historical primality algorithms. Established modular divisibility, GCD, sieve-style strided marking and memoization are used transparently. Old APIs and defaults are retained. Native LP64/unsigned 64-bit only.

## Formulas and exact exclusions
For the verified non-wrapping increasing arithmetic progression `N_i=A+i*d`, each prime `p` in the existing support through 61 supplies a periodic chart. If `p` does not divide `d`, the excluded index is `i = -A*d^(-1) mod p`; the implementation obtains it with at most p residue advances, then marks every p-th position. If `p|d`, every index is excluded when `p|A`, otherwise none. This eliminates redundant individual wheel reductions, but still incurs marking and input-verification costs. Small inputs use SC25's exact bitmap, avoiding the `N=p` exception. The byte-marked and bit-marked paths both restore original input order. A fixed direction code is reused when `840|d`; if no such fixed period, compute the code independently for each surviving input. No modular power or trace state is transferred between different moduli.

The final `group` profile first verifies every difference before using the common-factor rule. Let `g=gcd(A,d)`. Then `g|N_i` for every i; if `g>1` and `A>g`, every member is composite, even when g is beyond the previous small-prime support. If A=g>1, only the first member needs classification. A=0, constant streams, decreasing streams, and wraparound are treated separately. Exact same-key cache reuse does not convert candidate status into proof. Cache entries compare the full uint64 key, so collisions can cause recomputation but not incorrect status reuse. Cache lifetime is one query; 65,536 slots, typically 1 MiB on LP64. The group profile routes small-endpoint batches to the scalar bitmap; otherwise it verifies a progression or uses a bounded 128-input repeat probe, choosing adjacent reuse or full cache. A missed pattern affects performance, not correctness.

## Profiles
- `scalar`: unchanged SC25 fixed baseline; `adjacent`: consecutive duplicates only; `cache`: full-key direct-mapped cache.
- `progression`: verified increasing progression, byte marks; `progression_bits`: bitset marks; both fall back to scalar for irregular inputs.
- `staged`: 256-position scratch chart separating cheap exclusion from expensive predicates; preserves order.
- `adaptive`: first experiment with progression/repeat selection; `group`: final selective profile with common divisor and small bitmap routing.

All profiles preserve status semantics: 0 composite, 1 proven within covered divisor bound, 2 candidate, 3 neither/invalid. The new group-wide exclusion is exact. Above configured B², a passing input is not a universal primality proof. External MR/GMP controls are never called by the SC query; known labels are prepared before timing, independent checks of passed values afterward. Repeated passes are validated once per distinct value within each dataset.

## Reproduction
From repository root: `make -C native`; `PYTHONPATH=. python tools/benchmark_sc26_first.py`; `PYTHONPATH=. python tools/benchmark_sc26.py`; `python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`. Native query times include output allocation and all batch pattern analysis/cache/mark construction; exclude persistent chart constructor, numeric packing, and separate validation. Five alternating rounds, common buffers, fixed seed. This is not a comparison against specialized optimized range generation or modern exact algorithms with equivalent guarantees.

See [first benchmark](first_benchmark.json), [final benchmark](benchmark.json), and [validation](validation.json).

## Final measured query results

| Dataset | Inputs | SC25 fixed (ms) | SC26 group (ms) | GMP (ms) | Exact MR (ms) | Passes |
|---|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1000000 | 84.400 | 86.632 | 233.464 | 149.534 | 23366 |
| fresh_odd_u64 | 1000000 | 156.490 | 162.695 | 440.508 | 286.035 | 45731 |
| dense_small | 1000000 | 1.725 | 3.972 | 146.938 | 149.622 | 78498 |
| large_consecutive | 1000000 | 75.364 | 72.574 | 212.341 | 135.887 | 24280 |
| large_stride_840 | 200000 | 60.129 | 60.217 | 226.178 | 155.947 | 21214 |
| large_stride_210 | 200000 | 60.337 | 58.489 | 209.272 | 114.740 | 21100 |
| all_composite_stride | 200000 | 1.295 | 0.137 | 2.237 | 0.851 | 0 |
| repeated_shuffled | 200000 | 17.198 | 1.203 | 46.422 | 30.162 | 5021 |
| adjacent_repeats | 200000 | 14.150 | 1.972 | 40.821 | 25.937 | 4530 |
| mixed_64bit | 10000 | 2.546 | 2.648 | 9.318 | 7.413 | 2560 |
| adversarial | 489 | 0.239 | 0.262 | 0.724 | 0.270 | 0 |
| fresh_carmichael | 1181 | 0.686 | 0.686 | 1.858 | 0.665 | 0 |
| large_common_factor | 200000 | 11.905 | 0.172 | 15.044 | 12.899 | 0 |

First-stage and final runs share the same seed and inputs except for the additional large-common-factor group. Do not sum their counts as unique samples. Final: 5,211,670 occurrences, 226,300 prime-pass occurrences, 217,215 within-dataset distinct pass checks (some overlap across datasets). All measured profiles had zero observed false positives and false negatives. No status mismatch relative to scalar on these datasets.

The group route saves 69x for the deliberately shared large divisor group, 14x for the 512-key repeated workload, and 7x for adjacent runs. It is slightly slower on independent random data, and the dense query crosses the bitmap bound by one input, causing an unnecessary progression construction. Scalar remains preferable there. The exact-key cache is not a primality algorithm; controls in this benchmark do not cache. Progression marking is not a comparison with an optimized segmented sieve. No general speed superiority or new proof bound established.
