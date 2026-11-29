# SC-27 — संक्षेपचक्र — Minimum-operation direct determination

## Scope and provenance
SC25 fixed scalar (mode 85), also the SC26 scalar path, is the unchanged control. No new primality condition, external classifier, certificate generation, cache or cross-input assumption is used in SC27. The Sanskrit names identify independently derived computational chart arrangements, not authenticated historical primality procedures. The native GMP power routine remains available as existing arithmetic, not a modern primality oracle. The new optional Python `Samksepa` default is `direct`; all earlier APIs remain unchanged. LP64 and uint128 are required by the inherited native interface; x86-64 direct division is guarded, with an exact portable remainder fallback.

## Mathematical relationships and implementation
The trace recurrence V_0=2, V_1=t, V_(j+1)=t V_j−V_(j−1) gives exact integers independent of modulus. Binary evaluation starts with the leading index j and the two exact table values V_j and V_(j+1). Both must fit in uint64. For t=4, V_32=2005956546822746114 fits, so five prefix bits are supported rather than four. All other directions t=6,8,10,12,14,16 use four bits. Values beyond the safely indexed range are never read. The extended table occupies 3,584 bytes plus seven depth bytes (before compiler alignment). On the first fresh million inputs, 23,188 primes were independently identified, 21,751 used a table direction, and 11,623 used t=4. Their shortened ladders save 23,246 modular products (two per eligible input). This is an arithmetic count, not a time gain.

For reduced a,b<n, ab<n², so the high word of the 128-bit product is less than n and the unsigned quotient is less than 2^64. On x86-64, direct `divq` computes the exact remainder safely with those preconditions. The portable `wide` remainder fallback computes the same mathematical result. The optimization replaces compiler/runtime wide remainder dispatch, not a primality algorithm. The trace direction preserves the existing doubling, triple, quintuple and sevenfold endpoint conditions; fallback direction is unchanged. The optional native base-2 power starts from the exact 2^j with a six-bit leading exponent index j<=63, then uses modular squaring and doubling. It preserves the signed endpoint, predecessor and eligible triple-index conditions. This profile does not introduce a different determination condition.

## Profiles and verification
Mode 0 `scalar` is SC25 unchanged. Bits 1=direct remainder, 2=longer trace prefix, 4=native power. All seven combinations plus scalar are implemented; `direct`, `long_prefix`, `direct_prefix`, `native_power`, `direct_power`, `prefix_power`, `all`. Four new test methods: 60,010 exact product comparisons, 26,460 trace comparisons against an independent Python recurrence, 29,998 power comparisons against Python modular exponentiation and predecessor checks, and full-status equivalence on boundary/mixed/random batches. 311 integrated tests and 45 documentation checks passed. The existing 72 Python source modules are byte-for-byte unchanged. No new historical source gate was promoted.

## Reproduction and timing protocol
`make -C native`; `PYTHONPATH=. python tools/benchmark_sc27.py`; `PYTHONPATH=. python tools/benchmark_sc27.py --clean`; `python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`. Five alternating rounds, identical native buffers and fixed seed 270071. The initial all-profile benchmark overlapped part of the full regression suite; the repeat selected-profile benchmark ran after the suite completed (a brief separate prefix-count probe overlapped its later portion). Treat small timing differences cautiously. Both use the same input samples and are not independent accuracy datasets. Native query timing includes output allocation, excludes packing and persistent chart setup. Known labels from bounded MR are prepared separately before timing, and only SC-passed inputs are independently checked after timing using the Python bounded exact test. No validation is included in determination timing. No certificates are constructed.

## Repeated selected-profile benchmark (ms)

| Dataset | Inputs | Scalar | Direct | Longer prefix | Direct + prefix | GMP | Exact MR | Prime passes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1000000 | 84.328 | 81.346 | 83.647 | 81.754 | 227.018 | 145.585 | 23188 |
| fresh_odd_u64 | 1000000 | 157.402 | 151.649 | 153.851 | 152.036 | 450.315 | 281.189 | 46143 |
| dense_small | 1000000 | 1.552 | 1.627 | 1.645 | 1.744 | 134.379 | 129.677 | 78498 |
| prime_only | 23188 | 27.203 | 25.524 | 26.097 | 25.896 | 149.560 | 78.688 | 23188 |
| mixed_64bit | 10000 | 2.697 | 2.566 | 2.528 | 2.564 | 9.282 | 7.283 | 2560 |
| adversarial | 489 | 0.229 | 0.239 | 0.235 | 0.226 | 0.711 | 0.239 | 0 |
| fresh_carmichael | 1181 | 0.702 | 0.649 | 0.660 | 0.681 | 1.885 | 0.658 | 0 |

## Interpretation
Direct division is about 3.5% faster on the random million and 3.7% faster on the odd million in the repeat; the initial full-profile comparison also favored direct division on these inputs. It helps the prime-only subset but not every workload. Native-power replacement does not consistently improve runtime. The longer prefix reduces arithmetic, but its independent timing gain is not established. The bounded bitmap remains preferable for dense small-number queries; the new optimization has no impact on its mathematical coverage. SC27's best large-input gains are modest, not a new asymptotic algorithm or proof of superiority. Repeated selected benchmark: 3,034,858 input occurrences, 173,577 prime passes, zero observed errors. Counts include overlap, including the prime-only subset, and must not be summed with the first run. Exact classifications are guaranteed only within the existing configured divisor-coverage bound B² (default 100 million); above it, successful outputs remain candidates. GMP/MR guarantees differ. Arbitrary precision is not extended by this cycle.

## Evidence
[All-profile benchmark](benchmark.json), [repeated benchmark](clean_benchmark.json), [validation](validation.json). Source: `native/derived/sc27_samksepa.inc`, `native/derived/sc27_prefix.inc`, `src/siddhanta_cakra/samksepa.py`; tests `tests/test_sc27_samksepa.py`. No GitHub commit.
