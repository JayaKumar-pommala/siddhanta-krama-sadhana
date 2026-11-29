# संख्या–गुणकार अनुसन्धानम् — Cycle 09

**v1 · 2026-11-27 · Derived number theory, not a historical prime-testing attribution.** Original Sanskrit supplies arithmetic operations; the residue obstruction, square-bound search, wheel, prime-product index and prefix recovery are editorial deductions. Modern named tests and sieve are comparison/independent validation only. This is an independent mathematical research cycle, not closure of any of the 272 historical लीलावती loci.

[Native module](../src/prime_research.py) · [Tests](../tests/test_prime_research.py) · [Benchmark runner](../tools/benchmark_prime_research.py) · [Full benchmark JSON](../data/prime_research_benchmark.json) · [Cycle 08 Sanskrit dossier](lilavati/LILAVATI_CYCLE_08.md).

## 1. मूलपाठ and source operations

The exact accessible Cycle 08 archive was reopened. The following readings are from its [Sanskrit anthology](SANSKRIT_VERSES.md) and [कुट्टक dossier](KUTTAKA.md); the original source URLs and witness-local numbering are retained there. No new independent Sanskrit or manuscript verification is asserted.

### लीलावती 130 (local श्रेढी 55)

> विषमे गच्छे व्येके गुणकः स्थाप्यः समेऽर्धिते वर्गः ।  
> गच्छक्षयान्तमन्त्याद्व्यस्तं गुणवर्गजं फलं यत्तत् ।

विषम = odd, सम = even, व्येक = diminished by one, अर्धित = halved, वर्ग = square, व्यस्त = reverse order. Reduce odd count by one and record multiplication; halve even count and record squaring; replay the markers backwards. The existing `geometric_power` performs this operation. New `modular_power` retains the remainder after each step. Reduction is a derived extension, not a claim that the verse teaches modular exponentiation.

### आर्यभटीयम् गणितपाद 24

> द्विकृतिगुणात् संवर्गाद् द्व्यन्तरवर्गेण संयुतान्मूलम् ।  
> अन्तरयुक्तं हीनं तद्गुणकारद्वयं दलितम् ॥

Take the root of four times the product plus the square of the difference; increase and decrease by the difference and halve to get the factors. संवर्ग = product, अन्तरवर्ग = squared difference, मूल = root, गुणकार = factor. The related square/product relationships imply `(x−1)(x+1)=x²−1` (editorial deduction); no prime test is stated by the verse.

### लीलावती कुट्टक 64 (continuous 243)

> परस्परं भाजितयोर्ययोर्यः शेषस्तयोः स्यादपवर्त्तनं सः ।  
> तेनापवर्त्तेन विभाजितौ यौ तौ भाज्यहारौ दृढसंज्ञितौ स्तः ॥

The final nonzero remainder of mutual division gives the common divisor; cancellation gives the reduced quantities. शेष = remainder, अपवर्तन = common divisor, दृढ = reduced. The existing `mutual_divisor` is used unchanged. Division and remainder are also documented in the opening audit (continuous 18).

## 2. Derived modular operation and composite proof

For positive modulus N, replacing a factor by its remainder changes a product only by a multiple of N. Thus taking the remainder after each multiplication and square preserves the final power's remainder. The marker stack uses exact integers and no built-in modular `pow`.

If N=p is prime and a is not divisible by p, the p−1 nonzero residues multiplied by a remain distinct: if ai−aj is a multiple of p, then i−j must be, so i=j. They therefore permute the nonzero residues. Their product equals the original product modulo p; it is not divisible by p, so cancellation gives a^(p−1) ≡ 1. Failure of this equality proves composite. This is a mathematical proof supplied here, not a claim that the original Sanskrit verses state this theorem.

For odd N write N−1=2^s d with odd d, form x=a^d mod N and square repeatedly. If x is not 1 or N−1 and x²≡1, N divides (x−1)(x+1). The two common divisors with N are proper, and at least one exceeds one (for odd N, coprimality with both would contradict divisibility). A terminal residue other than 1 also proves composite. Initial 1 or a negative unit before the terminal exponent remains **inconclusive**. If the selected base has a proper common divisor with N, it provides a factor immediately; if the base reduces to zero, that particular base is inconclusive. This is equivalent in its base-2 pass/fail behavior to the modern strong probable-prime test; that comparison is separate, not the native source of the proof. No claim of a new universal fast primality test.

### 341 and 2047

341−1=340=4×85; 2^85 mod 341=32; 32² mod 341=1. Hence `(32−1)(32+1)=1023=3×341`. Mutual division gives common divisors 31 and 11, so 341=31×11. The production hybrid first checks small divisors and therefore finds 11 without the residue route; the standalone experiment intentionally bypasses that prefilter. For 2047=23×89, 2^1023 mod 2047=1, so the standalone residue procedure survives. This is why a pass is never labeled PRIME.

## 3. Exact proof and new proper-factor recovery

Every composite N has a prime divisor at most √N: if N=ab with 1<a≤b, then a²≤N and a has a prime divisor at most a. Testing all eligible divisors to the square bound is sufficient. The 30-wheel omits multiples of 2,3,5 after those checks; it is a derived search organization. The hybrid adds a composite witness stage after a fixed prefilter (primes ≤31), and uses exact wheel fallback for inconclusive candidates. When `recover_factor=True`, it also searches when a valid composite witness yields no factor. None of the prime results depends on a probable-prime test.

The earlier common-product criterion uses P(k)=product of all primes ≤k, k=floor √N. Then N is prime iff gcd(N,P(k))=1. A proper common divisor is already useful, but gcd can equal N: for N=30, k=5 and P(5)=30. The remedy is a **prefix search**: find the least integer j with gcd(N,P(j))>1. Since P changes only when a prime is introduced, the first nonunit common divisor equals that prime and is proper (j≤√N<N). For 30, gcd(30,P(2))=2. The monotone predicate admits binary search, which is a derived software technique. This recovers a proper divisor, possibly composite in the fast g<N branch; it is not full prime factorization. Index creation uses exact wheel proofs, not oracle primes. The at-bound API validates the supplied exact square bound; the standalone API uses native वर्गमूल. A trusted index must come from its builder and cover the bound. The prepared product table grows with the requested range and is not an arbitrary-large-integer solution.

![Common-product factor recovery](../assets/images/prime-product-prefix.svg)

## 4. Exhaustive experiment

Every integer 2–1,000,000 was classified by each exact method. Independent sieve reference: 78,498 primes and 921,501 composites; all proper factors checked by division. Python 3.13.5, Linux-6.18.57-x86_64-with-glibc2.41. One timed full consecutive pass per method, including result checking and counters. Timing depends on the local runtime, data structures, and precomputation; these are not identical low-level kernels and not a repeated microbenchmark. The prepared baselines advance the square bound during the consecutive sweep; they do not represent standalone arbitrary queries. Table setup: 0.000906 s for prime-list/product baselines and 0.001010 s for the split-factor index. The older prime-product method is reconstructed and rebenchmarked here, not a comparison with inaccessible earlier benchmark binaries.

| Method | Seconds | Errors | Composites with proper factor |
|---|---:|---:|---:|
| 30-wheel exact search | 2.746 | 0 | 921,501 |
| Residue + exact fallback (classification) | 3.459 | 0 | 851,564 |
| Residue + exact fallback (factor recovery) | 3.561 | 0 | 921,501 |
| Prepared prime-list division | 1.849 | 0 | 921,501 |
| Prepared common-product classification | 0.829 | 0 | 814,664 |
| Common-product with prefix factor recovery | 1.323 | 0 | 921,501 |

The hybrid classification uses 16,236,741 trial divisions and 4,065,336 modular multiplication/squaring operations, versus 19,493,423 trial divisions in the exact wheel. Counts omit common-divisor remainders, comparisons and control overhead; they are not equivalent cost units. The full-factor hybrid uses 19,393,209 trial divisions and the same modular product count. It is slower than the wheel in this run. The raw product criterion returns the whole N for 106,837 composites. The prefix variant recovers proper factors for every composite and is the fastest measured full-factor method in this specific prepared-table consecutive scan. Raw product classification remains fastest overall; no general performance superiority is claimed.

### Raw base-2 experiment (no small-prime prefilter)

Odd inputs: 499,999; composite witnesses: 421,456; proper factors recovered directly: 246,481; nontrivial roots of unity exposed: 199; composite survivors: 46. All primes remain inconclusive; none rejected. Composite survivors (not prime classifications): 2047, 3277, 4033, 4681, 8321, 15841, 29341, 42799, 49141, 52633, 65281, 74665, 80581, 85489, 88357, 90751, 104653, 130561, 196093, 220729, 233017, 252601, 253241, 256999, 271951, 280601, 314821, 357761, 390937, 458989, 476971, 486737, 489997, 514447, 580337, 635401, 647089, 741751, 800605, 818201, 838861, 873181, 877099, 916327, 976873, 983401. After small divisor prefilter the exact hybrid has 35 composite survivors requiring wheel proof. Unfiltered base-two pass is not an exact criterion. The exact hybrid classification identifies all composites but provides proper factors for 851,564; missing factors 69,937. Full-factor mode remedies this, with extra cost.

## 5. Conclusion and remaining research

Keep `prime_product_factor_at_bound` for bounded prepared-index bulk classification/factor recovery. Use `exact_wheel` as a simple exact standalone fallback; the derived residue routine is useful for obtaining composite witnesses on larger candidates, but the current benchmark shows no speed advantage at this scale. Further benchmark standalone queries, larger ranges, memory use, repeated independent timings, and block-product indexing before generalizing. Do not infer historical authorship of modern primality algorithms. No historical ledger gate is promoted by this mathematical extension.


## Subsequent research

[Cycle 10 grouped product and factor constructions](PRIME_FACTOR_CONSTRUCTIONS.md) builds on the earlier exact predicate without requiring a prime list; earlier timing results remain historical.
