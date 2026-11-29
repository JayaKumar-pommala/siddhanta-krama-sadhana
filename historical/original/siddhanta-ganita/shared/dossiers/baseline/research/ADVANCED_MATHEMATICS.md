# Advanced mathematics — कुट्टक, चक्रवाल, करणी, अङ्कपाश and छन्दोगणित

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

## Topic navigation

- [कुट्टक — integer equations](KUTTAKA.md)
- [वर्गप्रकृति एवं चक्रवाल — cyclic procedures](CHAKRAVALA.md)
- [करणी — root quantities](KARANI.md)
- [अङ्कपाश — arrangements and selections](COMBINATORICS.md)
- [छन्दोगणित — prosodic mathematics](PROSODY_MATHEMATICS.md)
- [लीलावती — series and geometry](LILAVATI_ADDITIONAL_MATH.md)
- [गणितसारसङ्ग्रहः — new source leads](GANITASARASANGRAHA.md)

## Root-text evidence

<a id="advanced-lil-kuttaka-63"></a>
### लीलावती — kuttaka 63 — Common divisor and feasibility

**मूलपाठः** (as retrieved; witness-local numbering)

> भाज्यो हारः क्षेपकश्चापवर्त्त्यः केनाऽप्यादौ सम्भवे कुट्टकार्थम् ।
> येनच्छिन्नौ भाज्य हारौ न तेन क्षेपकश्चेद् दुष्टमुद्दिष्टमेव ॥६३॥

**पदविभाग / पदार्थ (selected):** भाज्य — dividend; हार — divisor; क्षेपक — added quantity; अपवर्त्य — reduce by a common divisor; दुष्ट — unsatisfiable specification.

**अनुवादः — working translation:** For कुट्टक, reduce the dividend, divisor and offset by a common factor if possible. If the offset is not divisible by the factor dividing the dividend and divisor, the proposed problem is defective.

**भावार्थः / प्रक्रियार्थः:** A shared divisor of both coefficients necessarily divides their difference or sum of multiples. This is a feasibility test before constructing a multiplier. Rejection is mathematical, not a failure of search.

**गणितसूत्रम् / derived notation:** a x + c = b y; if g divides both a,b but not c, no integer pair exists.

**उदाहरणम्:** 6x+5=9y is impossible because 3 does not divide 5.

**Implementation:** src/kuttaka.py: kuttaka

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Common divisor and feasibility](../assets/images/kuttaka-ladder.svg)


<a id="advanced-lil-kuttaka-64"></a>
### लीलावती — kuttaka 64 — Mutual division

**मूलपाठः** (as retrieved; witness-local numbering)

> परस्परं भाजितयोर्ययोर्यः शेषस्तयोः स्यादपवर्त्तनं सः ।
> तेनापवर्त्तेन विभाजितौ यौ तौ भाज्यहारौ दृढसंज्ञितौ स्तः ॥६४॥

**पदविभाग / पदार्थ (selected):** परस्परम् — mutually; शेष — remainder; अपवर्तन — common divisor; दृढ — reduced quantities.

**अनुवादः — working translation:** The remainder reached through mutual division of the two is their common divisor. Divided by it, dividend and divisor receive the designation दृढ.

**भावार्थः / प्रक्रियार्थः:** Repeat division using the previous divisor and remainder until the final nonzero remainder. The reduced pair has no shared factor other than unity. The text is read together with the following instruction.

**गणितसूत्रम् / derived notation:** (a,b) → (b, a mod b); A=a/g, B=b/g.

**उदाहरणम्:** 221,195 → 195,26 → 26,13 → 13,0; reduce to 17,15.

**Implementation:** src/kuttaka.py: mutual_divisor

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Mutual division](../assets/images/kuttaka-ladder.svg)


<a id="advanced-lil-kuttaka-65"></a>
### लीलावती — kuttaka 65 — Quotient ladder

**मूलपाठः** (as retrieved; witness-local numbering)

> मिथौ भजेत्तौ दृढ भाज्य हारौ यावद् विभाज्ये भवतीह रूपम् ।
> फलान्यधोऽधस्तदधो निवेश्यः क्षेपस्तथान्ते खमुपान्तिमेन ॥६५॥

**पदविभाग / पदार्थ (selected):** मिथः — mutually; रूपम् — one; फलानि — quotients; अधोऽधः — one below another; खम् — zero.

**अनुवादः — working translation:** Mutually divide the reduced dividend and divisor until unity is reached. Write the quotients one below another; beneath them set the offset, and finally zero, with the penultimate [entry used in the next operation].

**भावार्थः / प्रक्रियार्थः:** The quotient stack is a finite representation of the division history. Stop before the final division by unity in the implementation; verse 66 describes how to rebuild the quantities.

**गणितसूत्रम् / derived notation:** For A=17,B=15,C=5, stack is [1,7,5,0].

**उदाहरणम्:** 17=1×15+2; 15=7×2+1.

**Implementation:** src/kuttaka.py: kuttaka

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Quotient ladder](../assets/images/kuttaka-ladder.svg)


<a id="advanced-lil-kuttaka-66"></a>
### लीलावती — kuttaka 66 — Rebuild the pair

**मूलपाठः** (as retrieved; witness-local numbering)

> स्वोर्द्धे हतेऽन्त्येन युते तदन्त्यं त्यजेन्मुहुः स्यादिति राशियुग्मम् ।
> ऊर्ध्वो विभाज्येन दृढेन तष्टः फलं गुणः स्यादधरो हरेण ॥६६॥

**पदविभाग / पदार्थ (selected):** ऊर्ध्व — above; अन्त्य — last; राशियुग्म — pair of quantities; तष्ट — reduced remainder; गुण — multiplier.

**अनुवादः — working translation:** Multiply the upper entry by its relevant neighbor and add the last; discard the last, repeatedly, until a pair remains. Reduce the upper by the reduced dividend and the lower by the divisor to obtain quotient and multiplier.

**भावार्थः / प्रक्रियार्थः:** The ascending operation uses the same quotients in reverse order. The stack representation stores (upper,lower) and does not silently swap their mathematical roles.

**गणितसूत्रम् / derived notation:** (u,v) ← (q u+v,u).

**उदाहरणम्:** (5,0) → (35,5) → (40,35); reduce to quotient 6, multiplier 5.

**Implementation:** src/kuttaka.py: kuttaka

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Rebuild the pair](../assets/images/kuttaka-ladder.svg)


<a id="advanced-lil-kuttaka-67"></a>
### लीलावती — kuttaka 67 — Parity reversal

**मूलपाठः** (as retrieved; witness-local numbering)

> एवं तदैवात्र यदा समास्ताः स्युर्लब्धयश्चेद् विषमास्तदानीम् ।
> यथागतौ लब्धिगुणौ विशोध्यौ स्वतक्षणाच्छेषमितौ तु तौ स्तः ॥६७॥

**पदविभाग / पदार्थ (selected):** सम — even; विषम — odd; लब्धि — quotient; गुण — multiplier; विशोध्य — subtract.

**अनुवादः — working translation:** This holds directly when the number of quotients is even; if odd, subtract the obtained quotient and multiplier from their respective reducing quantities to obtain the required remainders.

**भावार्थः / प्रक्रियार्थः:** Parity controls the sign of the reconstructed offset. Software normalization uses the equivalent least nonnegative remainder and recomputes the exact quotient. It also supports signed offsets.

**गणितसूत्रम् / derived notation:** x ≡ v (even) or −v (odd) modulo B.

**उदाहरणम्:** 7x+1=3y: ladder [2], raw multiplier 1, reversed multiplier 2, quotient 5.

**Implementation:** src/kuttaka.py: kuttaka

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Parity reversal](../assets/images/kuttaka-ladder.svg)


<a id="advanced-bij-karani-34"></a>
### बीजगणितम् — karani 34 — Combination and separation of root quantities

**मूलपाठः** (as retrieved; witness-local numbering)

> योगम् करण्योस् महतीम् प्रकल्प्य घातस्य मूलम् द्वि-गुणम् लघुम् च ।
> योग-अन्तरे रूप-वत् एतयोस् ते वर्गेण वर्गम् गुणयेत् भजेत् च ॥
> लघ्व्या हृतायास् तु पदम् महत्या स-एकम् निर्-एकम् स्व-हतम् लघु-घ्नम् ।
> योग-अन्तरे स्तस् क्रमशस् तयोस् वा पृथक्-स्थितिस् स्यात् यदि न अस्ति मूलम् ॥

**पदविभाग / पदार्थ (selected):** करणी — root quantity; घात — product; मूल — root; द्विगुण — twice; पृथक् स्थिति — separate retention.

**अनुवादः — working translation:** Take the sum of the two radicands as the larger and twice the root of their product as the smaller; use their sum and difference. Multiply or divide the squares in the respective operations. Alternatively take the root of the larger divided by the smaller, add or subtract one, square and multiply by the smaller; if the root is unavailable, keep them separate.

**भावार्थः / प्रक्रियार्थः:** This witness expresses addition and subtraction at the radicand level. The executable rule combines only when the cross root is rational; otherwise two exact root terms are kept. The alternative ratio construction is recorded but not implemented as a separate API.

**गणितसूत्रम् / derived notation:** (√a ± √b)² = a+b ± 2√(ab); alternative b(√(a/b)±1)².

**उदाहरणम्:** √2+√8=√18; √8−√2=√2; √2+√3 stays separate.

**Implementation:** src/karani.py: add_roots, Karani.multiply, Karani.divide

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented Sanskrit witness, verse 34 grouped subparts; no automatic sandhi normalization. No new eligible commentary or direct handwritten folio verified.

![Combination and separation of root quantities](../assets/images/karani-construction.svg)


<a id="advanced-bij-karani-41"></a>
### बीजगणितम् — karani 41 — Inverse square of two root terms

**मूलपाठः** (as retrieved; witness-local numbering)

> वर्गे करण्यास् यदि वा करण्योस् तुल्यानि रूपाणि अथ वा बहूनाम् ।
> विशोधयेत् रूप-कृतेस् पदेन शेषस्य रूपाणि युत-ऊनितानि ॥
> पृथक् तद्-अर्धे करणी-द्वयम् स्यात् मूले अथ बह्वी करणी तयोस् या ।
> रूपाणि तानि एवम् अतस् अपि भूयस् शेषास् करण्यस् यदि सन्ति वर्गे ॥

**पदविभाग / पदार्थ (selected):** रूप — rational constant; रूपकृति — its square; शेष — remainder; युत/ऊन — increased/decreased; अर्ध — half.

**अनुवादः — working translation:** If a square contains root quantities and rational terms, subtract the relevant root-quantity contribution from the square of the rational term; increase and decrease the rational term by the root of the remainder and halve to obtain two root quantities. For more terms continue as prescribed.

**भावार्थः / प्रक्रियार्थः:** For a rational term S and one root cross term √T, the unknown radicands sum to S and have product T/4. The two-term API is deliberately restricted; the multi-root continuation of the verse remains a separate research gate.

**गणितसूत्रम् / derived notation:** u=(S+√(S²−T))/2; v=(S−√(S²−T))/2.

**उदाहरणम्:** S=10,T=96 → 8,2; √8+√2 squares to 10+√96.

**Implementation:** src/karani.py: root_of_binomial_square

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented witness, grouped 41 subparts; multi-root grammar and procedure need collation. No new eligible commentary or direct handwritten folio verified.

![Inverse square of two root terms](../assets/images/karani-construction.svg)


<a id="advanced-bij-karani-42"></a>
### बीजगणितम् — karani 42 — Negative cross term

**मूलपाठः** (as retrieved; witness-local numbering)

> ऋण-आत्मिका चेद् करणी कृतौ स्यात् धन-आत्मिकाम् ताम् परिकल्प्य साध्ये ।
> मूले करण्यौ अनयोस् अभीष्टा क्षय-आत्मिका एका सु-धिया अवगम्या ॥

**पदविभाग / पदार्थ (selected):** ऋणात्मिका — negative; धनात्मिका — positive; कल्प्य — treating as; क्षयात्मिका — negative root term.

**अनुवादः — working translation:** If the root term in the square is negative, treat it as positive in finding the two root quantities; understand that one of them is to be negative.

**भावार्थः / प्रक्रियार्थः:** The radicand pair is unchanged by the sign of the cross term. Choosing the smaller term negative yields the nonnegative square-root representative. This is a software convention, not an assertion that the verse chooses that representative.

**गणितसूत्रम् / derived notation:** (√u−√v)² = u+v−2√(uv).

**उदाहरणम्:** 10−√96 → √8−√2.

**Implementation:** src/karani.py: root_of_binomial_square

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/बीजगणितम्); Segmented Sanskrit witness. No new eligible commentary or direct handwritten folio verified.

![Negative cross term](../assets/images/karani-construction.svg)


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

![Define वर्गप्रकृति](../assets/images/chakravala-61.svg)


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

![भावना — composition](../assets/images/chakravala-61.svg)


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

![चक्रवाल — cyclic reduction](../assets/images/chakravala-61.svg)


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

![Two source problems](../assets/images/chakravala-61.svg)


<a id="advanced-lil-ankapasha-76"></a>
### लीलावती — ankapasha 76 — Fixed distinct digits and total

**मूलपाठः** (as retrieved; witness-local numbering)

> स्थानान्तमेकादिचयाङ्कघातः संख्याविभेदा नियतैः स्युरङ्कैः ।
> भक्तोऽङ्कमित्याऽङ्कसमासनिघ्नः स्थानेषु युक्तो मितिसंयुतिः स्यात् ॥७६॥

**पदविभाग / पदार्थ (selected):** स्थानान्त — up to number of places; एकादिचय — succession from one; घात — product; अङ्कसमास — sum of digits.

**अनुवादः — working translation:** The product of successive integers beginning with one up to the number of places gives the numerical arrangements of fixed distinct digits. Divided by the number of digits and multiplied by their sum, the result placed in all places gives the sum of arrangements.

**भावार्थः / प्रक्रियार्थः:** Each digit occurs equally often at every place. Count arrangements and multiply the aggregate digit occupancy by the positional values. Leading zero is excluded in this executable profile.

**गणितसूत्रम् / derived notation:** N=1×2×…×n; sum=(N/n)(sum of digits)(1+10+…+10^(n−1)).

**उदाहरणम्:** 3,9,8: six arrangements; total 4440.

**Implementation:** src/combinatorics.py: fixed_digit_count, fixed_digit_sum

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic लीलावती ३ numbering 76; UoH typed edition gives 261. No new eligible commentary or direct handwritten folio verified.

![Fixed distinct digits and total](../assets/images/ankapasha.svg)


<a id="advanced-lil-ankapasha-77"></a>
### लीलावती — ankapasha 77 — Repeated digits

**मूलपाठः** (as retrieved; witness-local numbering)

> यावत् स्थानेषु तुल्याऽङ्कास्तद्भेदैस्तु पृथक् कृतैः ।
> प्राग्भेदा विहृता भेदास्तत् संख्यैक्यं च पूर्व्ववत् ॥७७॥

**पदविभाग / पदार्थ (selected):** तुल्याङ्क — equal digits; प्राग्भेद — earlier count; विहृत — divided; संख्यैक्य — sum.

**अनुवादः — working translation:** For each group of equal digits divide the earlier arrangement count by its separately computed number of arrangements; their total value is computed as before.

**भावार्थः / प्रक्रियार्थः:** Swapping equal symbols does not generate a different row. Divide once per multiplicity group; counting and place occupancy remain separate.

**गणितसूत्रम् / derived notation:** N=n!/(m1! m2! …), factorial notation here shorthand for successive product.

**उदाहरणम्:** 1,1,2,2 → six distinct numbers, total 9999.

**Implementation:** src/combinatorics.py: fixed_digit_count, fixed_digit_sum

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic witness 77; UoH typed edition 264. No new eligible commentary or direct handwritten folio verified.

![Repeated digits](../assets/images/ankapasha.svg)


<a id="advanced-lil-ankapasha-unnumbered-before-78"></a>
### लीलावती — ankapasha unnumbered-before-78 — Different digits chosen from an inventory

**मूलपाठः** (as retrieved; witness-local numbering)

> स्थानान्तमेकापचितान्तिमाङ्क-घातोऽसमाङ्कैश्च मितिप्रभेदाः ।

**पदविभाग / पदार्थ (selected):** एकापचित — decreasing by one; अन्तिमाङ्क — last/upper digit; असमाङ्क — unequal digits; घात — product.

**अनुवादः — working translation:** The product beginning at the largest allowed digit and decreasing by one up to the number of places gives the arrangements of distinct digits.

**भावार्थः / प्रक्रियार्थः:** For each successive place one option is removed. This counts ordered arrangements, not unordered choices. The example specifies six places excluding zero.

**गणितसूत्रम् / derived notation:** P(n,r)=n(n−1)…(n−r+1).

**उदाहरणम्:** 9×8×7×6×5×4=60480.

**Implementation:** src/combinatorics.py: arrangement_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Unnumbered half-verse in electronic witness; UoH typed edition 266. No new eligible commentary or direct handwritten folio verified.

![Different digits chosen from an inventory](../assets/images/ankapasha.svg)


<a id="advanced-lil-ankapasha-78"></a>
### लीलावती — ankapasha 78 — Fixed digit sum

**मूलपाठः** (as retrieved; witness-local numbering)

> निरेकमङ्कैक्यमिदं निरेकस्थानान्तमेकापचितं विभक्तम् ।
> रूपादिभिस्तन्निहतेः समाः स्युः संख्याविभेदाः नियतेऽङ्कयोगे ॥७८॥

**पदविभाग / पदार्थ (selected):** निरेक — less one; अङ्कैक्य — digit total; स्थान — places; रूपादि — integers starting one.

**अनुवादः — working translation:** Decrease the digit sum by one, and write successive decreasing values up to one fewer than the places. Divide by successive integers beginning with one; the product gives the number of arrangements with prescribed digit sum.

**भावार्थः / प्रक्रियार्थः:** The positive digits split a total into ordered nonempty parts. There are total−1 internal gaps and places−1 cuts. The following verse states the bound ensuring the decimal digit cap is not exceeded.

**गणितसूत्रम् / derived notation:** C(total−1,places−1).

**उदाहरणम्:** Total 13, five places: 12×11×10×9/(1×2×3×4)=495.

**Implementation:** src/combinatorics.py: positive_digit_sum_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Fixed digit sum](../assets/images/ankapasha.svg)


<a id="advanced-lil-ankapasha-79"></a>
### लीलावती — ankapasha 79 — Validity bound

**मूलपाठः** (as retrieved; witness-local numbering)

> नवान्वितस्थानक-संख्यकाया ऊनेऽङ्कयोगे कथितं तु वेद्यम् ।
> संक्षिप्तमुक्तं पृथुताभयेन नान्तोऽस्ति यस्माद् गणितार्णवस्य ॥७९॥

**पदविभाग / पदार्थ (selected):** नवान्वित — augmented by nine; ऊन — less; अङ्कयोग — digit sum; गणितार्णव — ocean of mathematics.

**अनुवादः — working translation:** The stated rule is to be known when the digit sum is less than the number of places plus nine. It is stated briefly to avoid excessive length, for the ocean of mathematics has no end.

**भावार्थः / प्रक्रियार्थः:** If each digit is at least one, the largest possible single digit is total−places+1. The bound keeps it at most nine. Beyond the bound the simple rule counts inadmissible digits.

**गणितसूत्रम् / derived notation:** places≤total<places+9.

**उदाहरणम्:** For five places, 13 is admitted, 14 rejected by this profile.

**Implementation:** src/combinatorics.py: positive_digit_sum_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Validity bound](../assets/images/ankapasha.svg)


<a id="advanced-lil-shredhi-52"></a>
### लीलावती — shredhi 52 — Last, middle and accumulated wealth

**मूलपाठः** (as retrieved; witness-local numbering)

> व्येकपदघ्नचयो मुखयुक् स्यादन्त्यधनं मुखयुग् दलितं तत् ।
> मध्यधनं पदसंगुणितं तत् सर्व्वधनं गणितं च तदुक्तम् ॥५२॥

**पदविभाग / पदार्थ (selected):** व्येकपद — count minus one; चय — increment; मुख — initial; अन्त्य — last; मध्य — middle.

**अनुवादः — working translation:** The increment times one fewer than the terms, increased by the first, is the last amount. Add the first and halve to get the mean; multiply by the term count to obtain the total.

**भावार्थः / प्रक्रियार्थः:** Symmetric terms pair to the same sum. The inverse rules can recover first or increment from an exact sum.

**गणितसूत्रम् / derived notation:** last=a+(n−1)d; S=n(a+last)/2.

**उदाहरणम्:** a=7,d=5,n=8 → last 42, mean 49/2, total 196.

**Implementation:** src/series.py (prior); src/lilavati_math.py: progression_first

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-shredhi-53"></a>
### लीलावती — shredhi 53 — Inverse increment and adjacent initial-term rule

**मूलपाठः** (as retrieved; witness-local numbering)

> गच्छहृतं धनमादिविहीनं व्येकपदार्द्धहृतं च चयः स्यात् ॥५३॥

**पदविभाग / पदार्थ (selected):** गच्छ — number of terms; धन — accumulated wealth; आदि — first; व्येकपदार्ध — half of one less than the count.

**अनुवादः — working translation:** Divide the accumulated amount by the term count, subtract the initial amount and divide by half of one less than the count to obtain the increment.

**भावार्थः / प्रक्रियार्थः:** This is inverse arithmetic of the preceding progression rule. The adjacent unnumbered initial-term rule is separately reflected in the API by rearrangement. A one-term sequence cannot identify its increment.

**गणितसूत्रम् / derived notation:** d=2(S/n−a)/(n−1); derived inverse a=S/n−(n−1)d/2.

**उदाहरणम्:** S=105,n=7,a=6 → d=3.

**Implementation:** src/lilavati_math.py: progression_first, progression_increment

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-shredhi-55"></a>
### लीलावती — shredhi 55 — Geometric progression and power ladder

**मूलपाठः** (as retrieved; witness-local numbering)

> विषमे गच्छे व्येके गुणकः स्थाप्यः समेऽर्धिते वर्गः ।
> गच्छक्षयान्तमन्त्याद् व्यस्तं गुणवर्गजं फलं यत् तत् ॥५५॥
> व्येकं व्येकगुणोद्धृतमादिगुणं स्याद् गुणोत्तरे गणितम् ।

**पदविभाग / पदार्थ (selected):** विषम — odd; सम — even; अर्धित — halved; वर्ग — square; व्यस्त — reverse order; गुणोत्तर — multiplicative progression.

**अनुवादः — working translation:** When the count is odd, subtract one and record the multiplier; when even, halve it and record a square. Continue until the count is exhausted and perform the operations in reverse. Subtract one from the resulting power, divide by the ratio less one, and multiply by the first term.

**भावार्थः / प्रक्रियार्थः:** The operation record enables power evaluation with integer steps. The sum follows from the difference of two shifted rows; ratio one is handled by a derived constant-row branch.

**गणितसूत्रम् / derived notation:** S=a(r^n−1)/(r−1); record multiply on odd, square on even, replay in reverse.

**उदाहरणम्:** a=2,r=3,n=7 → 2186.

**Implementation:** src/lilavati_math.py: geometric_power, geometric_sum

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Verse 55 plus immediately following unnumbered half-verse in this edition. No new eligible commentary or direct handwritten folio verified.

![Geometric progression and power ladder](../assets/images/geometric-progression.svg)


<a id="advanced-lil-kshetra-39"></a>
### लीलावती — kshetra 39 — Two circumference profiles

**मूलपाठः** (as retrieved; witness-local numbering)

> व्यासे भनन्दाग्नि (३९२७) हते विभक्ते
> खबाण सूर्य्यैः (१२५०) परिधिस्तु सूक्ष्मः ।
> द्वाविंशतिघ्ने विहृतेऽथशैलैः (७)
> स्थूलोऽथवा स्याद्वयवहार-योग्यः ॥३९॥

**पदविभाग / पदार्थ (selected):** व्यास — diameter; भ/नन्द/अग्नि — encoded 3927; ख/बाण/सूर्य — encoded 1250; सूक्ष्म — fine; स्थूल — coarse.

**अनुवादः — working translation:** Multiply diameter by 3927 and divide by 1250 for the finer circumference; alternatively multiply by twenty-two and divide by seven for a coarse value suitable for practice.

**भावार्थः / प्रक्रियार्थः:** Both ratios are original source parameters. The explicit choice of profile is preserved; neither is silently replaced or called exact. Parenthetic numbers are electronic annotations.

**गणितसूत्रम् / derived notation:** C=d×3927/1250 or d×22/7.

**उदाहरणम्:** d=7: coarse circumference 22; fine circumference 27489/1250.

**Implementation:** src/lilavati_math.py: circle_measures

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Two circumference profiles](../assets/images/globe-measures.svg)


<a id="advanced-lil-kshetra-40"></a>
### लीलावती — kshetra 40 — Plane, surface and globe measures

**मूलपाठः** (as retrieved; witness-local numbering)

> वृत्तक्षेत्रे परिधिगुणित व्यासपादः फलं तत्
> क्षुण्णं वेदैरुपरिपरितः कन्दुकस्येव जालम् ।
> गोलस्यैवं तदपि च फलं पृष्ठजं व्यासनिघ्नं
> षड्भिर्भक्तं भवति नियतं गोलगर्भे घनाख्यम् ॥४०॥

**पदविभाग / पदार्थ (selected):** व्यासपाद — quarter diameter; वेद — four; पृष्ठज — surface measure; घन — solid measure.

**अनुवादः — working translation:** In a circle, multiply circumference by a quarter diameter for the area. Multiply that by four for the surrounding surface of a ball-like globe. Multiply this surface by the diameter and divide by six for the solid measure within.

**भावार्थः / प्रक्रियार्थः:** This is an explicit three-stage relationship between circumference, plane measure, surface and volume; the selected circumference profile controls all dependent quantities.

**गणितसूत्रम् / derived notation:** A=Cd/4; surface=4A; volume=surface×d/6.

**उदाहरणम्:** d=7 coarse: A=77/2; surface=154; solid=539/3.

**Implementation:** src/lilavati_math.py: circle_measures

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Plane, surface and globe measures](../assets/images/globe-measures.svg)


<a id="advanced-lil-kshetra-42"></a>
### लीलावती — kshetra 42 — Sagitta from diameter and full chord

**मूलपाठः** (as retrieved; witness-local numbering)

> ज्याव्यासयोगान्तरघातमूलं व्यासस्तदूनो दलितः शरः स्यात् ॥४२॥

**पदविभाग / पदार्थ (selected):** ज्या — full chord in this context; व्यास — diameter; योगान्तरघात — product of sum and difference; शर — sagitta.

**अनुवादः — working translation:** Take the root of the product of the sum and difference of chord and diameter. Subtract from the diameter and halve to obtain the sagitta.

**भावार्थः / प्रक्रियार्थः:** Here ज्या denotes the whole chord. That is distinct from the half-chord ordinates in the trigonometric table. The stated branch is the smaller sagitta.

**गणितसूत्रम् / derived notation:** s=(d−√((d+c)(d−c)))/2.

**उदाहरणम्:** d=10,c=6 → s=1.

**Implementation:** Documented inverse; full_chord and diameter_from_chord implemented.

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.

![Sagitta from diameter and full chord](../assets/images/globe-measures.svg)


<a id="advanced-lil-kshetra-43"></a>
### लीलावती — kshetra 43 — Full chord and diameter

**मूलपाठः** (as retrieved; witness-local numbering)

> व्यामाच्छरोनाच्छरसंगुणाच्च मूलं द्विनिघ्नं भवतीह जीवा ।
> जीवाऽर्द्धवर्गे शरभक्तयुक्ते व्यास प्रमाणं प्रवदन्ति वृत्ते ॥४३॥

**पदविभाग / पदार्थ (selected):** शर — sagitta; जीवा — chord; द्विनिघ्न — doubled; जीवाऽर्धवर्ग — square of half-chord.

**अनुवादः — working translation:** The root of the product of sagitta and diameter diminished by sagitta, doubled, is the chord. The square of half the chord divided by the sagitta and increased by it gives the diameter.

**भावार्थः / प्रक्रियार्थः:** The first line has an electronic reading व्यामात् rather than the expected diameter expression; it is retained. The inverse requires nonzero sagitta. Cross-check the numerical example and prior geometric relationship, without treating this as a critical correction.

**गणितसूत्रम् / derived notation:** c=2√(s(d−s)); d=c²/(4s)+s.

**उदाहरणम्:** d=10,s=1 → c=6; c=6,s=1 → d=10.

**Implementation:** src/lilavati_math.py: full_chord, diameter_from_chord

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic reading व्यामाच् preserved; proofreading pending. No new eligible commentary or direct handwritten folio verified.

![Full chord and diameter](../assets/images/globe-measures.svg)


<a id="advanced-lil-chiti-52"></a>
### लीलावती — chiti 52 — Solid measure and brick count

**मूलपाठः** (as retrieved; witness-local numbering)

> उच्छ्रयेण गुणितं चितेरपि क्षेत्रसम्भवफलं घनं भवेत् ।
> इष्टकाघनहृते घने चितेरिष्टिका परिमितिश्च लभ्यते ॥५२॥
> इष्टकोच्छ्रयह्रदुच्छ्रिति-श्चितेः स्युस्तराश्च दृषदां चितेरपि ।

**पदविभाग / पदार्थ (selected):** चिति — pile; क्षेत्रफल — base area; उच्छ्रय — height; घन — volume; इष्टका — brick; तर — layer.

**अनुवादः — working translation:** Multiply the base area by height to obtain the pile volume. Divide by the volume of a brick to obtain the brick count. The layer count is obtained from the corresponding heights.

**भावार्थः / प्रक्रियार्थः:** Uniform solid geometry assumes no voids or joints; an exact fractional count is retained if an input is not a whole number of bricks. Layer count is documented, not a separate API.

**गणितसूत्रम् / derived notation:** V=A h; count=V/v_brick; layers=h/h_brick.

**उदाहरणम्:** A=40,h=3,brick volume=1/8 → 960.

**Implementation:** src/lilavati_math.py: brick_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Verse 52 plus adjacent continuation; numbering is local to the second part. No new eligible commentary or direct handwritten folio verified.

![Solid measure and brick count](../assets/images/globe-measures.svg)


<a id="advanced-ping-8-2"></a>
### पिङ्गलछन्दःसूत्रम् — 8 2 — Prosodic counting sūtra

**मूलपाठः** (as retrieved; witness-local numbering)

> द्विकौ ग्लौ । ८.२ ।

**पदविभाग / पदार्थ (selected):** द्विकौ — twofold; ग्/ल् — गुरु/लघु signs.

**अनुवादः — working translation:** The two signs G and L are taken twofold.

**भावार्थः / प्रक्रियार्थः:** Read with 8.3–4 and the later explicit enumeration witness; this compressed instruction begins the expansion of patterns.

**गणितसूत्रम् / derived notation:** Operational row convention is established separately by VR 6.2–5.

**उदाहरणम्:** For three places the independent explicit profile has eight rows.

**Implementation:** src/prosody.py (VR profile, not independent Pingala reconstruction)

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/पिङ्गलछन्दःसूत्रम्/अष्टमोऽध्यायः); Compressed electronic sūtra; segmentation and translation provisional, early commentary verification pending. No new eligible commentary or direct handwritten folio verified.

![Prosodic counting sūtra](../assets/images/prosody-prastara.svg)


<a id="advanced-ping-8-3"></a>
### पिङ्गलछन्दःसूत्रम् — 8 3 — Prosodic counting sūtra

**मूलपाठः** (as retrieved; witness-local numbering)

> मिश्रौ च । ८.३ ।

**पदविभाग / पदार्थ (selected):** मिश्र — mixed; च — and.

**अनुवादः — working translation:** And the mixed pairs.

**भावार्थः / प्रक्रियार्थः:** The two homogeneous and two mixed pairs together exhaust the two-place patterns.

**गणितसूत्रम् / derived notation:** Operational row convention is established separately by VR 6.2–5.

**उदाहरणम्:** For three places the independent explicit profile has eight rows.

**Implementation:** src/prosody.py (VR profile, not independent Pingala reconstruction)

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/पिङ्गलछन्दःसूत्रम्/अष्टमोऽध्यायः); Compressed electronic sūtra; segmentation and translation provisional, early commentary verification pending. No new eligible commentary or direct handwritten folio verified.

![Prosodic counting sūtra](../assets/images/prosody-prastara.svg)


<a id="advanced-ping-8-4"></a>
### पिङ्गलछन्दःसूत्रम् — 8 4 — Prosodic counting sūtra

**मूलपाठः** (as retrieved; witness-local numbering)

> पृथग्लामिश्राः । ८.४ ।

**पदविभाग / पदार्थ (selected):** पृथक् — separately; mixed expression has uncertain segmentation.

**अनुवादः — working translation:** Separately [the L/mixed arrangements; compressed expression].

**भावार्थः / प्रक्रियार्थः:** The exact compound needs a verified commentary. It is not used alone to establish the row order.

**गणितसूत्रम् / derived notation:** Operational row convention is established separately by VR 6.2–5.

**उदाहरणम्:** For three places the independent explicit profile has eight rows.

**Implementation:** src/prosody.py (VR profile, not independent Pingala reconstruction)

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/पिङ्गलछन्दःसूत्रम्/अष्टमोऽध्यायः); Compressed electronic sūtra; segmentation and translation provisional, early commentary verification pending. No new eligible commentary or direct handwritten folio verified.

![Prosodic counting sūtra](../assets/images/prosody-prastara.svg)


<a id="advanced-ping-8-5"></a>
### पिङ्गलछन्दःसूत्रम् — 8 5 — Prosodic counting sūtra

**मूलपाठः** (as retrieved; witness-local numbering)

> वसवस्त्रिकाः । ८.५ ।

**पदविभाग / पदार्थ (selected):** वसवः — eight; त्रिक — three-place groups.

**अनुवादः — working translation:** The three-place groups are eight.

**भावार्थः / प्रक्रियार्थः:** Eight is a traditional numerical expression from the Vasus; the three-place count is reproduced by three successive doublings.

**गणितसूत्रम् / derived notation:** Operational row convention is established separately by VR 6.2–5.

**उदाहरणम्:** For three places the independent explicit profile has eight rows.

**Implementation:** src/prosody.py (VR profile, not independent Pingala reconstruction)

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/पिङ्गलछन्दःसूत्रम्/अष्टमोऽध्यायः); Compressed electronic sūtra; segmentation and translation provisional, early commentary verification pending. No new eligible commentary or direct handwritten folio verified.

![Prosodic counting sūtra](../assets/images/prosody-prastara.svg)


<a id="advanced-ping-8-6"></a>
### पिङ्गलछन्दःसूत्रम् — 8 6 — Prosodic counting sūtra

**मूलपाठः** (as retrieved; witness-local numbering)

> लर्धे । ८.६ ।

**पदविभाग / पदार्थ (selected):** ल् — light sign; अर्ध — half (working segmentation).

**अनुवादः — working translation:** L at halving [in the recovery procedure].

**भावार्थः / प्रक्रियार्थः:** Compare the explicit even-halving instruction in VR 6.4; the sūtra alone is compressed.

**गणितसूत्रम् / derived notation:** Operational row convention is established separately by VR 6.2–5.

**उदाहरणम्:** For three places the independent explicit profile has eight rows.

**Implementation:** src/prosody.py (VR profile, not independent Pingala reconstruction)

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/पिङ्गलछन्दःसूत्रम्/अष्टमोऽध्यायः); Compressed electronic sūtra; segmentation and translation provisional, early commentary verification pending. No new eligible commentary or direct handwritten folio verified.

![Prosodic counting sūtra](../assets/images/prosody-prastara.svg)


<a id="advanced-ping-8-7"></a>
### पिङ्गलछन्दःसूत्रम् — 8 7 — Prosodic counting sūtra

**मूलपाठः** (as retrieved; witness-local numbering)

> सैकेग् । ८.७ ।

**पदविभाग / पदार्थ (selected):** सैक — with one; ग् — heavy sign.

**अनुवादः — working translation:** G with addition of one [before halving].

**भावार्थः / प्रक्रियार्थः:** The later explicit recovery rule establishes the operational reading. No unverified commentary is adopted.

**गणितसूत्रम् / derived notation:** Operational row convention is established separately by VR 6.2–5.

**उदाहरणम्:** For three places the independent explicit profile has eight rows.

**Implementation:** src/prosody.py (VR profile, not independent Pingala reconstruction)

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/पिङ्गलछन्दःसूत्रम्/अष्टमोऽध्यायः); Compressed electronic sūtra; segmentation and translation provisional, early commentary verification pending. No new eligible commentary or direct handwritten folio verified.

![Prosodic counting sūtra](../assets/images/prosody-prastara.svg)


<a id="advanced-ping-8-8"></a>
### पिङ्गलछन्दःसूत्रम् — 8 8 — Prosodic counting sūtra

**मूलपाठः** (as retrieved; witness-local numbering)

> प्रतिलोमगुणं द्विर्लाद्यम् । ८.८ ।

**पदविभाग / पदार्थ (selected):** प्रतिलोम — reverse; गुण — multiplication; द्विः — twice; expression लाद्यम् provisional.

**अनुवादः — working translation:** Double in reverse order [with the prescribed L-related operation].

**भावार्थः / प्रक्रियार्थः:** Compare the explicit rank rule VR 6.5. A single opaque sūtra is insufficient to set a computational profile.

**गणितसूत्रम् / derived notation:** Operational row convention is established separately by VR 6.2–5.

**उदाहरणम्:** For three places the independent explicit profile has eight rows.

**Implementation:** src/prosody.py (VR profile, not independent Pingala reconstruction)

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/पिङ्गलछन्दःसूत्रम्/अष्टमोऽध्यायः); Compressed electronic sūtra; segmentation and translation provisional, early commentary verification pending. No new eligible commentary or direct handwritten folio verified.

![Prosodic counting sūtra](../assets/images/prosody-prastara.svg)


<a id="advanced-ping-8-9"></a>
### पिङ्गलछन्दःसूत्रम् — 8 9 — Prosodic counting sūtra

**मूलपाठः** (as retrieved; witness-local numbering)

> ततोग्येकं जह्यात् । ८.९ ।

**पदविभाग / पदार्थ (selected):** ततः — then; एकम् — one; जह्यात् — discard.

**अनुवादः — working translation:** Then discard one [compressed expression].

**भावार्थः / प्रक्रियार्थः:** Preserve the received electronic spelling. Exact relation to the row-number convention needs commentary verification.

**गणितसूत्रम् / derived notation:** Operational row convention is established separately by VR 6.2–5.

**उदाहरणम्:** For three places the independent explicit profile has eight rows.

**Implementation:** src/prosody.py (VR profile, not independent Pingala reconstruction)

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/पिङ्गलछन्दःसूत्रम्/अष्टमोऽध्यायः); Compressed electronic sūtra; segmentation and translation provisional, early commentary verification pending. No new eligible commentary or direct handwritten folio verified.

![Prosodic counting sūtra](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-1"></a>
### वृत्तरत्नाकरः — 6 1 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> प्रस्तारो नष्टमुद्दिष्टमेकद्वयादिलगक्रिया ।
> सङ्ख्यानमध्वयोगश्च षडेते प्रत्ययाः स्मृताः ॥

**पदविभाग / पदार्थ (selected):** प्रस्तार — enumeration; नष्ट — recovery; उद्दिष्ट — row identification; लगक्रिया — counts; सङ्ख्यान — total; अध्वयोग — span.

**अनुवादः — working translation:** Enumeration, recovery, identification, counting patterns with one, two and other L places, total count, and span are the six procedures.

**भावार्थः / प्रक्रियार्थः:** The verse provides the six-part organization, not their numerical operations.

**गणितसूत्रम् / derived notation:** Six procedures, detailed in verses 2–9.

**उदाहरणम्:** n=3 gives eight rows.

**Implementation:** src/prosody.py

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-2"></a>
### वृत्तरत्नाकरः — 6 2 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> पादे सर्वगुरावाद्याल्लघुं न्यस्य गुरोरधः ।
> यथोपरि तथा शेषं भूयः कुर्यादमुं विधिम् ॥

**पदविभाग / पदार्थ (selected):** सर्वगुरु — all heavy; आद्यात् — from the beginning; लघु — light; शेष — remaining.

**अनुवादः — working translation:** Start with an all-heavy quarter. Place a light below the first heavy; copy the remaining positions as above and repeat the procedure.

**भावार्थः / प्रक्रियार्थः:** The first position is the fast-changing position. The next verse tells how to refill the empty earlier positions.

**गणितसूत्रम् / derived notation:** Change first G to L, keep later places.

**उदाहरणम्:** GGG → LGG.

**Implementation:** src/prosody.py: prastara

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-3"></a>
### वृत्तरत्नाकरः — 6 3 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> ऊने दद्याद् गुरूनेव यावत्सर्वलघुर्भवेत् ।
> प्रस्तारोऽयं समाख्यातश्छन्दोविचितिवेदिभिः ॥

**पदविभाग / पदार्थ (selected):** ऊन — vacant; गुरु — heavy; सर्वलघु — all light.

**अनुवादः — working translation:** Fill the empty positions with heavy syllables until all become light. This is called enumeration by those who know the arrangement of metres.

**भावार्थः / प्रक्रियार्थः:** Restore places before the changed G to G. End at the all-L row; no repeat is emitted.

**गणितसूत्रम् / derived notation:** If prefix is L…L before a G, replace by G…G,L.

**उदाहरणम्:** LGG → GLG; final LLL.

**Implementation:** src/prosody.py: prastara

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-4"></a>
### वृत्तरत्नाकरः — 6 4 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> नष्टस्य यो भवेदङ्कस्तस्यार्धेऽर्धे समे च लः ॥
> विषमे चैकमाधाय स्यादर्धेऽर्धे गुरुभवेत् ॥

**पदविभाग / पदार्थ (selected):** नष्ट — lost; अङ्क — index; सम — even; विषम — odd; अर्ध — half.

**अनुवादः — working translation:** For the lost row number, at each halving put L when even; when odd add one and halve, and put G.

**भावार्थः / प्रक्रियार्थः:** One-based indexing is essential: even corresponds to L, odd to G; the updated row is used for the next place.

**गणितसूत्रम् / derived notation:** r even → L,r/2; r odd → G,(r+1)/2.

**उदाहरणम्:** row 6: 6→3 L, 3→2 G, 2→1 L; LGL.

**Implementation:** src/prosody.py: nashta

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-5"></a>
### वृत्तरत्नाकरः — 6 5 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> उद्दिष्टं द्विगुणानाद्यादुपर्यङ्कान्समालिखेत् ।
> लघुस्था ये च तत्राङ्कास्तैः सैकैर्मिश्रितैर्भवेत् ॥

**पदविभाग / पदार्थ (selected):** द्विगुण — doubled; लघुस्था — L positions; सैक — plus one.

**अनुवादः — working translation:** Write successive doubled numbers beginning at the first position; add the numbers standing over the light syllables and add one.

**भावार्थः / प्रक्रियार्थः:** Weights are 1,2,4,… in written order. Rank and recovery are inverses for a fixed length.

**गणितसूत्रम् / derived notation:** row=1+sum of weights of L.

**उदाहरणम्:** LGL → 1+1+4=6.

**Implementation:** src/prosody.py: uddishta

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-6"></a>
### वृत्तरत्नाकरः — 6 6 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> वर्णान्वृत्तभवान्सैकानौत्तराधर्यतः स्थितान् ।
> एकादिक्रमतश्चैतानुपर्युपरि निक्षिपेत् ॥

**पदविभाग / पदार्थ (selected):** वर्ण — positions; सैक — plus one; उत्तराधर्य — upper/lower arrangement.

**अनुवादः — working translation:** Arrange the numbers associated with the metrical positions, increased by one, above and below, and accumulate beginning with one.

**भावार्थः / प्रक्रियार्थः:** The row construction is read with verse 7. The implementation uses the derived adjacent-count accumulation, not a facsimile of the textual layout.

**गणितसूत्रम् / derived notation:** C(n,j)=C(n−1,j)+C(n−1,j−1) (derived).

**उदाहरणम्:** n=3 count row 1,3,3,1.

**Implementation:** src/prosody.py: lagakriya

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-7"></a>
### वृत्तरत्नाकरः — 6 7 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> उपान्त्यतो निवर्तेत त्यजन्नेकैकमूर्ध्वतः ।
> उपर्याद्याद् गुरोरेकमेकद्व्यादिलगक्रिया ॥

**पदविभाग / पदार्थ (selected):** उपान्त्य — penultimate; निवर्तेत — return; एकैक — one at a time; लगक्रिया — count by L/G.

**अनुवादः — working translation:** Return from the penultimate position, omitting one at a time above; the upper row gives the counts with one, two and other light syllables.

**भावार्थः / प्रक्रियार्थः:** Counts by number of L positions form a distribution over all patterns. The exact historical layout remains to be reconstructed from manuscript and commentary evidence.

**गणितसूत्रम् / derived notation:** Sum across all L-counts equals total patterns.

**उदाहरणम्:** n=4: 1,4,6,4,1.

**Implementation:** src/prosody.py: lagakriya

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-8"></a>
### वृत्तरत्नाकरः — 6 8 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> लगक्रियाङ्कसन्दोहे भवेत्सङ्ख्या विमिश्रिते ।
> उद्दिष्टाङ्कसमाहारः सैका वा जनयेदिमाम् ॥

**पदविभाग / पदार्थ (selected):** सन्दोह — aggregate; सङ्ख्या — total; समाहार — sum; सैका — plus one.

**अनुवादः — working translation:** The sum of the L-count numbers gives the total; alternatively the sum of the identification weights with one added gives it.

**भावार्थः / प्रक्रियार्थः:** Both counting routes agree: append G or L to each previous pattern, doubling the count, or add the positional weights plus one.

**गणितसूत्रम् / derived notation:** N=2^n, a shorthand for repeated doubling.

**उदाहरणम्:** n=3: 1+3+3+1=8; 1+2+4+1=8.

**Implementation:** src/prosody.py: pattern_count

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-vr-6-9"></a>
### वृत्तरत्नाकरः — 6 9 — Six prosodic procedures

**मूलपाठः** (as retrieved; witness-local numbering)

> सङ्ख्यैव द्विगुणैकोना सद्भिरध्वा प्रकीर्तितः ।
> वृत्तस्याङ्गुलिका व्याप्तिरधः कुर्यात्तथाङ्गुलिम् ॥

**पदविभाग / पदार्थ (selected):** द्विगुण — doubled; एकोन — less one; अध्वा — span; अङ्गुलि — finger breadth.

**अनुवादः — working translation:** Twice the count less one is called the span; the metrical row is given a finger breadth of extent and similarly below.

**भावार्थः / प्रक्रियार्थः:** The numeric span rule is distinct from physical layout. The software returns only the numerical count of row positions and intervening spaces.

**गणितसूत्रम् / derived notation:** span=2N−1.

**उदाहरणम्:** Eight rows → 15 units.

**Implementation:** src/prosody.py: adhvayoga

**Source and evidence:** [Sanskrit witness](https://sa.wikibooks.org/wiki/वृत्तरत्नाकर); Electronic root verse; only the root text is used, commentary provenance not asserted. No new eligible commentary or direct handwritten folio verified.

![Six prosodic procedures](../assets/images/prosody-prastara.svg)


<a id="advanced-gss-mishraka-218"></a>
### गणितसारसङ्ग्रहः — mishraka 218 — Unordered selections — provisional transcription

**मूलपाठः** (as retrieved; witness-local numbering)

> एकाद्योकोत्तरतः पदमूर्वधर्यतः क्रमोत्क्रमशः ।
> स्थाप्य प्रतिलोमनं प्रतिलोमग्नेन भाजितं सारम् ॥ २१८ ॥

**पदविभाग / पदार्थ (selected):** एकादि — beginning with one; क्रम/उत्क्रम — direct/reverse order; भाजित — divided. Corrupted compounds not silently repaired.

**अनुवादः — working translation:** Working procedural sense: arrange successive numbers in direct and reverse rows; divide the product from the reverse side by the corresponding product in the other row.

**भावार्थः / प्रक्रियार्थः:** The electronic reading is damaged. A second OCR transcription has पदमूर्ध्वाधर्यतः and प्रतिलोमन्नं; neither is a verified manuscript reading. The selection rule is a working reconstruction, supported independently by prosodic counts.

**गणितसूत्रम् / derived notation:** C(n,r)=n(n−1)…(n−r+1)/(1×2×…×r).

**उदाहरणम्:** Six objects: choice counts 6,15,20,15,6,1; total nonempty 63.

**Implementation:** src/combinatorics.py: choice_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/गणितसारसङ्ग्रहः); Provisional OCR (1912 Sanskrit edition, p.94); alternative OCR https://jainqq.org/booktext/Ganitasara_Sangraha_of_Mahavira/011112. No exact reading frozen. No new eligible commentary or direct handwritten folio verified.

![Unordered selections — provisional transcription](../assets/images/choice-count.svg)


<a id="advanced-gss-mishraka-219"></a>
### गणितसारसङ्ग्रहः — mishraka 219 — Six taste example

**मूलपाठः** (as retrieved; witness-local numbering)

> वर्णाश्च रसानां कषायतिक्ताम्लकटुकलवणानाम्।
> मधुररसन युतानां भेदान् कथयाधुना गणक ॥ २१९॥

**पदविभाग / पदार्थ (selected):** कषाय — astringent; तिक्त — bitter; अम्ल — sour; कटु — pungent; लवण — salty; मधुर — sweet; भेद — varieties.

**अनुवादः — working translation:** Tell the varieties of the tastes astringent, bitter, sour, pungent and salty together with sweet.

**भावार्थः / प्रक्रियार्थः:** The application distinguishes selecting taste categories from ordering them. It anchors the six-object problem. The OCR spelling मधुररसन is retained; a second OCR reads मधुररसेन.

**गणितसूत्रम् / derived notation:** C(6,r) for r=1…6.

**उदाहरणम्:** 63 nonempty selections.

**Implementation:** src/combinatorics.py: choice_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/गणितसारसङ्ग्रहः); Provisional OCR, Sanskrit printed page 94; no folio examined. No new eligible commentary or direct handwritten folio verified.

![Six taste example](../assets/images/choice-count.svg)


<a id="advanced-gss-parikarma-1"></a>
### गणितसारसङ्ग्रहः — parikarma 1 — Multiplication — source lead

**मूलपाठः** (as retrieved; witness-local numbering)

> गुणयेद्गुणेन गुण्यं कवाटसन्धिक्रमेण संस्थाप्य ।
> राश्यर्धखण्डतत्स्थैरनुलोमविलोममार्गाभ्याम् ॥ १ ॥

**पदविभाग / पदार्थ (selected):** गुण्य — multiplicand; गुण — multiplier; कवाटसन्धि — door-joint arrangement; खण्ड — parts; अनुलोम/विलोम — forward/reverse.

**अनुवादः — working translation:** Multiply the multiplicand by the multiplier, setting it out in the door-joint arrangement, by the stated split/position methods in forward and reverse directions.

**भावार्थः / प्रक्रियार्थः:** The verse points to alternative written multiplication arrangements. Exact reconstruction requires the layout and Sanskrit explanation; a general distributive identity does not establish the particular historical arrangement.

**गणितसूत्रम् / derived notation:** No new source-specific formula frozen for this verse.

**उदाहरणम्:** A source lead only; ordinary product examples are not evidence of the specific layout.

**Implementation:** Not yet implemented.

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/गणितसारसङ्ग्रहः); Provisional OCR; Sanskrit printed parikarma chapter, first multiplication rule. Implementation outstanding. No new eligible commentary or direct handwritten folio verified.

