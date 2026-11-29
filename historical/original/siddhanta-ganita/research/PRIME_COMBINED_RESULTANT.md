# Cycle 15 — Direct combined remainders and prime-test validation

**Status:** tested derived computational research. Original Sanskrit operations remain authoritative for their own mathematical domains; this is not an attested Sanskrit primality rule. The previous source dossiers, मूलपाठ, commentary readings, formula profiles and historical research ledger remain unchanged. No new Sanskrit passage or historical gate is claimed here. The polynomial resultant is a modern mathematical comparison/experimental extension, not a source-derived historical algorithm. The independent modern primality comparator is confined to the benchmark.

## 1. What exactly is the prime test?

For integer N≥2, handle 2,3,5 as primes and test their divisibility. For a remaining integer N, let B=floor sqrt(N). Every composite N has a prime divisor p≤B. Since p cannot be 2,3,5 after screening, it occurs among the integers ≤B with residues 1,7,11,13,17,19,23,29 modulo 30. Let P be the product of those integers (including 1 does not change the product; empty product is 1). The equivalence is

`N prime iff gcd(N,P mod N)=1`, after the stated screening and excluding N=1.

Proof: if a prime p≤B divides N, it is a factor of P and hence of gcd(N,P). Conversely, if the gcd exceeds 1, it has a prime divisor shared by N and one of the product factors, which are all strictly below N. Thus N is composite. Subtracting multiples of N leaves the common divisor unchanged. If gcd equals N, compositeness is established but a smaller product or individual candidate must be used to obtain a proper factor. A returned proper factor is not necessarily prime unless the least-factor option is selected. This proof does not require a prepared prime list, and it is not a probabilistic test.

Example N=341 and 347 both have B=18; after screening P=7×11×13×17=17017. For 341, remainder 308 and common divisor 11 prove 341=11×31. For 347, remainder 14 and common divisor 1 establish primality. A square can be returned as a composite before constructing products (unless least-factor recovery needs further work).

## 2. Cycle 14 baseline and the new question

Retain the earlier source-based भागहार, शेष, वर्गमूल, वर्गान्तर, अङ्कपाश and अपवर्तन operations. Their individual derivations and Sanskrit evidence are documented in [Cycle 09](PRIME_NUMBER_RESEARCH.md), [Cycle 10](PRIME_FACTOR_CONSTRUCTIONS.md), [Cycle 11](PRIME_SQUARE_BLOCKS.md), [Cycle 12](PRIME_GROUP_PRODUCTS.md), [Cycle 13](PRIME_MODULAR_PRODUCTS.md) and [Cycle 14](PRIME_MULTIPOINT_PRODUCTS.md). In particular LIL-130 supports the गुण–वर्ग power procedure; the combined polynomial construction is derived, not quoted from the verse. For m consecutive complete blocks, x=30k+15m, F(Q)=∏(Q−d²), d from D_m. At the group centres Q_j=x_j² mod N, the full-group products are F(Q_j). The previous monic remainder tree computes all these values. The exact boundary is clipped and the final partial interval is scanned directly.

Cycle 15 asks for the single residue R=∏F(Q_j) mod N without separately evaluating every value. Two distinct implementations are evaluated, not conflated.

## 3. Aggregate-remainder control

Keep Cycle 14's evaluator. Multiply the complete group residues and the tail residue modulo N; compute one aggregate common divisor. If it is 1, all groups are clear. If it is a proper divisor, return it when a least factor is not requested. Otherwise use the retained group residues to find the earliest nonunit and replay the corresponding exact interval. This eliminates repeated gcd computations on prime inputs but does NOT eliminate the list of evaluated residues. `aggregate_shared_factor()` is the explicit control.

## 4. Direct combined product via polynomial resultant

Let H(Q)=∏(Q−Q_j), monic, and F(Q)=∏(Q−d²), also monic. The polynomial resultant is the product of F evaluated at the roots of H:

`Res(H,F)=∏_j F(Q_j)`.

The identity holds as a polynomial identity over integers and hence modulo any N. Repeated centre residues cause no problem. No individual F(Q_j) list is needed. The following recurrence computes it by Euclidean remainder steps. For A,B of degrees a,b (a≥b>0), leading coefficient c of B and nonzero remainder R=A rem B of degree r,

`Res(A,B)=(-1)^(ab) c^(a-r) Res(B,R)`.

Proof: at every root of B, A and R agree. By the root product definition, Res(B,A)=c^a∏A(β_i) and Res(B,R)=c^r∏R(β_i). Combine with the swap sign. The relation holds over the residue ring whenever c is a unit and division is defined, by the polynomial identity (or lifting the division identity). For constant B=c use c^a. If R is zero with B nonconstant, the resultant is zero. The implemented public routine uses degrees of reduced polynomials; zero-polynomial inputs are assigned zero by explicit API convention. It is not a fixed-degree Sylvester determinant API for arbitrary inputs whose leading coefficients vanish modulo N. Both original group polynomials are monic, so this issue does not arise at construction.

A crucial guard: Z/NZ need not be a field. Before dividing by a nonzero leading coefficient c, evaluate g=gcd(c,N) using mutual division. If g>1, it is strictly below N since 0<c<N: return that verified proper factor immediately, not a supposed resultant. If g=1, use the existing कुट्टक solver for c*u−1=N*v; u is the inverse. The division steps are a derived modern polynomial recurrence, not a historical Sanskrit interpretation. `pow` evaluates modular powers as a software accelerator; existing packed coefficient convolution is reused. If the resultant vanishes, do not return N as a factor. The exact existing evaluator localizes a divisor. A least-factor request also falls back if necessary. No modern prime oracle enters `src/prime_combined_resultant.py`.

![Aggregate and resultant routes](../assets/images/prime-combined-resultant.svg)

For a toy example F(Q)=(Q−4)(Q−16), points Q=25 and 49: individual products are 189 and 1485; the combined integer product is 280665. With N=77, both residues are 35 and 22, whose product reduces to 0. The resultant of H=(Q−25)(Q−49) and F likewise gives 0 (or the guarded recurrence may expose a proper divisor). The example illustrates the algebra, not an exact prime-test boundary. The candidate coverage and clipped-tail proof is separate.

## 5. Complexity and negative result

The ordinary Euclidean resultant often decreases polynomial degree by only one at each step. The sum of work over these steps grows roughly quadratically in the balanced polynomial degree. The implementation avoids normalization lists in common equal-degree and degree-gap-one steps but still performs repeated coefficient arithmetic. Cycle 14's fast packed multiplication and monic remainder tree can be much faster. Direct resultant evaluation is mathematically successful but NOT a speed improvement on hard prime inputs. A future divide-and-conquer polynomial gcd/resultant algorithm could reduce this overhead, but it has not been implemented. Do not call the resultant method the default. Aggregation alone can save modest time, but at 10^18 it was slightly slower in this run. Neither observation establishes universal performance ordering.

## 6. Actual validation and benchmark

Python 3.13.5. [Raw results](../data/prime_combined_resultant_benchmark.json), [reproducible benchmark](../tools/benchmark_prime_combined_resultant.py), [tests](../tests/test_prime_combined_resultant.py). Seven added unit-test methods cover independently multiplied root differences, general linear resultants, composite/nonunit branches, exact groups, least factors, boundaries and invalid domains. Existing 162 methods plus seven pass: **169/169**. Independent documentation checks: 45/45.

The complete scans use an independent sieve and validate every returned proper factor. Both new methods tested every input from 2 through 1,000,000: 78,498 primes; 921,501 proper composite factors; zero errors. Batch timings include verification; standalone medians of three fresh calls include preparation and exclude independent verification. The 100,000-range benchmark also cross-checks the modern comparator against the sieve. MR64 uses the seven fixed witnesses documented at https://cp-algorithms.com/algebra/primality_tests.html, for N<2^64 only. It is an independent exact classification control within that bound and does not promise factor recovery. Modern timing averages 1000 calls per repeat, then takes median of three averages. It is NOT used to select or implement the derived primality algorithms, except selecting the larger benchmark prime and independently checking all standalone results.

### Complete range benchmarks

| Range | Method | Seconds | Primes | Proper factors | Errors |
|---:|---|---:|---:|---:|---:|
| 2–100,000 | cycle14_shared | 0.845311 | 9,592 | 90,407 | 0 |
| 2–100,000 | cycle15_aggregate | 0.839598 | 9,592 | 90,407 | 0 |
| 2–100,000 | cycle15_resultant | 0.961931 | 9,592 | 90,407 | 0 |
| 2–1,000,000 | cycle15_aggregate | 15.959354 | 78,498 | 921,501 | 0 |
| 2–1,000,000 | cycle15_resultant | 17.424168 | 78,498 | 921,501 | 0 |

The Cycle 14 million-range control is preserved in the previous dossier, not rerun at this range during Cycle 15. Its earlier measurement was 16.791040 seconds. Cycle 15 measured both new methods independently. No crore-range scan was performed.

### Standalone benchmarks, milliseconds

| N | Result | Cycle 14 | Aggregate | Direct resultant | MR64 classification only |
|---:|---|---:|---:|---:|---:|
| 999,983 | Prime | 0.09774 | 0.10523 | 0.14487 | 0.00482 |
| 9,999,999,967 | Prime | 2.87597 | 2.83824 | 3.14402 | 0.02046 |
| 999,999,999,989 | Prime | 12.71288 | 11.90475 | 20.13858 | 0.02462 |
| 99,999,999,999,973 | Prime | 65.59895 | 62.42754 | 162.25498 | 0.03019 |
| 9,999,999,999,999,937 | Prime | 297.55618 | 288.34612 | 1491.59642 | 0.03637 |
| 1,000,036,000,099 | Composite; factor 1000003 | 12.49950 | 11.84088 | 19.36060 | 0.00317 |
| 100,000,000,000,033 | Composite; factor 4151 | 60.97241 | 62.32872 | 14.26135 | 0.00420 |
| 999,999,999,999,999,989 | Prime | 1812.71632 | 1827.16837 | Not run | 0.04155 |

The prime near 10^18 was independently checked with the bounded MR64 comparator; Cycle 14 and aggregate themselves supply exact divisor-product proofs. The direct resultant was not run there because its measured scaling at 10^16 was already poor. No test near 10^20 or new memory measurement. The modern comparator is orders of magnitude faster on classification alone; it does not generally produce a factor. A fair factor-recovery comparison against advanced factorization algorithms remains open.

## 7. Reproduce

```sh
python -m unittest discover -s tests -q
python tools/check_documentation_examples.py
python -m tools.benchmark_prime_combined_resultant batch 100000
python -m tools.benchmark_prime_combined_resultant batch 1000000 cycle15_aggregate
python -m tools.benchmark_prime_combined_resultant batch 1000000 cycle15_resultant
python -m tools.benchmark_prime_combined_resultant standalone
python -m tools.benchmark_prime_combined_resultant large
```

## 8. Research decision

Keep Cycle 12 for bulk, Cycle 14 adaptive for standalone factor-capable exact testing, and both Cycle 15 implementations as optional research methods. Next: faster divide-and-conquer resultant evaluation, verified peak allocations, and comparisons separated into primality-only and proper-factor tasks. No historical ledger promotion, no hourly scheduling and no live GitHub write.
