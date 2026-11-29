# लीलावती — series and geometry

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

![Technical diagram](../assets/images/globe-measures.svg)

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


## Separate source profiles

The finer 3927/1250 and practical 22/7 circumference ratios are both preserved. No modern constant is substituted. Circle area, globe surface and solid volume retain their dependence on the selected profile. The geometric power operation sequence is a derived executable reading of the original odd/even instruction.
