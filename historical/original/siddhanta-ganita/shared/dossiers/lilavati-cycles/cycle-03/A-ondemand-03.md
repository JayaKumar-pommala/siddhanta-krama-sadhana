# Worker A — इष्टकर्म, संक्रमण, वर्गकर्म (LIL-051–063)

**Status:** evidence proposals for reconciliation, not a replacement master ledger. 13 loci reviewed; 51–54 are revisits of the opening audit with additional commentary evidence. 56–59 also overlap the earlier selected-procedure documentation. Novelty relative to COORD-012 cannot be certified. Continuous loci follow the [Āpaṭe/Śarma electronic index](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 236–284. The Sanskrit text is primary; selected Sanskrit terms below are working lexical notes, not a new critical transcription. परमेश्वर's early Sanskrit commentary in [Anil Narayanan N.'s 2017 critical edition](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp. 48–50, was visually inspected (PDF indices 57–59). Appendix III printed pp. 130–131 (indices 140–141) is printed apparatus, not a directly inspected manuscript. Mathematical symbols and proofs below are editorial derivations from the stated rules, not modern algorithms used to determine the Sanskrit reading.

<a id="lil-051"></a>

## LIL-051 — इष्टकर्म

**Key words / पदार्थ:** उद्देशक — stated problem; इष्ट — chosen quantity; क्षुण्ण — multiplied; हृत — divided; दृष्ट — observed result. **Working translation:** perform on a chosen quantity the prescribed multiplication, division and changes by portions; multiply the given result by that chosen quantity and divide by the obtained trial result. **Procedure:** take t, perform the prescribed chain F(t), then obtain x=tV/F(t). **Scope:** F must be proportional to its input and the trial result must be nonzero. Adding an independent constant generally destroys proportionality; a root or square term likewise need not preserve it. The early commentary p.48 explicitly excludes using this rule indiscriminately when the quantity involves a square/root addition or similar term. The printed appendix has local verse 34, with incipit spelling differing slightly from the electronic text. Do not normalize that spelling silently. Implementation: existing `src/lilavati_procedures.py::ishta_scale`, not a new solver.

<a id="lil-052"></a>

## LIL-052 — original trial example

**Terms:** पञ्चघ्न — fivefold; त्रिभाग — third; अर्ध — half; पाद — fourth. **Translation:** find the quantity which, multiplied by five, diminished by its third, divided by ten and increased by one-third, one-half and one-fourth of the original quantity, gives 68. Choose t=3: 15→10→1; add 1, 3/2 and 3/4, giving 17/4. Scale 3×68/(17/4)=48. The final multiplier is 17/12, so 48×17/12=68. Important distinction: the three final portions refer to the original quantity, not the intermediate 1. Commentary p.48 names the example; appendix local 35. Check in `tests/test_cycle03.py`.

<a id="lil-053"></a>

## LIL-053 — lotus allocation

**Terms:** त्र्यंश/पञ्चांश/षष्ठ — third, fifth, sixth; तुर्य — quarter; शेषपद्म — remaining lotuses. **Translation:** a person worships the three-eyed one, Hari and the Sun with one-third, one-fifth and one-sixth of his lotuses, Āryā with one-quarter, and the teacher's feet with the remaining six; determine the total. Remaining share = 1−(1/3+1/5+1/6+1/4)=1/20. Total=120. Shares 40,24,20,30,6 sum to 120. Commentary p.48 cites the example; printed appendix local 36. This is दृष्यजाति with portions of the original, not successive remainder.

<a id="lil-054"></a>

## LIL-054 — successive remainder

**Terms:** अवशेष — remaining quantity; शुल्क — toll; निष्क — monetary quantity. **Translation:** a pilgrim gives half at Prayāga, two ninths of the remainder at Kāśī, a fourth of what remains on the way, and six tenths of the remainder at Gayā; he returns with 63 निष्क. Find original wealth. Remaining fraction = (1/2)(7/9)(3/4)(4/10)=7/60, so 540. Intermediate 540→270→210→315/2→63. Earlier audit already detected erroneous inserted 3780. Commentary p.48 discusses successive portions, but the appendix on p.130 does not separately list this example; do not fabricate a D reading or infer manuscript absence. Existing `initial_from_remainder` and `ishta_scale` suffice.

<a id="lil-055"></a>

## LIL-055 — difference of portions

**Terms:** अलिकुल — group of bees; विश्लेष — difference; त्रिगुण — threefold. **Translation:** one fifth of the bees goes to a kadamba tree, one third to a śilīndhra; three times the difference goes to a kuṭaja; a single bee flies about. Find their number. Share used = 1/5+1/3+3(1/3−1/5)=14/15; one remaining bee implies total 15. Allocations 3,5,6,1. Commentary p.48 names this example, but its local numbering and the appendix differ; match by incipit. No independent new handwritten reading. Arithmetic checked with rational portions.

<a id="lil-056"></a>

## LIL-056 — संक्रमण

**Terms:** योग — sum; अन्तर — difference; अर्धित — halved; राशी — two quantities. **Translation:** halve the sum diminished and increased by the difference to obtain the two quantities. **Procedure:** smaller=(S−d)/2; larger=(S+d)/2. Require compatible sum and nonnegative difference for positive quantities; for integers S,d must have the same parity. Derived check: their sum is S and difference d. Commentary p.48 explains setting the sum twice, subtracting from one and adding to the other; appendix local 37. Existing algebra module or exact fractions implement the operation. The root text is a half-verse in the continuous numbering, not a complete standalone metre.

<a id="lil-057"></a>

## LIL-057 — example of संक्रमण

**Terms:** सैकशतम् — one hundred plus one; पञ्चविंशति — twenty-five. **Translation:** find two quantities whose sum is 101 and difference is 25. 63 and 38; sum 101, difference 25. Printed appendix local 38. Exact check included in test file.

<a id="lil-058"></a>

## LIL-058 — वर्गसंक्रमण

**Terms:** वर्गान्तर — difference of squares; राशिवियोग — difference of quantities. **Translation:** divide the difference of squares by the difference of the quantities to obtain their sum, and obtain the quantities as previously prescribed. **Reasoning:** (a²−b²)=(a−b)(a+b); d≠0 required; with d=0 the two given differences alone cannot determine a unique pair. Commentary p.49 connects the operation to the preceding संक्रमण; appendix local 39. Existing `square_difference_pair` is retained.

<a id="lil-059"></a>

## LIL-059 — numerical example

**Translation:** find the two quantities whose difference is eight and difference of squares is four hundred. Sum=400/8=50; larger 29, smaller 21. Check 841−441=400. Already covered as a selected example; this is a source-crosswalk and fresh numerical check, not necessarily a new child record.

<a id="lil-060"></a>

## LIL-060 — प्रथम वर्गकर्म construction

**Terms:** इष्टकृति — square of chosen value; अष्टगुणिता — multiplied by eight; व्येका — reduced by one; दलिता — halved. **Translation:** multiply the square of the chosen quantity by eight, subtract one, halve and divide by the chosen quantity to get one quantity; halve its square and add one to get the other. Set t positive with 8t²>1. a=(8t²−1)/(2t), b=1+a²/2. Both quantities positive and b>a. Then b²−a²−1=(a²/2)²; a²+b²−1=(a/2)²(a²+8). Since a=4t−1/(2t), a²+8=(4t+1/(2t))², so both expressions are squares of rational quantities. This proof is an editorial algebraic expansion of the native recipe, not a claim that the source contains the displayed symbolism. Commentary p.49 gives both construction procedures; appendix local 40 groups this with the next stanza. New `src/lilavati_square_constructions.py::square_pair_first`.

<a id="lil-061"></a>

## LIL-061 — second construction

**Terms:** रूप — one; द्विगुण — twice; कृतियुतिवियुती — sum and difference of squares. **Translation:** divide one by twice the chosen quantity, add the chosen quantity, and take one itself as the other quantity; their square sum and difference, each less one, become squares. Let a=1, b=t+1/(2t), t>0. a²+b²−1=b²; b²−a²−1=(t−1/(2t))². Commentary p.49 explains the reciprocal addition and unit second quantity. This is a distinct construction, not a general search algorithm.

<a id="lil-062"></a>

## LIL-062 — challenge and examples

**Translation:** state two quantities whose square sum and square difference diminished by one are root-giving; the poet emphasizes the difficulty even for those skilled in the sixfold algebraic treatment. Numeric prose gives first-method pairs (1,3/2), (7/2,57/8), (31/4,993/32), and second-method pairs (3/2,1), (9/4,1), (19/6,1), (11/6,1). All are reproduced exactly. For (1,3/2), sum-minus-one=9/4 and positive difference-minus-one=1/4, with roots 3/2 and 1/2. Commentary pp.49–50 explains the mathematical challenge; appendix local 41. The phrase about sixfold algebra is contextual; no exhaustive sixfold classification claimed here.

<a id="lil-063"></a>

## LIL-063 — third construction

**Terms:** वर्गवर्ग — fourth power; घन — cube; अष्टसंगुण — multiplied by eight; सैक — increased by one. **Translation:** multiply the chosen fourth power and cube by eight, add one to the first; the resulting quantities are obtained whether the chosen quantity is whole or fractional. Let b=8t⁴+1, a=8t³, t>0. b²±a²−1=(8t⁴±4t²)² (plus sign for sum, minus sign for difference). Positive b exceeds a because the difference of their squares is at least one. Original examples: t=1/2→(1,3/2), 1→(8,9), 2→(64,129), 3→(216,649). At t=1, 9²+8²−1=144 and 9²−8²−1=16. Commentary p.50 local 42 confirms this procedure; appendix local 42 instead starts the root-quantity rule corresponding to continuous LIL-065. Do not conflate the numbering. New `square_pair_third`.

## Validation and limitations

All three square construction APIs use Fraction arithmetic; 600 rational choices (30 numerators × 20 denominators) were tested for two methods throughout, and 535 for the first method on its declared positive domain. Thus 1,735 valid method/input combinations, each checked for both exact square conditions using the existing native rational-root operation. Eleven source-example pairs are checked. Neither prime generation nor exhaustive enumeration of all pairs is claimed. Existing 51–59 operations and examples are rechecked without replacing them. The text has not been newly fully transcribed or independently proofread. The commentary and apparatus crosswalk is provisional; no manuscript gate closes here.
