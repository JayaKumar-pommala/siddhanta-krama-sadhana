# संख्या–गुणकार अनुसन्धानम् — Cycle 10

**Scope.** Reopened the actual Cycle 09 repository and the all-cycle formula review. Preserved all prior source modules and historical ledger bytes. This is a new derived investigation using native mathematical building blocks, not a claim that Sanskrit authors stated the new prime-testing algorithms. Existing source readings and witness qualifications remain in the linked dossiers; no new direct manuscript collation or historical gate promotion. No scheduled worker restarted.

[Previous cycle](PRIME_NUMBER_RESEARCH.md) · [Prior all-cycle review](../shared/dossiers/number-theory/cycle-10/all-cycle-review/ALL_CYCLE_PRIME_FORMULA_REVIEW.md) · [Native-derived code](../src/prime_factor_constructions.py) · [Tests](../tests/test_prime_factor_constructions.py) · [Raw results](../data/prime_constructions_benchmark.json).

## 1. Source foundation and exact boundaries

| Sanskrit mathematical building block | Source evidence already collated in repository | Derived use here |
|---|---|---|
| अङ्कपाश, successive products | [LIL-261–270](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md), [combinatorics dossier](COMBINATORICS.md) | Group products of ordinary candidate divisors; do not generate a prime list. |
| वर्गमूल | [आर्यभटीयम् गणितपाद 2.4, root extraction](ROOT_EXTRACTION.md) | Exact floor and ceiling square bounds. |
| अपवर्तन, mutual division | [LIL-242–243, कुट्टक](KUTTAKA.md) | Identify shared factors, descend only into groups with nonunit mutual divisor. |
| छन्दश्चिति | [LIL-112–116](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md) | Predict the first selection-count divisibility failure. |
| संवर्ग–अन्तर | [आर्यभटीयम् गणितपाद 2.24](GENERAL_MATHEMATICS.md) | Bounded square-difference search. |
| वर्गप्रकृति, भावना, चक्रवाल | [बीजगणितम् witness-local 70–75](CHAKRAVALA.md) | Inspect factor evidence from both final and intermediate cyclic states. |

The Sanskrit text underlying these operations is preserved in the source dossiers and [anthology](SANSKRIT_VERSES.md). This analysis does not reproduce the complete source texts or infer an ancient prime test from the derived combinations. Modern algorithms are validation/comparison only; the tree data structure, square filters, search strategies and formal proofs are explicitly editorial extensions, not historical mathematical authority.

## 2. अङ्कपाश + अपवर्तन — grouped product, no prime list

The earlier common-product approach stores every growing prefix of primes. The all-cycle review established the exact alternative using every integer through the square bound, or 2,3,5 and all numbers coprime to 30. Cycle 10 changes the **computational structure**.

Given maximum M, use native वर्गमूल to determine B=floor sqrt(M). Form an ascending row of integers 7..B not divisible by 2,3,5. Do not classify the row into primes and composites. Pad with ones only at the end to a power-of-two length; repeatedly multiply adjacent pairs until one product remains. Each intermediate product is retained as a group. For example candidate row 7,11,13,17,19,23,29,31,37,41,43,47,49,... explicitly includes composite 49. The small primes 2,3,5 are screened separately. The row contains all prime divisors from 7 to B. The product is fixed for every query within the prepared range.

**Exact algorithm for 2<=n<=M.** First screen 2,3,5 (a number equal to the divisor itself is prime). Compute g=gcd(n,root product) by native mutual division. If g=1, return prime; if 1<g<n and any proper factor is sufficient, return g. Otherwise descend from the root into the left subtree if its product shares a nonunit common divisor with g; choose the right subtree otherwise. At a leaf recover its common divisor with g. If the resulting factor equals n, return prime; otherwise return that proper factor. The optional `least=True` mode always descends for nonunit gcd and yields the least prime factor.

**Proof.** Every composite n<=M has a least prime divisor p<=sqrt(n)<=B. It either belongs to the three small cases or occurs in the ascending row. If no retained candidate shares a divisor, n cannot be composite. In the first leaf sharing a nonunit divisor, that leaf must be prime: if it were composite, a smaller prime factor of the shared divisor would already be present and would precede it. If that leaf equals n, n has no smaller prime factor and is prime. This also handles prime n<=B correctly, even though the fixed root product includes n itself. For default mode a returned proper gcd can be composite; recursive decomposition classifies all cofactors until they are prime. Thus the method can return complete factorization, not merely a witness. A tree constructed for a maximum M is required; out-of-range queries are rejected. No unknown larger prime is needed to build the tree.

**Example:** n=95, the small screen returns 5; the remaining 19 is prime. n=77 has shared product divisor 77 in a tree covering both 7 and 11; descent identifies 7, giving 7×11. A fixed product containing n itself does not wrongly classify a small prime such as 11, because the first shared leaf equals n. The grouped products need not be rebuilt for every input. This is a product-tree realization of the earlier mutual-divisor proof, not a new fundamental prime law.

![Grouped product search](../assets/images/prime-candidate-tree.svg)

## 3. Benchmark results

All factor-recovery modes were checked against an independent sieve, with every nonprime result additionally verified to satisfy 1<f<n and f dividing n. Setup is measured separately, and times include validation and loop overhead. The same native `mutual_divisor` is used. One sequential pass per method except the explicitly repeated control. CPU scheduling and implementation differences affect wall time. Integer payload is a byte-count proxy for stored big integers (prefix: unique values; tree: all stored entries), excluding Python object and reference overhead; it is not total resident process memory.

| Range | Method | Seconds | Proper factors | Errors | Integer payload bytes |
|---|---|---:|---:|---:|---:|
| 2–1,000,000 | Prime-prefix baseline | 1.117344 | 921,501 | 0 | 13,098 |
| 2–1,000,000 | Ordinary-candidate prefix | 1.276436 | 921,501 | 0 | 34,924 |
| 2–1,000,000 | New candidate tree | 0.699999 | 921,501 | 0 | 3,641 |
| 2–1,000,000 | Tree, least prime factor | 0.994861 | 921,501 | 0 | 3,641 |
| 2–10,000,000 | Prime-prefix baseline | 16.971829 | 9,335,420 | 0 | 112,831 |
| 2–10,000,000 | New candidate tree | 10.263449 | 9,335,420 | 0 | 13,070 |

Prime counts: 78,498 and 664,579 respectively. New tree is ~1.60× and ~1.65× faster than the implemented prefix **factor-recovery** comparator for these bulk runs, with ~88.4% smaller integer payload at 1 crore. Not a comparison against all modern methods, nor against classification-only timings. Standalone factor-query correctness also tested for 999,983 (prime), 99,999,983 (proper divisor 817), and 9,999,999,983 (proper divisor 3137). For the latter case B=100,000, construction ~0.0209 s, query ~0.00022 s, stored integer payload 846,811 bytes; single timings are illustrative. No claim of efficient arbitrary-bit-length factorization.

**Control:** Three million-input runs in alternating order give median 1.30958 s for prime-prefix, 0.82678 s for ordinary-candidate tree, 0.76738 s for an otherwise identical known-prime tree. Thus the prime-free version's primary benefit is eliminating the prime-list preparation; the grouping/small-factor screening jointly produce most of the observed speed advantage. The known-prime tree remains faster on these warm queries. This does not isolate the effect of grouping alone. All timing arrays and setup/payload results are recorded in the JSON. Complete prime factorizations independently verified for all 99,999 integers 2..100,000, with prime leaves and product reconstruction.

## 4. छन्दश्चिति — avoid enormous coefficients, but not a new search

The previous review proved that the first k for which n does not divide C(n,k) is the least prime factor p of composite n, when scanning through floor sqrt(n). A stronger exact conclusion follows without computing the large coefficient:

`C(n,p) = (n/p) C(n−1,p−1)`.

Modulo p, the product in C(n−1,p−1) reduces to (-1)^(p−1), because 1..p−1 are invertible modulo p. For odd p this is 1; for p=2 it is also 1 modulo 2. Therefore

`C(n,p) mod n = n/p`.

For k<p, gcd(n,k)=1 and the identity `k C(n,k)=n C(n−1,k−1)` proves divisibility. Thus for a composite n the first nonzero remainder identifies its cofactor exactly. For 95, the remainders for k=1..5 are (0,0,0,0,19), giving 95=5×19. For 341 they first fail at k=11 with remainder 31. The new `selection_failure` computes (p,n/p) from the exact least-factor tree without creating any binomial integers. It is a shortcut for reconstructing the selection diagnostic, **not** an independent faster prime detector, because the tree already supplies the factor. Exact selection rows independently checked for every n=2..10,000: 8,770 composite matches, 1,229 prime matches, no errors.

## 5. संवर्ग–अन्तर — fewer root extractions

The original source operation, आर्यभटीयम् 2.24, recovers two factors from product and difference:

> द्विकृतिगुणात् संवर्गाद् द्व्यन्तरवर्गेण संयुतान्मूलम् ।
> अन्तरयुक्तं हीनं तद्गुणकारद्वयं दलितम् ॥

The derived odd-number search uses `n=a²−b²`. For n≡1 mod4 a must be odd and b even, for n≡3 mod4 a even and b odd. Step a by two; update residual by `4a+4`. Reject nonsquare residues modulo 64,63,65 before extracting any root. These filters are derived necessary conditions only, never a prime criterion. Search exactly the same span of consecutive a values as before. Reject the trivial pair 1,n. A bounded miss is inconclusive. The native square-root extraction is called only on survivors. Validate against the previous mod64-only scan with independent integer-root operations.

| Span | Odd composites ≤100,000 | Factors found | Previous root checks | New root checks |
|---|---:|---:|---:|---:|
| 8 positions | 40,408 | 7,213 | 56,854 | 8,582 |
| 64 positions | 40,408 | 15,624 | 354,185 | 35,213 |

Same factors returned for every comparison, 90.1% fewer root extractions for span 64. This is an operation-count result, not a measured isolated wall-clock improvement; the filter operations also cost time. On the close-factor example 1,000,036,000,099=1,000,003×1,000,033, a=1,000,018, b=15 gives a hit in one candidate. Widely separated factors can escape even a large bounded interval.

## 6. चक्रवाल — inspect the journey, not only the final unit solution

In any cyclic state `x²−ny²=k`, a nonunit proper mutual divisor of n and either x or |k| is valid factor evidence. The prior method inspected only final `x²−ny²=1`, testing gcd(n,x−1) and gcd(n,x+1). The new audit retains both. Example n=85: the initial state is x=10,y=1,k=15, so gcd(85,10)=5; 85=5×17. The completed cycle reaches x=378,y=41,k=−1 and self-composes to x=285769,y=30996,k=1. This final x gives only trivial gcds. Indeed, composing a negative-one solution with itself gives `X=x²+ny²=2ny²−1`, hence X≡−1 mod n; for odd n the two final gcds are 1 and n. That explains an entire class of final-state failures. This is an algebraic consequence of भावना, not a historically stated factorization rule.

Actual bounded test: all odd nonsquares 3..10,000. 3,722 composite inputs; 3,033 final-state hits, 3,188 intermediate-state hits, 3,330 union hits (297 new hits over final-only), 392 inconclusive including five solver failures. 1,228 prime inputs, 49 solver failures; no prime misclassified or improper factor accepted. 315 composite cases reached negative-one composition; all had trivial final factors as proved, and 131 gave intermediate factors. The largest completed final x was 481 bits. The existing solver is run to completion first: this audit does NOT yet implement actual early stopping, recover partial states on exceptions, or prove a speed benefit. Cyclic growth and failures preclude replacing the exact product-tree method with this technique.

## 7. Reproduction and next decision

From the repository root, `python -m unittest discover -s tests -v`; `PYTHONPATH=. python tools/benchmark_prime_constructions.py --large 10000000`; `PYTHONPATH=. python tools/benchmark_prime_tree_controls.py`. The prior all-cycle experiment is preserved separately; its original relative repository references refer to Cycle 09. All 138 integrated unit methods passed (132 existing + 6 new). The current exact bounded engine should be the prime-free product tree, with optional least-factor and full-factorization queries. The next research question is whether to replace the complete prepared candidate row with a sublinear or more compact product construction. Near-square and cyclic procedures are optional factor-discovery attempts, not independent prime proofs. No fundamental new prime-generation formula or universal performance advantage has been established.
