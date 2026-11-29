# SC-21 — गतिचक्र: Adaptive mathematical direction

## Scope

SC-only direct determination: no recursive certificate search, no new modern primality algorithm. Existing ordinary power P and signed quadratic trace T both remain necessary for candidate status. Exact divisor coverage through B² (100,000,000 at default B=10,000); above it, output 2 is candidate, not a proof. Output 0 composite, 1 exact prime, 3 invalid. Existing SC20 and arbitrary-precision SC19 remain unchanged. Names are contemporary derived chart research, not historically authenticated Sanskrit primality rules.

## 1. वेध + आवर्त + गति: compact additional exclusion

For odd input surviving the existing support through 31, extend support by coprime factors 1517=37×41, 2021=43×47, 190747=53×59×61. Coprimality with their product is equivalent to coprimality with all three. Inputs ≤1021 are handled by the exact inherited table before this exclusion, so no prime in the new support is accidentally rejected. Additional payload: 1517+2021+ceil(190747/8)=27,382 bytes. First build used individual gcd checks; final build constructs the same tables directly by marking multiples. Native bound B² is compared without GMP, and new exclusions precede initializing the GMP input. Every odd square is 1 mod 8; other odd positions need no square test. These are exact exclusions, not new sufficient primality conditions.

## 2. गति + दिशा + श्रेष्ठपथ

P is 2^(n−1)=1 mod n. T is the existing SC20 direction-selected signed quadratic trace with the SC19 predecessor check. P AND T is unchanged by interchanging evaluation order. With stage costs cP,cT and marginal pass probabilities a,b, expected cost for P first is cP+a*cT, and for T first cT+b*cP (costs treated as constant in this approximation). Both stages must pass; early failure skips the other. Static residue-bucket experiment uses the first selected x and n mod 8, 32 possible indexed slots, 12 sufficiently populated in training. Five paired rounds on 200,000 odd inputs selected power-first for every bucket; the 10% improvement and four-of-five consistency threshold was fixed before holdout. Thus residue alone did not select the cheaper direction on adversarial inputs. Montgomery and `mpz_powm_ui` are implementation ablations of the same ordinary power, not new tests. Montgomery was slower on random samples.

The final live policy uses blocks of 256 eligible inputs, with the first 32 evaluated power-first. If at least 28 pass P and at most 8 pass both, evaluate T first for the remaining 224; then reset. No extra predicate calls, prime labels, or modern reference classifier enter the query. Eligibility excludes early exact coverage, square and wheel rejections. Policy is a conservative empirical heuristic, not an optimality theorem, and may depend on batch ordering. With extra support, some positions are excluded earlier. On a short batch fewer than 32 eligible inputs cannot trigger the policy.

## 3. Reproduction

`make -C native`; `PYTHONPATH=. python tools/benchmark_sc21_live.py`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `PYTHONPATH=. python tools/check_documentation_examples.py`. [First-stage benchmark](benchmark.json) records the earlier build, before live ordering and final allocation/precheck improvements. `tools/benchmark_sc21.py` reproduces its protocol using the current build, so timing is not a bit-for-bit replay of that initial implementation. [Final benchmark](final_benchmark.json) uses the final source, distinct seed 21023, five alternating rounds, same native interface, exact reference labels established before timing and separate Python bounded-MR checks only for passed inputs afterward. Modern controls are validation and comparison only. Known labels detect false negatives. All 64-bit inputs independently checked against the same established exact witness theorem, not a claim of independent primality theory. Diagnostic replay for live switches runs outside timed query. Setup and raw buffer packing are excluded from timing. First and final datasets include repeated archive and prime-only occurrences; totals must not be treated as unique values.

```python
from src.siddhanta_cakra.gati import Gati
m=Gati()
try:
    buf=m.pack([2,97,1000000007,1000000007*1000000009])
    result=m.run_buffer(buf,'extra_live')
finally:
    m.close()
```

`Gati` defaults to the conservative power-first profile; use `extra_live` explicitly for the new adaptive and extended chart. All other profiles remain available. uint64 only, LP64 with uint128 compiler support. Existing `Maha` remains available for larger values.

## 4. Actual final benchmark (milliseconds)

| Dataset | Count | Prime labels | SC20 | SC21 power | SC21 extra power | SC21 live | SC21 extra live | GMP | Exact MR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1,000,000 | 23,154 | 91.241 | 91.878 | 83.516 | 91.760 | 83.293 | 235.393 | 146.131 |
| fresh_odd_u64 | 1,000,000 | 45,669 | 172.218 | 180.519 | 156.228 | 172.096 | 154.275 | 444.215 | 290.190 |
| mixed_64bit | 10,000 | 2,560 | 2.606 | 2.957 | 2.574 | 2.500 | 2.581 | 9.787 | 7.543 |
| adversarial | 489 | 0 | 0.617 | 0.590 | 0.593 | 0.442 | 0.451 | 0.754 | 0.242 |
| fresh_carmichael | 1,181 | 0 | 1.737 | 1.750 | 1.722 | 1.329 | 1.386 | 1.843 | 0.645 |
| changing_workload | 21,181 | 919 | 5.251 | 5.001 | 4.765 | 5.072 | 4.590 | 10.462 | 6.125 |

### Live feedback diagnostics

| Dataset | Extra early exclusions among baseline eligible | Extra live switched blocks | Extra live trace-first inputs |
|---|---:|---:|---:|
| fresh_random_u64 | 21,205 | 0 | 0 |
| fresh_odd_u64 | 42,348 | 0 | 0 |
| mixed_64bit | 50 | 0 | 0 |
| adversarial | 0 | 2 | 425 |
| fresh_carmichael | 0 | 5 | 1,021 |
| changing_workload | 821 | 4 | 896 |

Final startup: SC20 5.381 ms, SC21 5.228 ms (median of seven). This small difference is not evidence of a robust startup advantage. First-stage startup was 21.145 ms, before direct table marking. On the final random and odd samples extra live is faster than SC20; on the changing-workload sample it beats extra power. On the adversarial and Carmichael sets fixed trace-first remains slightly faster than live; exact MR remains faster still. Prime-only first-stage extra support adds overhead (11.905 ms vs 11.412 ms SC20). No universal speed superiority or new sufficiency theorem.

## 5. Validation

287 integrated tests and 45 documentation arithmetic checks passed. First stage 3,223,669 occurrences, 169,745 prime labels; final stage 2,032,851 occurrences, 72,302 prime labels; combined 5,256,520 occurrences and 242,047 prime labels, zero observed errors. Four million fresh random/odd inputs across two seeds, 138,265 prime labels. Repeated archive/prime-only occurrences are included, not unique values. Exact support probe tested 190,747 consecutive residues against the product gcd, not the full product period. Tests cover modes, policy, buffer errors and bounds. Prior Python modules preserved; original C body preserved with appended include. Historical gate status unchanged.
