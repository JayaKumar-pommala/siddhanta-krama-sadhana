# Cycle 17 — Exact range generation and recursive primality certificates

## Scope and provenance

Primary goal: identify or generate primes efficiently, independently of factor recovery for the input. This is an explicitly **modern computational profile**, not a claim that the following primality theorems occur in the original Sanskrit texts. The original गुण–वर्ग, शेष and अपवर्तन arithmetic and earlier derived product implementations remain separate and unchanged. [Cycle 16](PRIME_CLASSIFICATION.md) is the baseline. [Implementation](../src/prime_proofs.py), [tests](../tests/test_prime_proofs.py), [benchmark tool](../tools/benchmark_prime_proofs.py), [raw measurements and certificates](../data/prime_proofs_benchmark.json).

## 1. Exact segmented sieve

For inclusive [L,U], generate base primes through floor(sqrt(U)). Represent only odd numbers in a segment with first odd l and last odd h. For each odd base prime p with p²≤h, begin at max(p²,ceil(l/p)p); if even, advance by p. Mark each odd multiple, index step p. A composite in this interval has a smallest prime divisor at most sqrt(U), which must mark it, while starting at p² never strikes the prime itself. Handle 2 separately. The fixed default buffer has 32,768 odd positions. Memory is O(sqrt(U)+segment size), not independent of U, because base prime preparation is required. The flag API emits odd positions only; enumeration and counting include 2.

Median of three calls, including base preparation and count; full-array flags compared to every corresponding segmented flag outside timings. Peak traced Python allocations measured separately (not RSS):

| Upper limit | Prime count | Full sieve seconds | Segmented seconds | Full peak bytes | Segmented peak bytes |
|---:|---:|---:|---:|---:|---:|
| 10,000,000 | 664,579 | 0.014490 | 0.031550 | 8,333,551 | 104,594 |
| 100,000,000 | 5,761,455 | 0.288540 | 0.641662 | 83,333,551 | 135,914 |

Full sieve is faster for these complete ranges; segmented sieve reduces peak traced allocations by ~613x at 100m. Both tests count, not write/export, primes. For [1,000,000,000,000, 1,000,000,099,999], enumeration yielded 3,614 primes in 0.056002 s median, compared to 0.164859 s for bounded exact MR applied to all 100,000 numbers. Lists agree exactly; first and last primes are 1000000000039 and 1000000099841. This gives a useful independent control for a high interval, not a claim that a sieve from zero to 10^12 was executed.

## 2. Recursive Pocklington proof and cubic-bound refinement

Suppose F divides n−1 and all prime powers in F are known and proved. For each distinct prime q of F require an integer a (possibly different for each q) satisfying:

- a^(n−1) ≡ 1 mod n;
- gcd(a^((n−1)/q)−1,n)=1.

For each prime divisor p of n, the order of a modulo p divides n−1 and does not divide (n−1)/q. Thus it contains the full q-power in n−1, in particular that in F; hence F divides p−1. If F²>n, every prime divisor exceeds sqrt(n), proving primality. Unlike Cycle 16, a q beyond the published bounded MR range may be established by its own certificate; the verifier checks each child with q<n, and stops at primes within the published deterministic bound. Certificate verification does not trust the factor-search generator. Failed proof search is inconclusive, not composite.

A BLS-style refinement permits F³>n. If n composite, all its prime divisors are ≥F+1, so there can be only two, counted with multiplicity. Write n=(aF+1)(bF+1), a,b positive integers. If a+b≥F then ab≥a+b−1≥F−1, giving n≥(F−1)F²+F²+1>F³, contradiction. Thus a+b<F. Let R=(n−1)/F, (t,s)=divmod(R,F); then t=ab and s=a+b. Composite is possible only if s²−4t is a nonnegative perfect square with the appropriate parity and positive integer roots. If those conditions fail, n is prime. This is the explicit quadratic exclusion implemented after verifying the same witness conditions. It is not a new primality theorem. Example: n=337, F=16=2^4, witness a=5; F²=256<337<F³=4096. R=21, t=1, s=5, discriminant 21, not a square; the certificate establishes primality without factoring the remaining 21. The verifier also tests a composite-shaped quadratic, malformed witnesses and missing large-prime child proofs.

Sources: [Pocklington theorem and BLS cubic refinement, FLINT documentation](https://flintlib.org/doc/algorithms/number-theory/primality-proving.html); [Sorenson–Webster bound](https://arxiv.org/abs/1509.00864). This is a direct proof of the stated sufficient criterion, not a claim of implementing all BLS tests. The factor preparation uses trial primes through 10,000 plus deterministic-seeded, globally bounded Pollard rho (100,000 iterations by default) on factors of n−1, never requires factoring the input n. Witness bases 2..64, depth 16. Child factor candidates that pass a fixed-base screen beyond the bound are accepted only after a recursive certificate. Bounded attempts can fail even for actual primes. The exact bounded classifier and Mersenne theorem are retained unchanged.

### Actual proof results

The previous 40-digit candidate `9999999999999999999999999999999999999983` now has a verified certificate. Known top-level F contains 2×7×311×2081×149927568276670622397029177. The 27-digit factor itself exceeds the deterministic bound and is proved by a child certificate, with known factors 2³,769,2957,4916701379. The remaining factor in either n−1 need not be completely factored. Median generation 29.226 ms; raw certificate and verification time in benchmark. The previous 60-digit candidate `999999999999999999999999999999999999999999999999999999999839` remains inconclusive (157.297 ms median) at the default budget.

Six reproducibly sampled candidate primes for each of 40, 60 and 80 digits were selected by SymPy nextprime (selection/reference only, not independent proof beyond 64 bits). 4/6, 0/6, 0/6 respectively were certified; remaining 14 inconclusive. Small sample, not a population estimate. No arbitrary unstructured large-input proof guarantee. General APRCL/ECPP would be appropriate; PARI/GP is not installed in this runtime, so neither was implemented or benchmarked. [PARI/GP describes its exact proving routes](https://pari.math.u-bordeaux.fr/faq). No fixed-base pass is reported as proof.

## 3. Constructing primes with known certificates

If q is a proven prime with certificate, search n=2kq+1 of a target decimal length, restricted to n<q². If the Pocklington congruences hold for q, F=q already exceeds sqrt(n). The proof for q becomes the child of n. Candidate screening is merely a performance filter; verify every generated proof independently of the generator. The API `extend_certified_prime` starts with the smallest k giving n at least 10^(digits−1), tries up to 10,000 candidates and at most 64 witness bases; returns None when exhausted. No guarantee of finding a prime within budget. This is structured generation, not a proof of a supplied arbitrary number or a uniform/cryptographic prime generator. No claim of novel prime values or record size.

Starting with the certified 40-digit n above, successful consecutive extensions (median three calls, parent proof verification included):

| Decimal digits | Generation seconds | Verification seconds (median 10) |
|---:|---:|---:|
| 60 | 0.001814472 | 0.0003263965 |
| 100 | 0.007085610 | 0.0005006645 |
| 180 | 0.084232473 | 0.0013958725 |

Full decimal values and nested proofs in [benchmark JSON](../data/prime_proofs_benchmark.json). These structured examples do not resolve the previous arbitrary 60-digit candidate. The benchmark tool regenerates the chain. All APIs are standard-library only; SymPy is optional sample selection in benchmark only.

## 4. Validation and remaining work

185 integrated tests (8 added) and 45 existing documentation checks pass. All historical gate statuses remain untouched, previous source modules preserved. Timing varies by machine and input; no universal superiority over specialized libraries or arbitrary-prime proof engine is claimed. Next: exact APRCL/ECPP backend availability and validation, faster proof preparation and independent certificate verification across diverse unstructured inputs. Full sieve remains recommended when small enough to fit memory, segmented for large ranges, bounded MR for general small integers, recursive proof or explicitly inconclusive beyond the published bound. Keep historical Sanskrit evidence independent of these modern profiles.
