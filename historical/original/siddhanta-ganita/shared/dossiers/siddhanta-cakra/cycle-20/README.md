# SC-20 — सूक्ष्मचक्र: Micro-level rotational chart

## Scope and contract

User's revised goal: direct determination and speed only; no recursive certificate construction. SC20 rearranges SC19 exclusion and trace conditions, with no new primality algorithm. Output bytes: 0 composite, 1 proven by divisor coverage, 2 candidate, 3 invalid. Exact through B² (default B=10,000, thus 100,000,000 inclusive); passing beyond B² does not establish universal primality. `Micro` is a machine-word API on an LP64 platform with compiler uint128 support; values outside uint64 use the existing `Maha` API. Existing SC19 exported functions and proof APIs unchanged. Derived mathematical research, not an authenticated historical Jyotiṣa prime test.

## 1. संयुक्तवेध + आवर्त: equivalent chart layouts

SC19 uses W1=30030, W2=7429, W3=899 and half-tables, preserving gcd under reflection. SC20 tests byte tables, packed-bit tables, odd-only support (W1/2=15015 after rejecting even inputs), repartitioned groups 2310,4199,20677, wider packed groups 510510,392863, shared residue mod 6678671 for W2 and W3, and fused support/character chart. All cover exactly the small primes through 31. Every variant is an equivalent divisor-support filter; grouping changes work, not proof strength. The odd-only representation removes the redundant parity factor after the even test. For M|L, r_L mod M=n mod M; shared residue reduces full-width operations but adds small-width operations. The packed three-table payload is ceil(30030/8)+ceil(7429/8)+ceil(899/8)=4796 bytes; the prior three reflected byte tables total 19181 bytes. Selected contexts retain the old three folded tables for the SC19 raw control plus a 1680-byte direction table. Thus the complete selected context does not shrink by the full payload ratio. `table_bytes` includes these retained tables, not GMP products, basis, object headers or allocator overhead.

## 2. दिशा + सम्बन्ध: periodic character table

For odd n coprime to 840, the Jacobi characters of 2,3,5,7 depend only on n mod 840, by the supplementary rule for 2 and quadratic reciprocity. Their periods divide 8,12,5,28 respectively; lcm=840. For x=2..8, both x²−1 and 2(x+1) have prime factors among 2,3,5,7. Multiplicativity supplies the same direction and signed endpoint as SC19. Precompute the first x with χ(D)=-1 and ε=χ(2(x+1)); absence of a suitable early direction falls back to the unchanged SC19 adaptive direction loop (up to x=64). All n reaching the directional stage are coprime to 31#, so no zero-character exception is bypassed for x≤8. For selected x, exponent (n+1)/2 is computed overflow-safely as n/2+1. The existing predecessor chain is evaluated directly on machine words. No condition is added or removed. The fused chart uses lcm(30030,840)=120120, stores only odd residues (60,060 bytes), encodes zero for exclusion, one for fallback, or 2x plus the sign bit for a selected direction. It combines one support and direction lookup but has higher memory cost. The fallback preserves all earlier conditions.

## 3. श्रेष्ठपथ: numerical batch boundary and evaluation order

`array('Q')` or another writable native contiguous 8-byte unsigned buffer can be passed directly without converting each integer to decimal. `Micro(layout=3)` builds only the odd-residue chart and feedback table; `layout=None` builds all layouts for audit. The C path delays initializing the GMP integer for an input until after machine-word wheel checks; reused GMP temporaries and existing exact-coverage checks remain. Trace-first reverses two necessary conditions; it can reject expensive composites earlier but may spend trace work on easy composites. Both must still pass for candidate status. There is no proof construction. No new modern algorithm is inside the SC path; GMP probable-prime and seven-base bounded MR are comparison-only modes. MR has a stronger guarantee on uint64. Independent validation uses the separate inherited Python deterministic MR implementation for passed inputs outside timing. Exact labels are generated before timing using raw bounded MR or known factors/archived labels. No claim of distinct mathematical independence from the same witness schedule is made.

## 4. Reproduction

From repository root, `make -C native`; `PYTHONPATH=. python tools/benchmark_sc20.py`; `PYTHONPATH=. python -m unittest discover -s tests -q`. [Initial layout ablation](layout_ablation.json) precedes selected allocation and fused layout; [final benchmark](benchmark.json) measures final selected contexts. Random seed 20020; exact known labels, SHA256 of native buffer, five alternating rounds (three for development), tiny datasets averaged repeated calls. Same raw boundary for SC19, GMP and deterministic MR controls. Decimal SC19 control separately measures legacy encoding and decimal query. Setup, packing, pass-only validation excluded from query timing and reported separately. The >64-bit adversarial/Carmichael inputs are excluded from SC20 raw benchmark rather than truncated. New close semiprimes have explicit construction from two independently bounded-prime factors; all inputs can be reproduced by script. Historical large input records remain unchanged.

Example:

```python
from src.siddhanta_cakra.micro import Micro
m = Micro() # selected odd layout
try:
    values = m.pack([2, 97, 1000000007, 1000000009*1000000007])
    results = m.run_buffer(values)
finally:
    m.close()
```

## 5. Final results (milliseconds)

| Dataset | Count | Known primes | SC19 raw | SC20 odd | SC20 bitmap | SC20 fused | GMP raw | Exact MR raw |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| development_100k | 100,000 | 2,341 | 11.239 | 9.512 | 9.623 | 10.793 | 22.224 | 14.460 |
| fresh_random_u64 | 1,000,000 | 22,867 | 105.746 | 89.977 | 89.965 | 89.486 | 226.876 | 143.635 |
| fresh_random_odd_u64 | 1,000,000 | 45,727 | 193.535 | 169.537 | 169.400 | 169.152 | 434.512 | 276.353 |
| dense_1m | 999,999 | 78,498 | 43.076 | 28.270 | 22.173 | 22.978 | 199.138 | 169.944 |
| mixed_64bit | 10,000 | 2,560 | 3.775 | 2.642 | 2.592 | 2.592 | 9.690 | 7.487 |
| adversarial | 489 | 0 | 0.715 | 0.607 | 0.595 | 0.625 | 0.708 | 0.240 |
| fresh_carmichael | 1,181 | 0 | 1.986 | 1.711 | 1.676 | 1.740 | 1.800 | 0.637 |
| fresh_close_semiprimes | 1,000 | 0 | 0.416 | 0.404 | 0.423 | 0.403 | 0.454 | 0.424 |

Total benchmark occurrences: 3,112,669; 151,993 prime labels; no observed false positives, false negatives, or SC status changes on any measured profile. The 100,000 development inputs and two million fresh random/odd inputs are reproducible. The two full random samples have 68,594 prime labels. The 489 adversarial and 1,181 Carmichael inputs are the uint64 subsets of the earlier archived sets. Trace-first is faster for the Carmichael subset (reverse_bitmap 1.214 ms vs SC19 raw 1.986 ms, GMP 1.800 ms), but exact MR is still faster (0.637 ms); trace-first loses badly on random samples. Fused layout is close to odd/bitmap on large samples but costs more memory/setup. It is not the default.

### Selected chart construction

| Layout | Setup ms | Retained table bytes |
|---|---:|---:|
| 0 | 3.611 | 20,861 |
| 1 | 6.075 | 59,219 |
| 2 | 6.457 | 25,657 |
| 3 | 5.222 | 44,204 |
| 4 | 5.286 | 48,047 |
| 5 | 80.131 | 133,783 |
| 6 | 6.234 | 59,219 |
| 7 | 8.113 | 89,249 |

Full audit: 92.703 ms, 279,198 table bytes. Default odd layout chosen before final holdout, not retuned for individual datasets. Setup includes Python prime basis construction; warm timings exclude it.

### Python input boundary

| Dataset | Raw packing ms | Decimal encoding ms | SC20 odd packed+query ms | SC19 decimal encoded+query ms |
|---|---:|---:|---:|---:|
| fresh_random_u64 | 41.818 | 968.837 | 131.794 | 1127.491 |
| fresh_random_odd_u64 | 22.244 | 609.137 | 191.781 | 854.342 |
| dense_1m | 9.778 | 660.961 | 38.049 | 735.436 |

End-to-end sums are component measurements, not separate timed calls. No universal advantage against optimized primality implementations or sieve is established. No newly discovered pseudoprime exclusion; accuracy guarantees unchanged.

## 6. Validation

282 unit tests passed; 45 documentation examples passed. New five tests include 160,000 support comparisons across eight layouts, all-mode classification comparison including 64-bit boundaries, exact-coverage limits, raw buffer error handling and selected-context construction. Existing SC19 source has one appended include; previous code body and all earlier Python modules are preserved. Historical gate status unchanged.
