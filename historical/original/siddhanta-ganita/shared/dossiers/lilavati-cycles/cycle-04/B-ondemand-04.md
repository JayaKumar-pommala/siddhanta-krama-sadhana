# Worker B — संशलिष्टकुट्टक and अङ्कपाश (LIL-258–272)

**Status:** candidate evidence; 15 loci individually reviewed. Numbering/source: [Āpaṭe/Śarma continuous electronic index](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 1093–1159. Independent electronic comparison: [University of Hyderabad typed Sanskrit, latter part](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html), especially lines 2713–2826. [परमेश्वर Sanskrit commentary critical edition](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp.108–114, visually inspected (indices 117–123). Later commentary not used as authority; typed root text and numerical prose only. Sanskrit terms/incipits are working lexical identifications, not full diplomatic transcription. Full Sanskrit proofreading and direct manuscript evidence remain open.

<a id="lil-258"></a>
## LIL-258 — विकलावशेष and the remainder ladder
The text applies कुट्टक to reverse successive subdivisions: use the remainder as शुद्धि (subtracting offset), 60 as भाज्य, terrestrial days as हार; the quotient gives the unit at the current level and multiplier supplies the remainder for the next. Repeat with 60, 30, 12, then the supplied revolution parameter. It also describes related intercalary and lost-day applications. The mathematical core is the repeated equation f*x−r=M*q, without requiring a new planetary model. If f and M share a divisor, multiple residue representatives or no solution may occur; branch and range selection require additional evidence. New `remainder_unfold` is explicitly only a least-residue mathematical demonstration preserving periods, not a full inverse of historical astronomy. Commentary p.108 explains this chain and points to other examples rather than presenting them here. No dates or planetary constants introduced.

<a id="lil-259"></a>
## LIL-259 — संशलिष्टकुट्टक
**Terms:** एक हर — same divisor; गुणैक्य — sum of multipliers; अग्रैक्य — sum of remainders. Where two multipliers differ but divisor is common, use their sum as dividend and sum of remainders as offset (with subtraction sign for remainder equations). Given a*x≡r and b*x≡s modulo M, the derived combined equation is (a+b)x≡r+s. Summation follows directly from the Sanskrit instruction, but converse need not hold. The native combined solution is kept, then independently checked against the two original conditions. The filter is editorial validation, not asserted to be an extra Sanskrit rule. Commentary pp.108–109 discusses same divisor and same unknown; different divisors are referred to a different method, not introduced here. See [candidate filter diagram](assets/combined-remainders.svg).

<a id="lil-260"></a>
## LIL-260 — original example
Multipliers 5 and 10, divisor 63, remainders 7 and 14. Summed equation 15x−21=63y gives x=14, period 21. In one original modulus cycle candidates 14,35,56 have pairs of remainders (7,14),(49,35),(28,56). Only 14 satisfies both. Therefore all positive solutions x=14+63t with t≥0, and 14 is the text's example result. Distinction: the sum of raw remainders may exceed divisor; the exact summed offset is used, without silently changing the original values. Test `merged_remainder_candidates` exhaustively against direct enumeration for small positive integers.

<a id="lil-261"></a>
## LIL-261 — नियताङ्क and स्थान
Fixed distinct digits in n places: multiply 1 through n to obtain count C; multiply C by digit sum and divide by n; enter that contribution in every place to obtain the sum of all arrangements. In symbols, C=product(1..n), place contribution W=C*sum(digits)/n, total W*(1+10+...+10^(n−1)). Reasoning: each digit appears in each position equally often by exchanging positions; there is a successive product through (n−1) for each specified digit, namely (n−1)! (notation editorial). Native code already implements this using repeated products and exact rationals. Commentary p.109 gives same rule; p.110 explains entering the result into the unit, tens, hundreds positions.

<a id="lil-262"></a>
## LIL-262 — three original arrangement examples
2,8: count 2, sum 110 (28+82). 3,9,8: count 6, sum 4440. Digits 2 through 9: 8 places, count 40320, digit sum 44, contribution per place 221760, total 2463999975360. All were independently enumerated (40,320 in the largest example). Commentary p.110 and electronic prose report the third total. Existing code preserved.

<a id="lil-263"></a>
## LIL-263 — मूर्तिभेद
The problem counts arrangements of ten distinct emblems in ten hands, and four in four hands. Counts 1×…×10=3628800 and 1×2×3×4=24. Mathematical assumption: hands are distinguished, all emblems are distinct, each occurs once. This is not an enumeration of religious images in history. Commentary pp.110–111 supports the counts.

<a id="lil-264"></a>
## LIL-264 — तुल्याङ्क
For repeated equal digits, divide the prior distinct-label count by each equal group's arrangement count. For multiplicities m_i, C=n!/(product m_i!) in editorial notation. Relabelling identical digits creates duplicate representations, so each actual arrangement has exactly product m_i! labelled preimages. The total follows the same equal-position contribution rule. Commentary p.111 describes multiple separate repeated-digit groups and their product. Existing `fixed_digit_count` and `fixed_digit_sum` suffice.

<a id="lil-265"></a>
## LIL-265 — repeated-digit numerical examples
(2,2,1,1): 24/(2×2)=6, sum 9999. (4,8,5,5,5): 120/6=20; contribution 20×27/5=108; total 1199988. Both lists from the root-text prose have exactly the expected count and sum; verified independently by generating all permutations and removing duplicates in validation only. University typed root prose lines 2762–2769 supports these values. Commentary p.111 gives the multiplicity argument, with a printed numeral field that merits a separate visual check (see source report). No silent normalization of printed commentary.

<a id="lil-266"></a>
## LIL-266 — असमाङ्क
For a fixed number of places occupied by distinct digits chosen from the permitted inventory, multiply successively decreasing available counts. With n available and r places, C=n(n−1)…(n−r+1). Here the original next example excludes zero and uses nine digits. Commentary p.112 explains the decreasing choices. General inventory support in `arrangement_count` is an editorial generalization of the operation, not a new textual domain.

<a id="lil-267"></a>
## LIL-267 — स्थानषट्कस्थितैः
Six distinct nonzero digits: 9×8×7×6×5×4=60480. Root-text prose and University typed root text agree; compare commentary printed p.112, which appears to have an inconsistent numeral in parentheses (source report). All 60,480 ordered selections may be independently enumerated in validation; the native computation does not require generating them.

<a id="lil-268"></a>
## LIL-268 — नियते अङ्कयोगे
For a fixed sum S and k places, reduce S by one and set k−1 successive decreasing numbers; divide by 1,2,…,k−1 respectively and multiply. Thus C=product_{i=1..k−1}(S−i)/i. This counts positive digit arrangements only in the stated bound (next verse). Derived reasoning: represent S units as a row and choose k−1 separating gaps among S−1 to make k positive parts. This is an editorial combinatorial proof, not a claim of a historical separator illustration. If S<k there are no positive arrangements. Existing `positive_digit_sum_count` uses exact successive products. Commentary p.112 describes the product rule.

<a id="lil-269"></a>
## LIL-269 — नवान्वितस्थानक
The condition is S<k+9; the work is intentionally concise because mathematics has no end. Reason: when S≤k+8, even the largest possible positive part, S−(k−1), is ≤9. At S=k+9, parts of 10 become possible in the unrestricted count and must be excluded. This is a mathematical proof of the stated bound, not a claim that the text gives the proof in this notation. The code rejects values beyond the stated bound, rather than silently importing a different counting rule. See [digit-sum boundary diagram](assets/digit-sum-bound.svg). Printed p.113 provides an alternate reading in apparatus footnote 590; this is kept separately pending careful transcription.

<a id="lil-270"></a>
## LIL-270 — पञ्चस्थान, sum 13
k=5, S=13: (12×11×10×9)/(1×2×3×4)=495. Since 13<14, all five positive parts are single decimal digits. At sum 14 unrestricted count is 715; five invalid arrangements contain a 10 and four 1s, leaving 710. This last number is an editorial independent boundary test, not a new Līlāvatī rule. Complete enumeration of 1..9 digits for lengths one through five validates the existing textual procedure within its bound. Root-text numerical prose and University typed root text lines 2806–2816 give 495; the early commentary print p.113 appears to have a discrepant numeric annotation. See source audit.

<a id="lil-271"></a>
## LIL-271 — गर्वितगणक
The author remarks that these arrangement questions can trouble the boastful calculator even though no large multiplication, division, square or cube is asked for. It closes the counting section and supplies no independent new algorithm. Commentary p.113 explains that difficulty is not merely large numerical operations. Linguistic proofreading pending.

<a id="lil-272"></a>
## LIL-272 — ग्रन्थसमाप्ति
The concluding verse praises the increasing prosperity and happiness of those who have mastered the refined, complete procedures of Līlāvatī; the following colophon identifies the pāṭī chapter of Siddhāntaśiromaṇi. Commentary pp.113–114 preserves the concluding verse and a separate commentary colophon naming परमेश्वर. Root-text colophon and commentator colophon must remain distinct. No mathematical formula assigned. The end of the numbered sequence has now been reached in these manual Worker B ranges; this does NOT establish that all 136 loci in that worker's assignment or all their gates have been completed.
