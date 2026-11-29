# SC-23 — लयचक्र (Rhythmic state chart)

Scope: direct determination, uint64, no recursive certificates, no new external primality algorithm. The earlier SC-22 conditional chain is the matched control; the existing APIs remain unchanged. These independently derived applications of established trace and power identities are not authenticated historical Jyotiṣa primality rules. The full exact guarantee remains confined to the divisor-coverage bound B² (100 million by default). Passed values outside it are candidates. Composite rejection is a necessary-condition failure; a surviving candidate is not a proof.

## Mathematics and implementation

Let V_j=alpha^j+alpha^(-j) for a norm-one alpha; V_0=2, V_1=t. The existing ladder has V_(2j)=V_j²-2 and V_(2j+1)=V_j V_(j+1)-t. For v=V_j, V_(3j)=v³-3v, V_(5j)=v⁵-5v³+5v. The identities are polynomial identities over any ring. At a prime modulus, a product is zero only if a factor is zero:

- V_(3j)-2=(v-2)(v+1)²; V_(3j)+2=(v+2)(v-1)². Thus check v in {2,-1} or {-2,1} instead of evaluating the final triple. V_(3j)=0 implies v=0 or v²=3.
- V_(5j)-2=(v-2)(v²+v-1)²; V_(5j)+2=(v+2)(v²-v-1)². The quadratic check needs one modular square.
- For extended trace mode, if e=3*2^s*j, compute V_j then double v while testing the preimages of the old special states +2,-2,0. The maps commute: V_(3*2*j)=V_(2*3*j). An accepted special state supplies exactly the original state and its deterministic tail. For prime moduli these conditions are equivalent to the original chain; for composites the factors can split, so the new predicates can be strictly stronger. Fifth-index reduction is limited to odd e divisible by 5 and not selected for triple reduction. For unsupported table directions, retain the original SC-22 fallback.
- Ordinary power: if e=(N-1)/2 is odd and divisible by 3, compute z=2^(e/3) mod N. For signed endpoint s=+/-1, z³-s=(z-s)(z²+s*z+1). Require z=s or z²+s*z+1=0. Otherwise retain SC22 conditional chain. Since the exponent is odd, this replaces only a signed endpoint, not an existing doubling predecessor requirement.
- Example isolated composite modulus 55: v=32, v³-3v=2 mod 55, yet v is neither 2 nor -1. This is not a full SC22 counterexample: the small-divisor chart already rejects 55.
- Prefix tables: exact integer V_0..V_16 for t=2,4,...,16; select leading four bits and reduce the two states V_j,V_(j+1). Power prefix uses leading five bits and exact 2^j; same binary recurrence thereafter. 136 uint64 entries (1088 bytes), static read-only. Native Montgomery reduction and conversion are optional arithmetic controls. They generally cost more than they save on random workloads.

## Profiles

`control`, `trace_prefix`, `power_prefix`, `both_prefix`, `trace_mont`, `both_mont`, `reverse`, `reverse_prefix`, `reverse_mont`, `trace_rhythm`, `trace_rhythm_prefix`, `power_rhythm`, `both_rhythm`, `both_rhythm_prefix`, `reverse_rhythm`, `trace_extended`, `both_extended`, `both_extended_prefix`. `Laya` defaults to `both_rhythm` (odd-index triple in both directions); `both_extended` adds the extended triple trace and odd quintuple trace. This is a new optional API, not a change to earlier defaults. Power and trace checks remain combined by conjunction; no extra modern classifier inside the query.

## Benchmark

Five alternating rounds on identical native buffers. Seed 230027. One million fresh random and one million fresh odd 64-bit integers; prime-only subset of the first million (repeated occurrences, not new inputs); archived difficult and mixed sets; dense range; changing workload. Exact bounded MR labels established outside timing, separate Python bounded check only for the union of passed inputs, also outside timing. No setup or input packing in query timing. Medians in milliseconds. Selected profiles displayed; all timings and hashes in `benchmark.json`.

| Dataset | Inputs | Prime labels | SC22 conditional | SC23 trace prefix | SC23 both rhythm | SC23 both extended | GMP | Exact MR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1,000,000 | 23,189 | 83.057 | 82.266 | 84.000 | 85.082 | 234.729 | 149.320 |
| prime_only | 23,189 | 23,189 | 26.617 | 26.023 | 26.512 | 27.590 | 150.017 | 78.866 |
| fresh_odd_u64 | 1,000,000 | 46,391 | 152.763 | 153.691 | 154.833 | 155.874 | 436.134 | 281.651 |
| mixed_64bit | 10,000 | 2,560 | 2.636 | 2.524 | 2.678 | 2.601 | 9.476 | 7.247 |
| adversarial | 489 | 0 | 0.236 | 0.245 | 0.245 | 0.238 | 0.699 | 0.254 |
| fresh_carmichael | 1,181 | 0 | 0.729 | 0.669 | 0.701 | 0.732 | 1.934 | 0.669 |
| changing_workload | 21,181 | 864 | 3.748 | 3.723 | 3.877 | 3.656 | 11.025 | 6.291 |
| dense_small | 1,000,000 | 78,498 | 18.354 | 19.327 | 19.576 | 20.215 | 136.709 | 131.271 |

All profiles had zero observed errors. All SC profiles had identical classifications on these datasets. Total 3,056,040 input occurrences and 174,691 independently validated pass occurrences, including repeated prime-only and archived samples. This is not an exhaustive test or a universal exactness result. No consistent overall gain over SC22; native power prefix is slower on random inputs, though combined prefix is faster on the selected adversarial set. Modern GMP and exact bounded MR remain independent controls with different guarantees. Dense-range sieve remains preferable for contiguous generation.

## Arithmetic analysis (not a runtime measurement)

- prime_count: 23,189
- power_triple_eligible: 5,757
- trace_triple_odd_eligible: 5,821
- trace_triple_extended_eligible: 10,879
- trace_quintuple_odd_eligible: 1,062
- trace_triple_odd_ladder_products_saved: 17,518
- trace_extended_ladder_products_saved_before_tail: 37,584

These counts follow from eligible index lengths on the prime-only sample; saved products are the difference in binary ladder length, before the costs of factor checks, terminal states, extra doubling, and lookup overhead. They are not whole-engine operation counts. The extended mode covers 10,879 triple positions plus 1,062 fifth positions; it does not reduce all modular work by that proportion.

## Reproduce

From repository root: `make -C native`; `PYTHONPATH=. python tools/benchmark_sc23.py`; `PYTHONPATH=. python tools/analyze_sc23_rhythm.py`; `python -m unittest discover -s tests -q`. Source: `native/derived/sc23_laya.inc`, `src/siddhanta_cakra/laya.py`. Tests include trace prefix against independent Python recurrence, native power against SC22, prime-field equivalence and composite implication, and all configured profiles versus independent labels. No recursive certificates, no live GitHub commit.

## Next research

Avoid additional full passes over the arithmetic ladder. Study shared terminal-state factorization and higher-index compositions only when their operation cost is genuinely lower; retain matched controls and validate passed inputs separately. Do not promote the zero-error sample to a theorem.

## Validation

296 integrated tests, 45 documentation checks. 68 earlier Python modules byte-for-byte preserved. [Validation record](validation.json).
