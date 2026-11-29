# Cycle 12 — Combined वर्गान्तर products and additive श्रेढी

**Scope:** Derived mathematical research from the actual Cycle 11 repository, not a new historical Sanskrit primality rule. Earlier source-first dossiers remain authoritative for the operations they document; the wheel, grouped tree, polynomial representation and finite-difference recurrence are new combinations and explanatory constructions. No manuscript or historical gate promotion.

[Cycle 11](PRIME_SQUARE_BLOCKS.md) · [संवर्ग–अन्तर / general mathematics](GENERAL_MATHEMATICS.md) · [श्रेढी](SERIES.md) · [अङ्कपाश](COMBINATORICS.md) · [अपवर्तन](KUTTAKA.md) · [वर्गमूल](ROOT_EXTRACTION.md) · [Code](../src/prime_group_products.py) · [Tests](../tests/test_prime_group_products.py).

## 1. Direct formula for any number of complete blocks

Cycle 11 has the block product `P(k) = ∏_{r∈R}(30k+r)` for R=(1,7,11,13,17,19,23,29). Its square-difference form is `(q−196)(q−64)(q−16)(q−4)`, where `q=(30k+15)^2`.

Take m consecutive complete blocks starting at index k≥0, m≥1. The interval of candidates runs from `30k+1` to `30(k+m)−1`. Its centre is `x=30k+15m`. Reflection `d → 30m−d` preserves coprimality with 30 and has no fixed candidate because `15m` is divisible by 3 and 5. Thus the 8m candidates split into 4m pairs. For the reusable positive-offset set

`D_m = { 15m−(30j+r) : 0≤j<m, r∈R, 30j+r<15m }`,

we have the exact identity

`G_m(k) = ∏_{d∈D_m} (x^2−d^2) = ∏_{j=0}^{m−1} P(k+j)`.

Each equality follows from `(x−d)(x+d)=x²−d²`. The centre is squared once per group, and offsets need only be constructed once per group size. Full groups need no individually generated 30-block products. The neutral candidate 1 has no effect. Only the final partial group must explicitly clip to the true integer square-root boundary.

For m=2, x=30k+30 and offsets 29,23,19,17,13,11,7,1. Put q=x². The combined product is `(q−841)(q−529)(q−361)(q−289)(q−169)(q−121)(q−49)(q−1)`. For k=0 it equals 3140508571918547310481; all 16 candidates are represented. For m=4 the 32 candidates become 16 paired factors, and for m=8 the 64 candidates become 32 paired factors. This reduces group/tree construction overhead; it does not reduce the total factor count from 4m or remove the square-root coverage requirement.

![Combined group geometry](../assets/images/prime-group-symmetry.svg)

## 2. Two additional arithmetic representations

### 2.1 Fixed polynomial in q

Expand `F_m(q)=∏_{d∈D_m}(q−d²)`. Its degree is 4m and coefficients are reusable. Starting with coefficient list [1], for each squared offset d², replace the polynomial A(q) by qA(q)−d²A(q). Evaluation can proceed from highest coefficient by repeated multiplication by q and addition (Horner evaluation, modern name for reference only). No new Sanskrit attribution is made. This does not necessarily improve speed; coefficients grow and signed intermediate quantities can be large.

### 2.2 Addition-only recurrence after initialization

For nonoverlapping groups put k=mj, `x_j=30mj+15m`, and `g(j)=F_m(x_j²)`. Since x_j is linear in j, g(j) is a degree-8m polynomial in j, with leading coefficient `(30m)^(8m)`. Each forward difference lowers degree by one (binomial expansion of `(j+1)^a−j^a`). Hence the order-8m difference is constant `(8m)! (30m)^(8m)` and order-(8m+1) is zero. This is a derived finite-difference argument, not a claim that a Sanskrit witness states this exact recurrence.

Initialize with 8m+1 exact samples. Form successive difference rows. Keep the last entry of every order, numbered 0..8m. For each new group update from order 8m−1 down to 0 by `last[i] += last[i+1]`. The new group product is `last[0]`. Only additions occur in this extension phase. For m=2, 17 initial samples and 16 additions per new group. Short rows use direct samples only. The code uses no multiplication for additional groups after that initialization, but the tree still requires products to merge its groups.

The number of steps remains proportional to the covered interval for fixed m. Explicit products become very large; the leading coefficient, recurrence and output size prevent an inference of constant-time or sublinear exact preparation. No speed advantage is claimed merely from counting fewer multiplications.

## 3. Factor recovery and proof

`build_group_product_tree(M,m,method)` sets B=floor√M using the existing root operation. It forms complete groups directly, then clips the last group to B, then pads with neutral ones. Adjacent group products are multiplied to the root. For n in [2,M], first screen 2,3,5; if n is itself one of those, return prime. Otherwise let g=gcd(n,root) using the existing mutual-division operation. Every composite n has a prime factor p≤floor√n≤B. Such p is in the product after screening. Therefore g=1 proves prime. A proper g yields a valid factor (possibly composite). If g=n, descend left-first through nonunit common divisors. The first group sharing a divisor contains the smallest prime factor: no earlier prime divisor was omitted. In that group search candidates in ascending order by testing g modulo candidate. The first divisor greater than one is prime, since any smaller prime factor of a composite divisor would already be present. If this equals n, n is prime (the global prepared product can contain small primes n themselves). With least=True perform descent even if g is proper. This returns the least prime factor. All tests assume a trusted complete in-range tree.

The group=1 variant is an important timing control: it has the same product layout as Cycle 11 but changes the leaf scan to direct remainder checks. Larger groups save tree depth but increase the possible leaf scan length. No speed change can be attributed exclusively to the algebraic identity.

## 4. Full-range benchmarks

All runs verified classification against an independently constructed sieve used only as validation, and every composite output was checked as a proper exact divisor. Timings include the validation and counting in the query loop; setup excluded and measured separately. No modern prime generation is used in the tested methods. At one million, three alternating-order passes per variant were completed. The original long preparation process timed out after those query passes and several completed preparation rows; query timings were recovered to six decimal places from its log, and small-range setup medians remeasured separately. No interrupted preparation row is treated as finished. Raw completed [million results](../data/prime_group_products_1000000.json), [crore results](../data/prime_group_products_10000000.json), [row generation](../data/prime_group_row_generation.json), [captured log](../data/prime_group_products_run.log).

| Tree | 1 million median seconds | Padded leaves | Stored integer payload bytes |
|---|---:|---:|---:|
| Cycle 11 | 0.590480 | 64 | 2071 |
| 1-block control | 0.569792 | 64 | 2071 |
| 2 blocks | 0.540892 | 32 | 1742 |
| 4 blocks | 0.539348 | 16 | 1436 |
| 8 blocks | 0.521048 | 8 | 1142 |
| 16 blocks | 0.526951 | 4 | 854 |

All six methods correctly classified 78,498 primes and recovered proper factors for all 921,501 composites, zero errors in each completed pass. At 1 crore the focused comparison was a single validated pass per implementation (not a repeated median):

| Tree | Query seconds | Setup median of 5 (seconds) | Padded leaves | Integer payload bytes |
|---|---:|---:|---:|---:|
| Cycle 11 | 9.329310 | 0.000067591 | 128 | 8733 |
| 8 blocks | 8.493929 | 0.000072269 | 16 | 5381 |

Both classified all 9,999,999 integers with zero errors: 664,579 primes, 9,335,420 composites, a proper factor for every composite. Query time decreased about 8.95%; integer payload decreased 38.38%. Payload sums rounded-up bit length of stored integers, including padding; excludes object overhead, other data and total process memory. The setup time did not improve in this small-bound comparison. The observed performance is hardware/runtime/workload dependent, not universal superiority or a comparison to all known algorithms.

## 5. Is addition-only generation faster?

At divisor bound 1,000,000 (corresponding to preparation for maximum N=10^12, NOT an exhaustive scan through 10^12), isolate complete group row generation, with three passes including setup of the representation. All rows matched the paired-factor reference.

| Group size | Pairing median ms | Polynomial evaluation median ms | Addition recurrence median ms |
|---|---:|---:|---:|
| 1 | 16.830 | 13.941 | 15.961 |
| 2 | 9.786 | 10.786 | 14.604 |
| 4 | 8.967 | 10.415 | 16.756 |
| 8 | 10.184 | 12.636 | 19.004 |
| 16 | 13.722 | 17.295 | 24.095 |

The degree-8m recurrence is exact but is slower than pairing for m≥2 in this isolated test. Direct pairing of four blocks was the fastest measured row generation. Full prepared tree comparison (completed measurements only) at the same divisor bound: Cycle 11 median 0.891018 s; 8-block paired 0.858223 s; 8-block additive 0.852891 s. These 8-block measurements were a separate focused repeat after the interrupted matrix. Both generated exactly the same root product as Cycle 11. Payload 10,573,364 bytes vs 8,640,343 bytes; leaves 65,536 vs 8,192. Top-level large-integer multiplications dominate full preparation, so the small differences in this setup benchmark do not establish a robust improvement. Missing preparation configurations remain unmeasured.

## 6. Reproduction, scope and next work

```
python -m unittest discover -s tests -q
python tools/check_documentation_examples.py
python -m tools.benchmark_prime_group_products 1000000 3 1,2,4,8,16
python -m tools.benchmark_prime_group_products 10000000 1 8
python -m tools.benchmark_prime_group_rows 1000000
```

Append `--prepare` after the group-list argument of the first benchmark to additionally execute the larger preparation matrix. The query JSON is written before that optional long step. The raw archived files preserve the actual completed measurements, not a claim of full execution of the interrupted matrix. Five new unit-test methods check pair products, all three representation rows, clipped trees, exact least and any-factor retrieval through 20,000 across six group sizes, and invalid domains. 148 integrated unit methods and 45 documentation arithmetic checks passed. Previous source modules and historical ledger retained. No worker schedule enabled or GitHub write performed.

**Decision:** use eight-block pairing as a candidate for bulk queries at the measured range; keep group size configurable and the prior algorithm available. The new additions-only representation is a mathematical result, not the default for speed. To make a genuinely more scalable method we still need a different way of recovering divisibility without building the full explicit product through the square-root bound. A future comparison may include batched remainder calculations or compact modular products, with modern methods separated as validation/reference. The present work demonstrates a practical storage and query tradeoff, not a fundamental new prime law.
