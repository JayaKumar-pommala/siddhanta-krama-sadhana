# Cycle 14 — Shared polynomial evaluation of वर्गान्तर products

**Derived mathematical and software research, not an attested Sanskrit primality algorithm.** The actual Cycle 13 archive has been reopened and preserved. This experiment uses the source-led square, product, remainder, mutual division and progression relationships as mathematical starting points. Fast polynomial remainder trees, reciprocal-series doubling and carry-free big-integer packing are additional computational techniques, not readings of Sanskrit verses and not replacements for the native source profiles. No historical collation gate is promoted.

[Cycle 13 compact residues](PRIME_MODULAR_PRODUCTS.md) · [Cycle 12 grouped products](PRIME_GROUP_PRODUCTS.md) · [Original source operations and Sanskrit excerpts](PRIME_NUMBER_RESEARCH.md#1-मूलपाठ-and-source-operations) · [Code](../src/prime_multipoint_products.py) · [Tests](../tests/test_prime_multipoint_products.py) · [Benchmark runner](../tools/benchmark_prime_multipoint_products.py) · [Raw results](../data/prime_multipoint_benchmark.json).

## 1. Source foundation and new research boundary

The existing source dossiers preserve आर्यभटीयम् गणितपाद 24 (product and difference), लीलावती 130 (odd decrement, even halving, reversed multiplication/square operations), लीलावती 243 (mutual division), the successive-product rule at 261 and native वर्गमूल. The original source quotations and translations are retained in the linked dossiers. This cycle does not re-transcribe or independently re-date a source witness. The polynomial representation and evaluation tree are derived mathematics in a distinct research module. In particular, the polynomial reciprocal iteration below is an algebraic doubling operation, not a claimed reading of गुण–वर्ग in the source.

## 2. One polynomial replaces many independent group products

For a full group of m consecutive 30-blocks, beginning with block k, let x=30k+15m. The Cycle 12 identity pairs the 8m eligible residues across x. Define

`F(Q) = product_{d in D_m}(Q − d²)`.

Here `D_m` consists of the 4m positive offsets of the paired candidates. Its elements depend on m alone. Work modulo N; the group starting at k+j*m has value `F(Q_j)`, with `Q_j = (30k+15m+30mj)² mod N`. Thus we construct F once instead of multiplying 4m separate factors for every point. Centre squares may be advanced by the existing arithmetic recurrence. For m=1, F=(Q−196)(Q−64)(Q−16)(Q−4).

## 3. Evaluation by shared remainders

For two point sets L,R, form the monic products `M_L(Q)=product_{i in L}(Q−Q_i)`, `M_R(Q)=product_{i in R}(Q−Q_i)`, and parent `M=M_L M_R`. Divide F by M, retaining remainder A. For every point under the parent, `F(Q_i)=A(Q_i) mod N` since M(Q_i)=0. Pass A to the left and right children and repeat division by their monic products. At a leaf, remainder modulo Q−Q_i is the constant F(Q_i). This proof only requires the ring laws; repeated points and composite N are allowed. Monic division uses no inverse of an arbitrary residue. No interpolation requiring invertible differences is used.

![Shared polynomial remainder tree](../assets/images/prime-multipoint-tree.svg)

### Efficient exact coefficient arithmetic

Represent reduced coefficient lists a,b in base `T=256^w`, with `T > min(len(a),len(b))*(N−1)^2`. Multiply the two packed positive integers. Every convolution coefficient is strictly less than T, so the base-T digits of the product are precisely the unreduced coefficient convolution, without carries. Extract and reduce them modulo N. This is an implementation optimization using the interpreter's big integer multiplication; bit operations and large temporary integers still cost time and memory. Small coefficient arrays use direct multiplication.

To accelerate monic polynomial division, reverse the divisor so its constant coefficient is 1. If `f*g = 1 mod Q^j`, then `g' = g(2−fg)` satisfies `1−fg'=(1−fg)^2`, which is zero modulo Q^(2j). Iterating doubles the known coefficient length. The reversed quotient follows from the reversed dividend times this reciprocal, truncated to the quotient length; reverse the quotient back, subtract its product with the divisor, and retain the remainder. All coefficients remain in Z/NZ, no residue inversion. The coefficient arrays are not bounded to a constant number of residues as in the streaming approach, and packed temporary integers can exceed N². Only scalar residue multiplication has that bound.

## 4. Exact classification and factor recovery

Check 2,3,5 separately and preserve them as primes. Extract B=floor sqrt(N); a perfect square yields a proper divisor unless least factor is requested. Use complete groups only, with `t=floor((B+1)/(30m))`. Process their evaluated residues in ascending order. A nonunit gcd with N provides a proper divisor or, if gcd=N or least requested, replay the implicated group in order. Clip the remaining tail to B; no candidates past B are admitted. If no group or tail shares a nonunit gcd, all possible prime divisors at most B have been covered. This is an exact primality proof, not a probable-prime criterion. The first dividing candidate is prime because any smaller prime divisor would have appeared earlier. If least=False the returned proper divisor need not be prime.

For example, the complete first 30-block product modulo 77 vanishes. That does NOT prove primality, and full-block products are not used beyond the exact bound in factor classification. For n=1001, multiple factors can be present in the same full group, and replay recovers 7. The tests include both zero-residue and least-factor cases.

The adaptive wrapper keeps the 2–3–5 and square checks, optionally checks four consecutive square-difference positions beginning at ceil sqrt(N), uses Cycle 13 for B≤100,000, and otherwise performs an initial 240-position group screen before shared evaluation. The four-position shortcut is disabled when the least factor is requested. Its cutoff is a selected local policy, not a proven optimal crossover; the clean first group is redundantly covered again by the shared evaluator. Earlier implementations are retained unchanged.

## 5. Balancing group size and the real operation-count improvement

At the boundary B, the previous direct method at width m requires 4m*t paired-factor evaluations over complete groups, plus a clipped tail. Balance the polynomial degree 4m against point count t≈B/(30m). This suggests m≈sqrt(B/120). The implemented integer heuristic chooses max(1,floor sqrt(floor((B+1)/120))). Both offset count and evaluation-point count become O(sqrt(B))=O(N^(1/4)), and the tail spans at most 30m positions. This is a count of generated roots/points and tail candidates, **not** the total scalar arithmetic or bit complexity. Polynomial construction and evaluation add a hierarchy of coefficient operations; packed multiplication uses growing integers. With a fast polynomial multiplication cost M(s), product/remainder tree methods admit a bound of the form O(M(s) log² s) polynomial arithmetic work for balanced size s, under the usual superlinear multiplication-cost assumptions. Actual execution here depends on the Python runtime and naive cutoffs. We do not claim every operation is constant cost, a historical discovery of fast multipoint evaluation, a general primality breakthrough or a universally faster algorithm.

| Prime input N | B | m | Degree | Complete groups | Direct paired factors over complete groups | Generated offsets + centre points | Remaining tail positions (includes omitted residues) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 999,983 | 999 | 2 | 8 | 16 | 128 | 24 | 40 |
| 9,999,999,967 | 99,999 | 28 | 112 | 119 | 13,328 | 231 | 40 |
| 999,999,999,989 | 999,999 | 91 | 364 | 366 | 133,224 | 730 | 820 |
| 99,999,999,999,973 | 9,999,999 | 288 | 1,152 | 1,157 | 1,332,864 | 2,309 | 3,520 |
| 9,999,999,999,999,937 | 99,999,999 | 912 | 3,648 | 3,654 | 13,329,792 | 7,302 | 26,560 |

## 6. Actual validation and timings

Python 3.13.5. The complete million-range benchmark checks every result against the independent sieve and verifies each returned proper divisor. Cycle 12 cached setup is separate; Cycle 13 and 14 construction is included in query time. The combined run was interrupted after the two earlier-method controls; the two new methods were then verified in four disjoint consecutive checkpoints, saved after each completed interval. Sums of these measured loop times are reported, excluding process startup and sieve creation. The smaller 100,000-range benchmark is one complete pass per method. Standalone results are medians of three fresh timed calls, rotating method order; streaming caches cleared before each call. Exact wheel search independently establishes the reference; result checks are excluded from standalone timing. No memory benchmark in this cycle. No external prime oracle enters production.

### Full-range results

| Range | Method | Seconds | Primes | Proper composite factors | Errors |
|---:|---|---:|---:|---:|---:|
| 2–100,000 | cycle12_cached | 0.046579 | 9,592 | 90,407 | 0 |
| 2–100,000 | cycle13_stream | 0.243191 | 9,592 | 90,407 | 0 |
| 2–100,000 | cycle14_shared | 0.852684 | 9,592 | 90,407 | 0 |
| 2–100,000 | cycle14_adaptive | 0.501481 | 9,592 | 90,407 | 0 |
| 2–1,000,000 | cycle12_cached | 0.596830 | 78,498 | 921,501 | 0 |
| 2–1,000,000 | cycle13_stream | 3.148850 | 78,498 | 921,501 | 0 |
| 2–1,000,000 | cycle14_shared | 16.791040 | 78,498 | 921,501 | 0 |
| 2–1,000,000 | cycle14_adaptive | 5.717672 | 78,498 | 921,501 | 0 |

### Standalone results (milliseconds, three-run medians)

| N | Exact wheel reference factor (— means prime) | Cycle 09 wheel | Cycle 13 stream | Cycle 14 shared | Cycle 14 adaptive |
|---:|---:|---:|---:|---:|---:|
| 999,983 | — | 0.0279 | 0.0257 | 0.1000 | 0.0356 |
| 9,999,999,967 | — | 2.7783 | 2.0765 | 2.9774 | 2.1392 |
| 999,999,999,989 | — | 27.0975 | 21.3532 | 12.5060 | 11.9283 |
| 1,000,006,000,009 | 1000003 | 27.3091 | 0.0256 | 0.0143 | 0.0193 |
| 1,000,036,000,099 | 1000003 | 26.9689 | 21.4005 | 12.1748 | 0.0365 |
| 99,999,999,999,973 | — | 273.7406 | 217.6969 | 65.0521 | 62.0258 |
| 100,000,000,000,033 | 7 | 0.0056 | 0.0331 | 61.4998 | 0.0613 |
| 100,001,880,003,211 | 10000019 | 279.8598 | 225.0403 | 64.1763 | 0.0492 |
| 9,999,999,999,999,937 | — | 2791.0883 | 2338.0870 | 297.9608 | 297.2138 |

For the prime near 10^16, shared evaluation is about 7.85× faster than Cycle 13 streaming and 9.37× faster than exact wheel search in this local benchmark. For small-factor composites the standalone shared evaluator wastes work; the adaptive screen improves that case. Closely spaced factors in the two semiprime examples are recovered by the existing square-difference idea in the adaptive wrapper, not a speedup attributable to multipoint evaluation. Cached Cycle 12 remains the bulk default. No claim against arbitrary modern state-of-the-art algorithms.

### Reproduce

```sh
python -m unittest discover -s tests -q
python tools/check_documentation_examples.py
python -m tools.benchmark_prime_multipoint_products batch 100000
python -m tools.benchmark_prime_multipoint_products batch 1000000 cycle12_cached cycle13_stream
python -m tools.benchmark_prime_multipoint_products segment 1000000 2 250000
python -m tools.benchmark_prime_multipoint_products segment 1000000 250001 500000
python -m tools.benchmark_prime_multipoint_products segment 1000000 500001 750000
python -m tools.benchmark_prime_multipoint_products segment 1000000 750001 1000000
python -m tools.benchmark_prime_multipoint_products standalone 0 1 2 3 5 6 7 8
python -m tools.benchmark_prime_multipoint_products standalone 4
```

## 7. Research decisions and outstanding work

162/162 integrated tests passed. The added tests independently check coefficient convolution, Horner evaluations for composite and prime moduli (including duplicate points), clipped interval products, group rows, least factors and proper factors through 10,000, invalid inputs and adaptive screening. The full-range benchmark additionally verifies every integer through one million. Nine standalone inputs were independently trial-verified, including the prime near 10^16. No full crore scan of the new method, large-input memory measurements, or benchmark against modern advanced primality algorithms has been run. We preserve the fast source-derived baseline and this separate derived research path, with explicit documentation of crossover and implementation overhead. Future work: improve the point tree using arithmetic-grid structure; investigate a lower-work product-of-values algorithm with factor localization; evaluate setup/memory costs and larger hard semiprimes without conflating factor discovery with probable-prime evidence. No historical ledger changes or live GitHub writes.
