# वर्गप्रकृति एवं चक्रवाल — cyclic procedures

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

![Technical diagram](../assets/images/chakravala-61.svg)

<a id="advanced-bij-vargaprakriti-70"></a>
### बीजगणितम् — vargaprakriti 70 — Define वर्गप्रकृति

**मूलपाठः** (as retrieved; witness-local numbering)

> इष्टम् ह्रस्वम् तस्य वर्गस् प्रकृत्या क्षुण्णस् युक्तस् वर्जितस् वा सस् येन ।
> मूलम् दद्यात् क्षेपकम् तम् धन-ऋणम् मूलम् तद् च ज्येष्ठ-मूलम् वदन्ति ॥

**पदविभाग / पदार्थ (selected):** ह्रस्व — lesser root; प्रकृति — multiplier; क्षेपक — signed offset; ज्येष्ठमूल — greater root.

**अनुवादः — working translation:** Choose a lesser root. The quantity added to or subtracted from its square multiplied by the प्रकृति to give a square is called the positive or negative offset, and its root the greater root.

**भावार्थः / प्रक्रियार्थः:** This defines the state rather than solving it. A valid state includes all three quantities and preserves its exact equality.

**गणितसूत्रम् / derived notation:** x²−D y²=k, with x ज्येष्ठ, y ह्रस्व.

**उदाहरणम्:** D=61, y=1, x=8 gives k=3.

**Implementation:** src/chakravala.py: State

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented witness, numbering 70; other editions use different numbering. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-bij-vargaprakriti-71"></a>
### बीजगणितम् — vargaprakriti 71 — भावना — composition

**मूलपाठः** (as retrieved; witness-local numbering)

> ह्रस्व-ज्येष्ठ-क्षेपकान् न्यस्य तेषाम् तान् अन्यान् वा अधस् निवेश्य क्रमेण ।
> साध्यानि एभ्यस् भावनाभिस् बहूनि मूलानि एषाम् भावना प्रोच्यते अतस् ॥
> वज्र-अभ्यासौ ज्येष्ठ-लघ्वोस् तद्-ऐक्यम् ह्रस्वम् लघ्वोस् आहतिस् च प्रकृत्या ।
> क्षुण्णा ज्येष्ठ-अभ्यास-युज् ज्येष्ठ-मूलम् तत्र अभ्यासस् क्षेपयोस् क्षेपकस् स्यात् ॥
> ह्रस्वम् वज्र-अभ्यासयोस् अन्तरम् वा लघ्वोस् घातस् यस् प्रकृत्या विनिघ्नस् ।
> घातस् यस् च ज्येष्ठयोस् तद्-वियोगस् ज्येष्ठम् क्षेपस् अत्र अपि च क्षेप-घातस् ॥

**पदविभाग / पदार्थ (selected):** भावना — composition; वज्राभ्यास — cross products; लघु — lesser; आहतिः — product; क्षेपघात — product of offsets.

**अनुवादः — working translation:** Set down a lesser root, greater root and offset, and another such triple. Combine them by cross products to obtain a lesser root; add the product of greater roots to the nature-multiplied product of lesser roots for the greater root. The offsets multiply. The difference construction is also stated.

**भावार्थः / प्रक्रियार्थः:** Multiplying the two expressions x²−D y² cancels the mixed terms when expanded as the square difference of the newly formed pair. The sum construction is implemented; the alternate difference is documented, not a separate function.

**गणितसूत्रम् / derived notation:** X=xu+D yv; Y=xv+yu; K=kl. Difference alternative: X=xu−Dyv, Y=xv−yu (signs may be adjusted).

**उदाहरणम्:** D=2, (1,1,−1) composed with itself → (3,2,1).

**Implementation:** src/chakravala.py: bhavana

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented witness, grouped 71 subparts. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-bij-vargaprakriti-75"></a>
### बीजगणितम् — vargaprakriti 75 — चक्रवाल — cyclic reduction

**मूलपाठः** (as retrieved; witness-local numbering)

> ह्रस्व-ज्येष्ठ-पद-क्षेपान् भाज्य-प्रक्षेप-भाजकान् ।
> कृत्वा कल्प्यस् गुणस् तत्र तथा प्रकृतितस् च्युते ॥
> गुण-वर्गे प्रकृति-ऊने अथ वा अल्पम् शेषकम् यथा ।
> तत् तु क्षेप-हृतम् क्षेपस् व्यस्तस् प्रकृतितस् च्युते ॥
> गुण-लब्धिस् पदम् ह्रस्वम् ततस् ज्येष्ठम् अतस् असकृत् ।
> त्यक्त्वा पूर्व-पद-क्षेपान् चक्र-वालम् इदम् जगुस् ॥
> चतुर्-द्वि-एक-युतौ एवम् अभिन्ने भवतस् पदे ।
> चतुर्-द्वि-क्षेप-मूलाभ्याम् रूप-क्षेप-अर्थ-भावना ॥

**पदविभाग / पदार्थ (selected):** भाज्य — dividend; प्रक्षेप — additive term; भाजक — divisor; अल्प शेष — small remainder; असकृत् — repeatedly; चक्रवाल — cyclic procedure.

**अनुवादः — working translation:** Make the lesser root, greater root and offset the dividend, additive term and divisor. Choose a multiplier for which the difference of its square and the nature is small. Divide that difference by the old offset with the prescribed sign. The quotient obtained in the multiplier procedure is the new lesser root; obtain the greater and repeat, discarding the old triple. Composition is prescribed for the indicated small offsets.

**भावार्थः / प्रक्रियार्थः:** The arithmetic reconstruction uses kuttaka to find admissible m. Choose the closest nonnegative candidates around the root of D in the allowed residue class. The next triple is integral and preserves the identity. The implemented termination is ±1; the textual ±2/±4 shortcuts are not yet separate implementations.

**गणितसूत्रम् / derived notation:** y′=(x+ym)/|k|; x′=(xm+Dy)/|k|; k′=(m²−D)/k.

**उदाहरणम्:** D=61: (8,1,3) with m=7 gives (39,5,−4). See full trace below.

**Implementation:** src/chakravala.py: chakravala

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented witness, grouped 75 subparts; tie choice and step bound are engineering decisions. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-bij-vargaprakriti-76"></a>
### बीजगणितम् — vargaprakriti 76 — Two source problems

**मूलपाठः** (as retrieved; witness-local numbering)

> का सप्तषष्टि-गुणिता कृतिस् एक-युता का च एकषष्टि-निहता च सखे स-रूपा ।
> स्यात् मूल-दा यदि कृति-प्रकृतिस् नितान्तम् त्वद्-चेतसि प्रवद तात तता-लता-वत् ॥

**पदविभाग / पदार्थ (selected):** सप्तषष्टि — 67; एकषष्टि — 61; एकयुता — plus one; मूलदा — yielding a root.

**अनुवादः — working translation:** What square multiplied by sixty-seven and increased by one yields a square, and similarly what square multiplied by sixty-one and increased by one? Speak if the square-nature procedure is understood.

**भावार्थः / प्रक्रियार्थः:** These are actual computational targets of the root text, not benchmarks chosen solely from modern literature. The answer is represented by its two roots and equality.

**गणितसूत्रम् / derived notation:** 67 y²+1=x²; 61 y²+1=x².

**उदाहरणम्:** 67: (48842,5967); 61: (1766319049,226153980).

**Implementation:** src/chakravala.py: chakravala

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented witness; first numerical clauses clear, final phrase provisional. No new eligible commentary or direct handwritten folio verified.


## Full native worked trace: प्रकृति 61

| Step | ज्येष्ठ x | ह्रस्व y | क्षेप k | Next multiplier m |
|---:|---:|---:|---:|---:|
| 0 | 8 | 1 | 3 | 7 |
| 1 | 39 | 5 | -4 | 9 |
| 2 | 164 | 21 | -5 | 6 |
| 3 | 453 | 58 | 5 | 9 |
| 4 | 1523 | 195 | 4 | 7 |
| 5 | 5639 | 722 | -3 | 8 |
| 6 | 29718 | 3805 | -1 | भावना |

The last offset is −1. Compose the state with itself: x=29718²+61×3805²=1766319049, y=2×29718×3805=226153980. Their square difference is exactly one. The direct source problem also uses 67; our result is (48842,5967).

**उपपत्ति:** Expanding (xm+Dy)²−D(x+ym)² gives (x²−Dy²)(m²−D). Dividing by k² establishes the new offset. This derivation justifies the code; it is not quoted as historical commentary. The tie choice, initialization at the first square above D and step cap are software policies.
