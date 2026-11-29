# संख्या–गुणकार अनुसन्धानम् — all-cycle formula review

Scope: available Siddhanta Ganita v1 Cycle 09 archive, reopened and inspected. This review is a new derived number-theory experiment, not a new independent Sanskrit collation, historical prime algorithm, or historical ledger promotion. Source locators refer to documents within the Cycle 09 repository; source Sanskrit readings and existing textual qualifications are retained there. No external modern mathematical interpretation is used to define the Sanskrit procedures.

## Review of mathematical families

- Cycles 01–02: fraction operations, mutual division, inverse operations and shadow geometry. Exact arithmetic supports the kernels; shadow constructions do not furnish a direct integer test.
- Cycle 03: वर्गकर्म and स्थिरकुट्टक — square constraints, factor recovery, offset reduction and cancellation. The three square-pair constructions (60–63) do not enumerate all factors or primes.
- Cycle 04: combined remainder equations and अङ्कपाश. The LIL-261 successive-product operation is useful as a prime-independent common-product test. Digit arrangements and bounded digit sums are not primality criteria.
- Cycle 05: direct/inverse/compound proportions and geometry. The documented rational operations support computation but do not supply a new prime discriminator.
- Cycle 06: gem/metal mixtures, quadrilateral and circle constructions. No direct prime criterion identified. Product relationships with stated geometric assumptions must not be used as arbitrary integer factor equations.
- Cycle 07: LIL-112–116 selection counts, exact cumulative sums, progression and geometry. The selection recurrence has a separate exact divisibility test (below).
- Cycle 08: inverse progression, गुण–वर्ग, metrical classification, right triangles and solid volume. Modular repeated squaring is already tested in Cycle 09. Inverse progression can organize candidate bounds but does not distinguish primes.
- Cycle 09: exact common-product test and prefix factor recovery, residue test, exact wheel fallback. Preserve those implementations unchanged.
- Earlier आर्यभटीयम् 2.24, ब्रह्मस्फुटसिद्धान्तः 18.36, बीजगणितम् 70–75: product/difference recovery, सङ्क्रमण, वर्गप्रकृति, भावना, चक्रवाल offer further factor constructions.

## 1. अङ्कपाश + वर्गमूल + अपवर्तन

Source: `research/COMBINATORICS.md`, `shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md` LIL-261; `research/ROOT_EXTRACTION.md` AB 2.4; `research/KUTTAKA.md`, LIL-243. The text supplies consecutive products, root extraction and mutual division separately. The combined test is a derived theorem.

For n≥2 put k=floor√n. Every composite n has a prime divisor p≤k; every prime n is coprime to every number 1..k. Consequently gcd(n,1×2×...×k)=1 iff n is prime. The empty product at k=1 is one. We need not pre-identify primes. We may retain just 2,3,5 (when ≤k) and the integers j≤k greater than one coprime to 30. Every prime ≤k still occurs, and no retained factor exceeds k. This is the reduced product profile, not a Sanskrit prime list or a direct textual prime test. The same prefix search from Cycle 09 finds a proper divisor if the gcd is n. In fact, at the first nonunit prefix, the newly included factor must be prime: if composite its prime factors would already have occurred. The fast proper-gcd branch may return a composite proper divisor. Neither mode gives a full factorization in one operation.

Actual one-pass comparison, Python 3.13.5, same exact mutual division, same advancing root bound, same validation counters, prepared tables (setup timed separately). Independent sieve is validation only. All 999,999 integers classified correctly by all three methods; each factor recovery mode returned a valid proper divisor for every one of 921,501 composites. 78,498 primes. Rounded seconds:

| Prepared product | Classification | Proper-factor recovery | Setup | Final product bits |
|---|---:|---:|---:|---:|
| Primes only | 0.651 | 1.036 | 0.000792 | 1380 |
| All integers | 1.273 | 2.216 | 0.000281 | 8530 |
| Reduced product | 0.710 | 1.149 | 0.000156 | 2272 |

The reduced product removes the requirement for a generated prime list, but still requires a prepared candidate product to a known bound. No speed improvement over the prime-product baseline established. Timing includes validation and is one pass per method, not a repeated timing distribution. The unique integer payload byte sum excludes Python objects/references and is not total memory use. A 1-crore and standalone query benchmark should test block products and memory before extending this conclusion.

## 2. छन्दश्चिति — selection-count criterion

Source: LIL-112–116 in `shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md`. The selection row recurrence C(n,0)=1, C(n,k)=C(n,k−1)(n−k+1)/k is established there. GSS 218 corroborates the working operation but its OCR is provisional; not needed for this derived test.

For prime n, every C(n,k) with 1≤k≤floor√n is divisible by n. If n is composite with smallest prime divisor p, gcd(n,k)=1 for 1≤k<p. Since k C(n,k)=n C(n−1,k−1), n divides C(n,k) for each such k. At k=p, C(n−1,p−1) is congruent to (-1)^(p−1)=1 modulo p, because the denominator (p−1)! is coprime to p. Hence C(n,p)=(n/p)C(n−1,p−1) is not divisible by n. The first failed divisibility check therefore gives the smallest prime factor p. For prime n no failure occurs through the square bound. This is an exact derived criterion with no prepared prime list, not a historically stated primality test. It can require big coefficients and many operations. Test: all 9,999 inputs from 2–10,000; 1,229 primes, 8,770 composites, no errors, first failure verified as smallest prime factor for every composite (by identity and independent reference checks). 127,526 coefficient checks. Examples: n=9, k=3, remainder 3; n=341, k=11, remainder 31; n=2047, k=23, remainder 89. No claim of performance advantage.

## 3. संवर्ग–अन्तर, square factor construction

Source: `research/GENERAL_MATHEMATICS.md` AB 2.24:

> द्विकृतिगुणात् संवर्गाद् द्व्यन्तरवर्गेण संयुतान्मूलम् ।
> अन्तरयुक्तं हीनं तद्गुणकारद्वयं दलितम् ॥

Native relation: if P=uv and D=v−u, t²=4P+D² and factors (t±D)/2. Derived odd-integer search: use a=(u+v)/2 and b=(v−u)/2, so a²−n=b², and factors a±b. Start a=ceil√n. The incremental residual changes by 2a+1. Test perfect-square remainder; skip residuals whose remainder modulo 64 is not among squares (derived filter). No primality proof follows from a bounded failed search. The trivial pair 1,n is not a proper factor. Even n is handled separately. For 341, a=19,20,21 gives residuals 20,59,100; third candidate succeeds with a single exact residual root extraction after filtering. For 1,000,036,000,099, a=1,000,018 and residual 225 give 1,000,003×1,000,033 on the first candidate. For 3×1,000,003, no factor found in the first 1000 candidates. The eight-candidate cap found factors in 7,213 of 40,408 odd composites ≤100,000; 33,195 remained inconclusive. Useful close-factor prefilter, not a universal improvement.

## 4. वर्गप्रकृति + चक्रवाल + अपवर्तन

Source: `research/CHAKRAVALA.md`, बीजगणितम् witness-local 70–75. Existing cycle solution gives x²−Ny²=1 when successful. Since N divides (x−1)(x+1), take mutual divisors gcd(N,x−1), gcd(N,x+1). If either is strictly between 1 and N it provides a factor; if x≡±1 modulo N the result is trivial and gives no conclusion. For N=21, x=55,y=12, 55²−21×12²=1; gcd(21,54)=3 and gcd(21,56)=7. Exploratory bounded run (100 iteration limit) over odd nonsquare numbers through 2000: 676 composites; 549 yielded proper factors; 127 trivial; no composite solver failures; 302 prime inputs checked, no improper prime rejection. Squares excluded deliberately (ordinary root test already handles them); not evidence of universal termination or performance for large N. The source solution x,y can be very large. A separate large-number scalability study is necessary. This extension must not be represented as a prime-testing rule stated by भास्कराचार्य.

## Priorities

1. Reduced candidate product / block product — exact, no prime-list generation, near previous bulk timing. Test larger bounds, memory and standalone input cost.
2. Near-square search as a bounded factor prefilter — excellent on close factors, not general; measure hybrid overhead and hit rates.
3. वर्गप्रकृति/भावना — explore nontrivial unit roots, state growth and trivial cases; no exact primality conclusion from failures.
4. Selection row — independent exact criterion, not yet performance-competitive; examine reducing large coefficients without changing integer division.

Source-first policy unchanged. The nine available research cycles were executed; not all 5,440 historical manuscript/linguistic gates have been closed. This is a review with reproducible experimental code, not an integrated Cycle 10 release. Raw outputs are in `formula_review_results.json`; the runner expects the actual Cycle 09 repository on PYTHONPATH. All new experiments are derived combinations of native operations, not claims of mathematical novelty or textual authorship. No schedules or GitHub settings changed.
