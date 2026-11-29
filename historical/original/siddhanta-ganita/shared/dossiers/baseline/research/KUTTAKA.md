# कुट्टक — integer equations

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

![Technical diagram](../assets/images/kuttaka-ladder.svg)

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


## उपपत्ति and solution family

The quotient recurrence reverses each mutual-division equation. Once the common divisor g divides the offset, a reduced pair A,B has no shared divisor. The returned pair satisfies A x+C=B y. All pairs are (x+tB,y+tA), for integer t. Normalizing x to 0…B−1 yields the least nonnegative multiplier. For 221x+65=195y the full family is (5+15t,6+17t).
