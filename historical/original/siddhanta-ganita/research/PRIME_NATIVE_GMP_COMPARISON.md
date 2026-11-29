# Cycle 19 — Siddhanta Modern inventory and Cycle 14 C/GMP comparison

**Scope:** classification only, not factor recovery. Original Sanskrit evidence, our derived algorithms, and established modern procedures remain separate. This is a new integrated software snapshot based on the actual Cycle 17 archive, with the Cycle 18 comparison supplement preserved. Neither historical ledger status nor prior Python algorithms are changed. No live GitHub write.

## Profile inventory

| Algorithm | Profile | Actual status |
|---|---|---|
| Source-defined वर्ग, वर्गमूल, शेष, अपवर्तन, श्रेढी, अङ्कपाश and other operations | Siddhanta Native | Earlier source modules and Sanskrit dossiers; none alone is an attested prime test |
| Candidate products, symmetric wheel blocks, grouped products, streaming modular products | Siddhanta Derived | Cycles 09–13 integrated |
| Square-block polynomial, monic remainder tree, Newton inversion, carry-free packing | Siddhanta Derived, modern computational techniques | Cycle 14 integrated Python and Cycle 19 C/GMP port |
| Combined resultant, aggregate remainder | Siddhanta Derived, modern computational experiment | Cycle 15 integrated |
| Bounded deterministic Miller–Rabin | Siddhanta Modern | Cycle 16/17 Python; Cycle 18 C prototype now optional compiled backend |
| Odd-only Eratosthenes and segmented sieve | Siddhanta Modern | Cycles 16/17 integrated |
| Pocklington, recursive certificates, BLS-style cubic bound | Siddhanta Modern | Cycles 16/17 integrated |
| Pollard rho for proof-factor preparation | Siddhanta Modern | Cycle 17 integrated, not a primality theorem |
| Lucas–Lehmer and structured certificate generation | Siddhanta Modern | Cycles 16/17 integrated |
| Fermat, seeded MR16, Solovay–Strassen, BPSW/SymPy, GMP probable-prime API | Modern comparative methods | Cycle 18 archived benchmark only |
| Euler, Atkin, Sundaram, NumPy odd sieve | Modern comparative methods | Cycle 18 archived benchmark only |
| APR-CL, ECPP, AKS, Proth, Pépin, Pratt certificates, native primesieve | Modern reference | Not implemented/integrated in this snapshot |

Actual source: [Cycle 14](../src/prime_multipoint_products.py), [Cycle 16](../src/prime_classification.py), [Cycle 17](../src/prime_proofs.py), [Cycle 18 comparison](../shared/dossiers/number-theory/cycle-18-comparison/MODERN_PRIME_COMPARISON.md). GMP is an existing general arithmetic library; C/GMP is not a Sanskrit mathematical provenance label.

## C/GMP implementation of Cycle 14

Let B=floor(sqrt(N)); screen 2,3,5 and perfect squares. Choose m=max(1,floor(sqrt(floor((B+1)/120)))). Each group covers 30m integers, with 8m coprime-to-30 candidates paired symmetrically around its centre. One polynomial F(Q)=product(Q-d²) has degree 4m. Its values at successive group centre squares are computed with the original Cycle 14 balanced monic product/remainder tree. Include the clipped tail exactly. The product of all remainders is R mod N; gcd(N,R)=1 iff N has no remaining possible divisor, hence is prime. A nonunit gcd, even gcd=N, proves compositeness; classification does not localize a factor.

The C port preserves these operations. For large polynomial convolution, pack each nonnegative residue coefficient into L 64-bit words with 64L >= 2 bit_length(N-1)+bit_length(min(length A,length B)); multiply the packed integers via GMP mpz_mul. This prevents inter-coefficient carries. Unpack and reduce using unsigned 128-bit arithmetic. Small convolutions use modular schoolbook multiplication. Reverse monic divisors, use truncated reciprocal doubling g<-g(2-fg), and calculate remainders without nonunit inversions. The proof applies equally for composite modulus N. No MR or GMP built-in prime test is called by the derived path. This is the same classification variant as Python shared_is_prime (no factor recovery), with hardware-friendly exact integer arithmetic, not a new historical rule.

[Compiled derived source](../native/derived/cycle14_gmp.c) · [Compiled modern source](../native/modern/exact_gmp.c) · [Explicit Python wrapper](../src/prime_native_backend.py) · [Build instructions](../native/README.md) · [Regression tests](../tests/test_prime_native_backend.py).

## Same-input execution benchmark

Environment: 3.13.5 Python; gcc (Debian 14.2.0-19) 14.2.0; GMP 6.3.0. Both C functions compiled in the same shared library with -O3. Timings in microseconds, median of three batches; decimal conversion, FFI overhead, fresh polynomial preparation and classification included. MR batches use 1000 calls; expensive Cycle 14 calls use one call per batch; fast exit controls use 1000. Every standalone result matched the bounded exact MR reference. No factor recovery. Standalone validation performed outside measured intervals; the range validation includes per-result comparison overhead. The max-u64 prime was not rerun in Python Cycle 14.

| N | Result | Cycle14 Python (µs) | Cycle14 C/GMP (µs) | MR Python (µs) | MR C/GMP (µs) |
|---|---|---:|---:|---:|---:|
| 9999999967 | Prime | 3141.506 | 208.692 | 25.503 | 3.292 |
| 999999999989 | Prime | 15212.168 | 1254.676 | 30.651 | 3.512 |
| 99999999999973 | Prime | 72702.099 | 7530.801 | 36.263 | 3.750 |
| 9999999999999937 | Prime | 361746.119 | 33195.997 | 43.220 | 5.068 |
| 999999999999999989 | Prime | 2190015.528 | 268253.365 | 49.993 | 4.379 |
| 18446744073709551557 | Prime | Not measured | 707366.862 | 62.513 | 4.978 |
| 341550071728321 | Composite | 111588.293 | 11087.135 | 20.241 | 2.996 |
| 100001880003211 | Composite | 79199.465 | 7914.569 | 5.077 | 1.182 |
| 1000006000009 | Composite | 0.253 | 0.620 | 5.842 | 1.475 |
| 999999999999999999 | Composite | 0.187 | 0.589 | 0.182 | 0.787 |

The port accelerates the tested prime cases by about 8.16–15.05x compared with the Python evaluator. At the 18-digit prime it still takes about 61,255x the time of C/GMP bounded MR. A fair comparison must acknowledge both use compiled arithmetic but different operations: the derived implementation uses GMP multiplication and fixed-width modular operations; MR uses GMP modular exponentiation. This is a measured implementation comparison, not an asymptotic lower bound or universal hardware claim.

## Exhaustive range and arithmetic checks

| Method | Inputs 2..1,000,000 | Primes | Composites | Errors | Seconds incl. validation |
|---|---:|---:|---:|---:|---:|
| cycle14_c_gmp | 999999 | 78498 | 921501 | 0 | 1.909520 |
| bounded_mr_c_gmp | 999999 | 78498 | 921501 | 0 | 0.941444 |


Independent odd sieve provides all flags. Four new optional compiled-backend test methods passed, covering 60 polynomial/point-set configurations (including repeated points, nonfields and near-uint64 moduli), 240 candidate interval products against direct multiplication and Python shared evaluation, 10,001 small classifications and explicit boundary/pseudoprime cases. Full integrated suite with compiled backend: 189/189. Documentation arithmetic checks: 45/45. The compiled library is excluded from the source archive; tests skip the four optional compiled cases when it is not built.

## Decision and limitations

Keep both profiles and the previous code unchanged. Modern MR is the preferred exact classifier within its published range; Cycle 14 C/GMP is an accelerated research alternative and no prepared prime list is needed. The new derived compiled profile supports N<2^64 only; Python Cycle14 is not limited by fixed word size but is resource intensive. MR C/GMP supports N<3317044064679887385961981 exclusively. General beyond-bound exact proof coverage remains unresolved (see Cycle17). No new memory comparison, arbitrary-size port, APR-CL/ECPP integration, or superiority over modern primality algorithms is established. No new Sanskrit historical gate is closed. This is a software implementation port and controlled benchmark, not a new prime-number theorem. No live GitHub commit.

[Raw benchmark JSON](../data/prime_native_backend_benchmark.json) · [Reproduce benchmarks](../tools/benchmark_native_prime.py) · [Build](../native/README.md).
