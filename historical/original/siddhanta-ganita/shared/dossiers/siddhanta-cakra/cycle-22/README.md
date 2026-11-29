# SC-22 — त्रिकालचक्र: Successive arithmetic states

## Scope

SC-only direct determination, not recursive certificate generation. The inherited SC-21 exact divisor-coverage bound is B² (100,000,000 by default), with codes 0 composite, 1 exact prime, 2 candidate, 3 invalid. Above B² no universal exactness theorem is asserted. All earlier proof and screening APIs remain available. The new state rule is an application of established Euler and strong pseudoprime mathematics to the existing ordinary-power direction, not an original Sanskrit primality theorem. Historical attribution is not established.

## 1. पूर्वस्थिति, वर्तमानस्थिति, उत्तरस्थिति — successive states

For an odd prime n the ordinary-power endpoint is 2^(n−1) = 1 mod n. The signed half-power endpoint is 2^e = ε mod n with e=(n−1)/2 and ε=+1 for n≡1,7 mod 8, −1 for n≡3,5 mod 8 (Euler criterion). This implies the original endpoint. Write e=2^s d, d odd. Compute A0=2^d mod n, then Ai+1=Ai² mod n. Over a field, Ai+1=1 implies Ai∈{1,−1}; a violation certifies compositeness. If ±1 has been reached and at least one squaring remains, every subsequent state is +1. Thus the state can be propagated without unnecessary modular products, checking the prescribed sign at the final index. The state rule is stronger than checking the endpoint alone; it is related to the classical strong base-2 pseudoprime test. Example n=561, d=35, e=280: states 263,166,67,1. Since 67 is not ±1 mod 561, its square equalling 1 is an exact rejection. The complete SC engine already rejects 561 by support.

## 2. दिशा + वेध — conditional state expansion

For n≡3 or 7 mod 8, s=0; there is no predecessor chain. For n≡5 mod 8, s=1 and ε=−1, so the signed endpoint excludes any earlier transition to +1 automatically. Only n≡1 mod 8 needs explicit predecessor evaluation in addition to the signed endpoint. `conditional_chain` uses GMP modular exponentiation of the odd index, then native uint128 tail squarings in that class; in other classes it uses the direct signed half-power. All these modes retain the original signed quadratic trace condition, with no new external primality classifier called. The inherited perfect-square and small-divisor exclusions are unchanged. The native Montgomery variants reuse a single per-input context for ordinary power and trace, but their setup and arithmetic cost are not consistently competitive with GMP and direct trace reductions.

## 3. गति + त्रिकाल — feedback modes

`conditional_live` uses the strengthened predicate and the original 32-of-256 eligible-input feedback sequence, reversing power/trace when at least 28 power passes and at most eight joint passes are seen. `adaptive_chain` instead starts each block with the original full power, and switches to the conditional state check for the remaining 224 eligible inputs when that threshold is met. The latter is workload-dependent and does not enforce the stronger check on every input: it is a speed experiment, not equivalent to always enforcing the stronger condition for arbitrary composites. The SC21 API and default remain unchanged; `Trikala` defaults to `chain_gmp`. For the new state rule prefer explicit `conditional_chain` or `conditional_live` on difficult inputs. No additional modern primality engine enters determination; GMP is used for integer arithmetic only. The modern GMP probable-prime and deterministic bounded MR controls are separate.

## 4. Reproducible benchmark

`make -C native`; `PYTHONPATH=. python tools/benchmark_sc22.py`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `PYTHONPATH=. python tools/check_documentation_examples.py`.

Five alternating runs with identical raw uint64 buffers, fixed seed 220026; median query time excludes chart setup, input packing and independent validation. Exact reference labels are established before timing using the inherited seven-witness bounded MR control. Passed positions are independently checked afterward by the existing Python bounded-MR implementation; this is independent code implementing an established theorem, not a different primality theorem. Reused known-label composite sets and the changing workload overlap, so counts are input occurrences, not necessarily unique values. Full raw benchmark: [benchmark.json](benchmark.json).

### Query time in milliseconds

| Dataset | Count | Prime labels | sc21_power | sc21_live | conditional_chain | conditional_live | adaptive_chain | chain_native | gmp | mr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1000000 | 23062 | 82.182 | 81.637 | 85.360 | 83.690 | 81.447 | 102.430 | 242.268 | 145.410 |
| fresh_odd_u64 | 1000000 | 46347 | 156.624 | 154.143 | 159.034 | 160.932 | 154.886 | 198.956 | 443.293 | 282.622 |
| mixed_64bit | 10000 | 2560 | 2.585 | 2.529 | 2.634 | 3.120 | 2.507 | 2.600 | 9.662 | 7.545 |
| adversarial | 489 | 0 | 0.627 | 0.519 | 0.266 | 0.247 | 0.309 | 0.223 | 0.739 | 0.263 |
| fresh_carmichael | 1181 | 0 | 1.830 | 1.617 | 0.749 | 0.728 | 0.894 | 0.846 | 2.020 | 0.651 |
| changing_workload | 21181 | 904 | 5.185 | 4.740 | 3.933 | 3.821 | 4.076 | 4.491 | 10.187 | 6.603 |
| dense_small | 1000000 | 78498 | 22.976 | 21.860 | 26.794 | 23.824 | 25.897 | 25.083 | 145.134 | 140.824 |

All 12 timed profiles had zero observed false positives and false negatives; SC variants matched SC21's status bytes on these samples. Total 3,032,851 input occurrences, 151,371 independently checked prime passes, two million fresh random/odd inputs (69,409 prime passes). The fixed adversarial set has 489 composites; the reused Carmichael set has 1,181. Ordinary power and direct signed half-power each pass every one of those composites. The conditional predecessor predicate alone rejects 406/489 and 1,008/1,181, respectively, before trace. This is additional early rejection, not additional complete classifications, since the full SC21 test already rejects them. Conditional-live improves the changing workload from 4.740 to 3.821 ms, and the Carmichael set from 1.617 to 0.728 ms; deterministic MR is still faster on Carmichael (0.651 ms). Conditional-chain random performance is slightly slower; adaptive-chain is essentially tied with SC21 live on both random datasets. Dense small-range performance remains best served by a sieve when the workload is contiguous. Shared Montgomery variants were slower in the random and changing-workload tests. No universal performance claim.

## 5. Validation

292 integrated unit tests passed, including five new SC22 tests; 45 documentation arithmetic checks passed. New tests compare all eight ordinary-power modes against an independently written Python modular-power state oracle on 12,099 odd inputs (96,792 predicate comparisons); test a nontrivial predecessor, all public profiles, configured coverage boundaries, raw-buffer contracts. All earlier Python source modules unchanged. No live repository commit. Historical gates and general arbitrary-precision SC19 unchanged.

```python
from src.siddhanta_cakra.trikala import Trikala
m = Trikala()
try:
    buf = m.pack([97, 1000000007, 1000000007*1000000009])
    status = m.run_buffer(buf, 'conditional_chain')
finally:
    m.close()
```

## 6. Open work

Study adaptive selection without dropping stronger predicates, especially faster direct modular reductions and reducing trace cost on actual prime inputs. Large-number SC22 native interface remains uint64 only; no independent exact proof of the earlier general 200-digit candidate was attempted. No historical claim for chart-state naming. The SC21 default remains a sensible baseline for ordinary random workloads.
