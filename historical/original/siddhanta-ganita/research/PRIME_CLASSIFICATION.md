# Cycle 16 — Primality classification first

## Objective and provenance

The user changed the primary success criterion from factor recovery to **prime identification, irrespective of strategy**. This dossier separates the modern classification profile from the earlier native Sanskrit mathematical profiles. The historical source ledger, original verses, source-specific formulas and existing factor-recovery modules remain unchanged. No Sanskrit verse is credited with a modern primality theorem. The older गुण–वर्ग, शेष, वर्गान्तर and अपवर्तन combinations remain valid derived mathematics. See [Cycle 15](PRIME_COMBINED_RESULTANT.md), [Cycle 14](PRIME_MULTIPOINT_PRODUCTS.md), and [Cycle 09](PRIME_NUMBER_RESEARCH.md). Modern methods are now permitted as an explicitly separate engineering profile, not as authority for interpreting Sanskrit texts.

[Implementation](../src/prime_classification.py) · [Tests](../tests/test_prime_classification.py) · [Benchmark](../tools/benchmark_prime_classification.py) · [Raw results](../data/prime_classification_benchmark.json).

![Classification routes](../assets/images/prime-classification-routes.svg)

## 1. Exact classification without recovering factors

A prime is an integer greater than one with no positive divisors other than one and itself. A primality classifier need not return a factor of a composite. The prior product test still works: screen 2,3,5, form a product over remaining candidate divisors through floor sqrt(n), take gcd(n, product). In the new `shared_is_prime` API, a nonunit gcd is sufficient to return False, even if it equals n. No factor localization is needed. It reuses the existing shared polynomial product, with stdlib `gcd` and `isqrt` as explicitly modern accelerators. Correctness follows from coverage of all possible smallest prime divisors. This remains a comparatively expensive standalone method at large n.

## 2. Published bounded Miller–Rabin profile

Write n−1=2^s d with d odd. For each prescribed base a compute x=a^d mod n. If x equals 1 or n−1, the round passes. Otherwise square up to s−1 times, seeking n−1; encountering 1 first or never reaching n−1 is a compositeness witness. The necessary condition for primes follows because nonzero residues modulo a prime form a field: the only square roots of 1 are ±1, and Fermat's theorem gives a^(n−1)=1 for nonzero a. A base reduced to zero is skipped. A passing round alone does not establish primality. Published exhaustive strong-pseudoprime bounds justify the following exact witness sets. Bounds are strict.

| n below | Bases |
|---:|---|
| 2047 | 2 |
| 1373653 | 2,3 |
| 25326001 | 2,3,5 |
| 4759123141 | 2,7,61 |
| 2^64 | 2,325,9375,28178,450775,9780504,1795265022 |
| 318665857834031151167461 | first 12 prime bases (2 through 37) |
| 3317044064679887385961981 | first 13 prime bases (2 through 41) |

The smaller cutoffs and witness sets are recorded in the published strong-pseudoprime sequence and witness records. The last two are due to Sorenson and Webster. Small-prime screening precedes exponentiation; the product-style square-root divisor search is unnecessary on this route. `is_prime_bounded` returns exact Boolean results below the last bound, rejects inputs at or above it, and returns False for integers below 2. No previously generated prime list is required: the fixed small bases are constants. The relation to the earlier गुण–वर्ग + शेष procedure is arithmetic (efficient powers and remainders), not historical attribution. Python `pow(a,d,n)` is the modern implementation.

Sources: [Sorenson and Webster, Math. Comp. 86 (2017), 985–1003, DOI 10.1090/mcom/3134](https://doi.org/10.1090/mcom/3134); [arXiv:1509.00864](https://arxiv.org/abs/1509.00864); [OEIS A014233](https://oeis.org/A014233); [deterministic witness-set records](https://miller-rabin.appspot.com/); [64-bit implementation discussion](https://cp-algorithms.com/algebra/primality_tests.html).

## 3. Exact Pocklington proof above the bounded range

Let n−1=F R, F fully factored into verified prime powers, F²>n. For each distinct prime q dividing F find a base a such that

`a^(n−1) mod n = 1`, and `gcd(a^((n−1)/q)−1,n)=1`.

Every prime divisor l of n must have q^e dividing l−1 for each q^e in F: the order of a modulo l divides n−1 but not (n−1)/q, so contains at least that prime power. Thus F divides l−1 and l>sqrt(n). A composite would have a divisor at most sqrt(n), a contradiction. The certificate records (q,e,a) and n. The independent verifier checks exact bounded primality of each q, distinctness, product divisibility, witness congruences and F²>n. `pocklington_certificate` attempts to strip prime factors of n−1 up to 100000, optionally accepts a remaining cofactor only if the published bounded test proves it prime, and tries bases 2 through 64. It may stop after enough factors are established; it does not need to factor n or completely factor n−1. This is a bounded proof attempt, not a universal fast proof algorithm. [Pocklington theorem and proof](https://flintlib.org/doc/algorithms/number-theory/primality-proving.html).

Actual proof of the 30-digit integer `999999999999999999999999999989`: F uses 2², 11, 49333, 460691073465484103393819; each q is below the deterministic bound, base 2 satisfies both checks for each q. Their product equals n−1. The raw JSON contains the complete certificate and all timings. The nearby 25-digit prime also has a verified certificate. General candidates near 10^40 and 10^60 passed the fixed-base screen but the bounded certificate search failed, so remain **inconclusive** in this implementation; the optional external SymPy reference is not a proof above 64 bits. A caller can explicitly request the potentially impractical exact product fallback (`exact_fallback=True`), or use a future general-purpose proof engine. No false exact claim based on a probable-prime screen.

## 4. Special form: Lucas–Lehmer

For M=2^p−1 with p an odd prime, initialize s=4 and repeat s←(s²−2) mod M exactly p−2 times. M is prime iff the final residue is zero. p=2 handled separately; composite p implies composite M by the difference-of-powers factorization. This is a modern theorem for the special Mersenne form, not a general primality test or a Sanskrit theorem. The squaring recurrence is computationally similar to earlier repeated-square arithmetic. [Keith Conrad, Lucas–Lehmer test](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/lucas-lehmer-test.pdf). We executed it for p=127,521,1279,2203,4423; all five return prime. The last number has 1332 decimal digits. These are known examples, not newly discovered primes. The dispatcher recognizes the special form beyond the bounded MR range before a general proof attempt.

## 5. Consecutive range: exact odd-only sieve

Store only odd positions; index i represents 2i+1. Mark 1 nonprime. For each still-unmarked odd p≤sqrt(limit), mark odd multiples beginning at p² with index step p. Every odd composite has a smallest prime divisor at most sqrt(n) and is marked when that prime is processed. 2 is handled separately. `odd_prime_flags` returns the compact array, `primes_through` enumerates prime values. The timed benchmark expands flags into an identical one-byte-per-input output for all methods; output construction is included. The sieve uses O(limit) storage (half as many flag positions as the full sieve); it is not appropriate for arbitrary huge standalone integers. A segmented sieve is a future extension.

## 6. Measured batch performance

Local Python 3.13.5, Linux x86-64. All output flags compared byte-for-byte with the separate existing full sieve, outside timed intervals. No factor retrieval or factor verification in any timed method. The previous fixed MR64 comparator is unchanged. For Cycle 12 root-gcd, reuse prepared tree root for n>tree.bound; use small reference sieve for the lower subrange where the product can contain n itself. Root preparation is separately reported, small lookup preparation was outside timing and not separately measured. This is a classification-only hybrid control, not a claim about original Cycle 12 factor-recovery timings. Three runs at 1m, median; 10m sieve median of three, two other 10m methods single passes. Actual measured values:

| Method | 2..1,000,000 | 2..10,000,000 |
|---|---:|---:|
| Odd-only sieve, full output | 0.001221259 s | 0.035133532 s |
| Cycle 12 root-gcd classification | 0.189771041 s | 4.460701398 s |
| New bounded MR classification | 0.508790684 s | 5.867273726 s |
| Previous MR64 classification | 0.926746025 s | not run |

All methods match 78,498 primes through 1m and all tested methods match 664,579 through 10m; zero discrepancies. The 10m sieve times varied (0.00990–0.06841 s); report median, not best run. It is the best measured bulk route, not a new sieve algorithm. Traced peak Python allocations for compact 10m odd flags alone: 8,333,551 bytes including transient marking arrays (not full-output benchmark storage). Memory is not process RSS.

## 7. Standalone timing and additional validation

| Candidate near | Cycle 14 classification-only | New dispatcher | Decision |
|---|---:|---:|---|
| 10^10 | 2.909 ms | 0.02245 ms | prime |
| 10^12 | 13.881 ms | 0.02752 ms | prime |
| 10^14 | 65.674 ms | 0.02956 ms | prime |
| 10^16 | 291.431 ms | 0.03587 ms | prime |
| 10^18 | 1864.900 ms | 0.04458 ms | prime |
| 10^20 | not run | 0.08362 ms | prime |
| 10^22 | not run | 0.09174 ms | prime |
| 10^24 | not run | 0.10596 ms | prime |
| 10^25 | not run | 0.58358 ms | certificate |
| 10^30 | not run | 1.61469 ms | certificate |
| 10^40 | not run | 2.42335 ms | inconclusive |
| 10^60 | not run | 2.64743 ms | inconclusive |

Cycle 14 timing includes preparation; median of three calls. Bounded dispatcher median of 30 fresh calls; larger proof attempts median of seven. The earlier seven-base MR64 comparator remains slightly faster for some individual inputs (e.g. ~0.038 ms vs ~0.045 ms at 10^18); the new route improves sequential classification through small-prime screening and bound-adaptive witnesses. It is not a breakthrough over existing advanced primality testing algorithms. Traced peak Python allocations: bounded near 10^20, 1,316 bytes; Pocklington near 10^30, 83,847 bytes; Cycle 14 near 10^12, 379,410 bytes. Different inputs, not a like-for-like memory ratio. Optional independent SymPy comparison on 5,250 seeded 32/64/67/79/81-bit inputs (including 250 intentionally sampled primes) agreed throughout the published bound. SymPy is a benchmark dependency only and its probable-prime decisions above 64 bits are not independent exact proofs. The bounded profile's exactness comes from the published bounds, not these random tests.

Special Mersenne examples, median three runs: p=127, 39 digits, 0.0305 ms; p=521, 157 digits, 0.419 ms; p=1279, 386 digits, 4.350 ms; p=2203, 664 digits, 20.786 ms; p=4423, 1332 digits, 152.934 ms. Only special-form inputs, not general primes of comparable size. Source and tests use only the standard library.

## 8. Status and future work

177 integrated test methods and 45 documentation arithmetic checks pass. Exact bounded classification, exact range generation, certificates and the special form are distinct routes. Factorization remains independently available but is no longer the benchmark objective. The previous mathematical profiles and historical ledger are preserved. No live GitHub commit or scheduled worker change. The user may choose modern strategies for this prime-identification objective; original Sanskrit research policy remains intact. Next: segmented ranges, faster compiled primality controls, general-purpose certificate/proving tools (APRCL/ECPP or recursive certificates) for large unstructured integers; optimize only against like-for-like classification. Universal fast primality proof beyond the published bound has not been established by this release.
