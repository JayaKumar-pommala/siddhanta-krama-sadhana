# लीलावती — श्रेढी, समवृत्त, क्षेत्र, खात and चिति (cycle 08)

v1 · Working research for LIL-127–136 and LIL-216–222. **17 loci reviewed**, including LIL-216 already investigated in cycle 07. The following text integrates the detailed worker reports, not a new critical edition. [Source audit](../../shared/dossiers/lilavati-cycles/cycle-08/S-ondemand-08.md) · [Formula register](../../docs/FORMULAS.md) · [Code](../../src/lilavati_progression_and_solids.py) · [Tests](../../tests/test_cycle08.py).

## Worker A — cycle 08: श्रेढी, समवृत्त and क्षेत्र

**LIL-127–136.** Working source-first research, not a diplomatic edition. The continuous references are those of the [GRETIL Hayashi electronic edition](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 547–601, and its [Devanagari conversion](https://sa.wikisource.org/wiki/लीलावती_2), lines 569–622. These are not independent manuscript witnesses. Sanskrit below is a working Devanagari sandhi reconstruction of the segmented electronic root text; minor orthography and exact verse boundaries are subject to independent proofreading. Original prose results are separately identified. Commentary evidence: [परमेश्वर, Calicut critical edition, 2017](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp.74–77 (PDF indices 83–86), visually inspected. The 2017 printing carries a commentary composed before 1500 CE; it is not an independent new rule authority. No modern method is substituted into the native algorithms.

## LIL-127

> प्रथममगमदह्ना योजने यो जनेशस्तदनु ननु कयासौ ब्रूहि यातोऽध्ववृद्ध्या ।
> अरिकरिहरणार्थं योजनानामशीत्या रिपुनगरमवाप्तः सप्तरात्रेण धीमन् ॥

**पदार्थ / पदच्छेद:** प्रथमम् — initially; अह्ना — in a day; योजने — two yojanas (dual); अध्ववृद्ध्या — increase in travel distance; अशीत्या — with eighty; सप्तरात्रेण — in seven nights. **प्रक्रियार्थ:** The ruler travels two yojanas on the first day and reaches the destination eighty yojanas away in seven days; find the regular daily increment. The reference to the hostile city is the narrative setting, not a mathematical condition.

**अनुवाद:** A ruler first travelled two yojanas in a day. Tell by what regular increase in distance he travelled, reaching the enemy's city eighty yojanas away in seven nights.

**भावार्थ:** The unknown is चय, not the total. The mean daily distance is 80/7; subtract the initial 2 and divide by half of the count diminished by one. The context assumes a constant increment and the count is the number of daily terms.

**गणित:** `d=(80/7−2)/3=22/7`; final distance `2+6×22/7=146/7`. The exact sum of the seven daily quantities is 80. No conversion of योजन is made. The already implemented `progression_increment` is reused; commentary p.74 confirms the dual and the fractional result.

## LIL-128

> श्रेढीफलादुत्तरलोचनघ्नाच्चयार्धवक्त्रान्तरवर्गयुक्तात् ।
> मूलं मुखोनं चयखण्डयुक्तं चयोद्धृतं गच्छमुदाहरन्ति ॥

**पदार्थ:** श्रेढीफल — aggregate; उत्तर — increment; लोचन — two eyes, encoding two; चयार्ध — half increment; वक्त्र/मुख — initial amount; अन्तरवर्ग — square of difference; मूल — root; गच्छ — term count.

**अनुवाद:** Multiply the total of the progression by twice its increment and add the square of the difference between half the increment and the initial term. Take the root, diminish it by the initial term, add half the increment, and divide by the increment; this is the count.

**भावार्थ and गणित:** Given `S,a,d`, first set `b=d/2`; compute `Q=2dS+(b−a)^2`; then `n=(√Q−a+b)/d`. This is a native reconstruction in the order of operations of the verse. For the executable profile, `S,a,d>0` and n must be a positive integer. The square-root step is evaluated with the existing native integer extraction on numerator and denominator; no decimal approximation is imposed.

**उपपत्ति (editorial derivation):** From the earlier source rule `S=n[a+(n−1)d/2]`, multiplying by `2d` gives `2dS=(dn)^2+2dn(a−d/2)`. Completing the square gives `2dS+(a−d/2)^2=(dn+a−d/2)^2`. For positive first term, increment and integral n≥1 the latter linear quantity is positive, so the prescribed root restores n uniquely. The commentary p.74 explains the square relationship and gives a supplementary formulation (प.49); this derivation does not claim its editorial algebraic notation is a quotation.

**Implementation:** `progression_count()` in [cycle 08 source](../../src/lilavati_progression_and_solids.py). Constant or decreasing rows are outside the newly implemented source-specific contract. A non-square discriminant or fractional count is explicitly rejected, not rounded.

![Inverse term-count construction](../../assets/images/progression-count-18.svg)

## LIL-129

> द्रम्मत्रयं यः प्रथमेऽह्नि दत्त्वा दातुं प्रवृत्तो द्विचयेन तेन ।
> शतत्रयं षष्ट्यधिकं द्विजेभ्यो दत्तं कियद्भिर्दिवसैर्वदाशु ॥

**पदार्थ:** द्रम्मत्रय — three dramma; द्विचय — increment two; षष्ट्यधिकशतत्रय — 360; दिवस — day. **अनुवाद:** Having given three dramma on the first day and continuing to give with an increment of two, in how many days did he give 360 to the recipients?

**उदाहरण:** `S=360, a=3, d=2`. Half increment 1, difference from first term −2, square 4. Twice the increment times total 1440; radicand 1444. Root 38; `(38−3+1)/2=18`. The final term is 37 and the middle amount 20; their original layout agrees with `18×20=360`. The example checks both count and total.

## LIL-130

> विषमे गच्छे व्येके गुणकः स्थाप्यः समेऽर्धिते वर्गः ।
> गच्छक्षयान्तमन्त्याद्व्यस्तं गुणवर्गजं फलं यत्तत् ।
> व्येकं व्येकगुणोद्धृतमादिगुणं स्याद्गुणोत्तरे गणितम् ॥

**पदार्थ:** विषम — odd; सम — even; व्येक — diminished by one; अर्धित — halved; वर्ग — square; अन्त्याद् व्यस्तम् — from the end in reversed order; गुणोत्तर — multiplicative progression.

**अनुवाद:** When the count is odd, subtract one and place a multiplication marker; when even, halve it and place a square marker. Continue until the count is exhausted, and execute the recorded operations in reverse order. Diminish the resulting power by one, divide by the multiplier diminished by one, and multiply by the initial amount to obtain the progression sum.

**गणनाविधि:** To compute the power of multiplier r, repeatedly replace odd n by n−1 and even n by n/2. Record multiplication by r or squaring, respectively. Starting with 1, replay the markers from last to first. The result `P` gives the sum `a(P−1)/(r−1)` for r≠1. The existing constant-row case r=1 is a separately derived software extension. No use of a modern power algorithm as textual authority. The exact `geometric_power` and `geometric_sum` functions already implement this procedure; avoid duplicate code. परमेश्वर pp.75–76 explicitly describes the marker sequence and reverse operations.

## LIL-131

> पूर्वं वराटकयुगं येन द्विगुणोत्तरं प्रतिज्ञातम् ।
> प्रत्यहमर्थिजनाय स मासे निष्कान्ददाति कति ॥

**पदार्थ:** वराटकयुग — two varāṭakas; द्विगुणोत्तर — twice the previous term; प्रत्यहम् — each day; मास — month; निष्क — native larger currency denomination.

**अनुवाद:** One promises to give two varāṭakas initially, doubling the gift each day. How much, in niṣkas, does he give in a month?

**उदाहरण:** The source prose uses 30 days. `2(2^30−1)/(2−1)=2147483646` varāṭakas. Native unit ratios (LIL-2) are 20 varāṭakas per kākiṇī, 4 kākiṇīs per paṇa, 16 paṇas per dramma, 16 drammas per niṣka. Decompose with successive remainders: 104857 निष्क, 9 द्रम्म, 9 पण, 2 काकिणी, 6 वराटक. No modern currency equivalence is inferred. The existing `source_unit_parts` independently recovers the exact layout.

## LIL-132

> आदिर्द्विकं सखे वृद्धिः प्रत्यहं त्रिगुणोत्तरा ।
> गच्छः सप्तदिनं यत्र गणितं तत्र किं वद ॥

**पदार्थ:** आदिः — initial amount; त्रिगुणोत्तरा — tripling; सप्तदिन — seven days; गणितम् — aggregate. **अनुवाद:** With an initial amount of two and each succeeding daily amount three times the preceding one, tell the total for seven days.

**उदाहरण:** `2+6+18+54+162+486+1458=2186`, or `2(3^7−1)/(3−1)=2186`. The sum and power procedures are checked separately.

## LIL-133

> पादाक्षरमितगच्छे गुणवर्गफलं चये द्विगुणे ।
> समवृत्तानां संख्या तद्वर्गो वर्गवर्गश्च ।
> स्वस्वपदोनौ स्यातामर्धसमानां च विषमाणाम् ॥

**पदार्थ:** पादाक्षर — syllabic positions in a pāda; द्विगुण — multiplier two; गुणवर्गफल — power produced by the preceding multiplication/squaring sequence; सम — equal; अर्धसमान — half-equal; विषम — remaining class; पद — square root in this computational context.

**अनुवाद:** Use the pāda's syllabic count as the count and two as multiplier; the resulting power is the number of equal metres. Its square and the square of its square, each reduced by its own square root, give the half-equal and unequal counts respectively.

**भावार्थ:** Here the requested quantity is the power, not the geometric progression sum. With n positions and two choices, put `m=2^n` through the prescribed गुण-वर्ग procedure. Then `सम=m`, `अर्धसम=m²−m`, `विषम=m⁴−m²`. Commentary p.76 explicitly explains the square and fourth-power subtraction. Its reported manuscript A addition (fn.406) distinguishes the power from the progression total; see the separate source dossier.

**उपपत्ति (editorial formal counting model):** A four-pāda sequence is an ordered quadruple of m possible patterns. Equal patterns have form (A,A,A,A): m. Half-equal patterns in this realization have (A,B,A,B) with A≠B: m²−m. All other ordered quadruples: m⁴−m². The classes are disjoint and exhaustive for this formal binary model. This is not an assertion that all such syllable sequences are accepted by historical prosodists or that other metrical constraints are absent. `metre_class_counts()` uses the native power routine and returns exact integers.

![Three count classes](../../assets/images/metre-classes.svg)

## LIL-134

> समानामर्धतुल्यानां विषमाणां पृथक्पृथक् ।
> वृत्तानां वद मे संख्यामनुष्टुप्छन्दसि द्रुतम् ॥

**पदार्थ:** पृथक् पृथक् — separately; अनुष्टुभ् — the named metre; संख्या — count. **अनुवाद:** Tell me separately the counts of equal, half-equal and unequal forms in the anuṣṭubh metre.

**उदाहरण:** The accompanying prose specifies 8 positions per pāda. The three counts are 256, 65,280, 4,294,901,760, exactly the transmitted numbers. Check: total 4,294,967,296 = 256⁴. The independent enumeration in the test suite explicitly classifies every quadruple for lengths 1–4. It does not enumerate four billion patterns for the original case; the exact formula gives that number.

## LIL-135

> इष्टो बाहुर्यः स्यात्तत्स्पर्धिन्यां दिशीतरो बाहुः ।
> त्र्यस्रे चतुरस्रे वा सा कोटिः कीर्तिता तज्ज्ञैः ॥

**पदार्थ:** बाहु — chosen side; तत्स्पर्धिनी दिश् — transverse direction; त्र्यस्र — triangle; चतुरस्र — quadrilateral; कोटि — other perpendicular side. **अनुवाद:** The chosen side is the base; the other side in the transverse direction in a triangle or quadrilateral is termed the perpendicular by those versed in it.

**भावार्थ:** Defines the geometric roles before the numerical rule. परमेश्वर pp.76–77 illustrates the perpendicular directions as east–west and north–south and explicitly distinguishes the case where they are not perpendicular. These designations are relative to the chosen construction, not a requirement that every triangle be oriented geographically.

## LIL-136

> तत्कृत्योर्योगपदं कर्णो दोःकर्णवर्गयोर्विवरात् ।
> मूलं कोटिः कोटिश्रुतिकृत्योरन्तरात्पदं बाहुः ॥

**पदार्थ:** कृति — square; योगपद — root of sum; कर्ण/श्रुति — hypotenuse; विवर/अन्तर — difference; दोः/बाहु — base; कोटि — perpendicular. **अनुवाद:** The root of the sum of the two squares is the hypotenuse. The root of the difference between the squares of the hypotenuse and base is the perpendicular; the root of the difference between the squares of the hypotenuse and perpendicular is the base.

**गणित:** `K²=B²+C²`, `C²=K²−B²`, `B²=K²−C²`. Positive perpendicular legs are assumed; a supplied hypotenuse must exceed the known leg. Return exact करणी for irrational roots. The adjacent original LIL-137 example (contextual only) uses 3,4,5 and all three directions. The `right_side_root` callable is a common interface for this verse. Earlier शुल्बसूत्र diagonal-area and आर्यभटीयम् 2.17 results remain separate source evidence; see [existing foundational proof dossier](../MATHEMATICAL_PROOFS.md). No historical priority inference from the common mathematical identity.

**Evidence boundaries:** Working root readings, translations and computational reasoning are present for the ten numbered loci. Independent Sanskrit proofreading, full padaccheda/anvaya in critical form, manuscript image collation and complete early-commentary comparison are not closed. Existing code for progressions and currency is reused. See [tests](../../tests/test_cycle08.py).


## Worker B — cycle 08: खात and चिति

**LIL-216–222.** Source: [GRETIL Hayashi electronic root witness](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 907–946; [Devanagari conversion](https://sa.wikisource.org/wiki/लीलावती_2), lines 921–959. Working Sanskrit sandhi reconstruction of the segmented root reading; not a diplomatic manuscript transcript. The two websites do not count as independent manuscript witnesses. Early Sanskrit commentary: [परमेश्वर, Calicut 2017](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed p.98, PDF index 107, visually inspected. Only eligible commentary is used for interpretation. The old baseline and cycle 07 already cover some of these procedures; this batch verifies and extends without replacing them.

## LIL-216

> यस्य खातस्य वेधोऽपि द्विचतुस्त्रिकरः सखे ।
> तत्र खाते कियन्तः स्युर्घनहस्ताः प्रचक्ष्व मे ॥

**पदार्थ:** खात — excavation; वेध — depth; द्वि-चतुर्-त्रि — two, four, three; कर/हस्त — native length unit; घनहस्त — cubic hasta. **अनुवाद:** The depths of this excavation are two, four and three hastas; tell me how many cubic hastas are in it.

**भावार्थ:** Continues LIL-215, which gives lengths 10,11,12 and widths 6,5,7 at three locations. The procedure from LIL-214 equalizes each dimension separately by averaging. Mean dimensions are 11,6,3; volume estimate 198. This is the specified native estimation rule, not exact for arbitrary geometry. The LIL-216 prose prints those values. Cycle 07 already checked the same example, so it is an overlapping confirmation rather than a new corpus locus.

## LIL-217

> मुखजतलजतद्युतिजक्षेत्रफलैक्यं हृतं षड्भिः ।
> क्षेत्रफलं सममेवं वेधहतं घनफलं स्पष्टम् ॥
> समखातफलत्र्यंशः सूचीखाते फलं भवति ॥

**पदार्थ:** मुखज — arising from mouth dimensions; तलज — from bottom dimensions; तद्युतिज — formed from the sums of the corresponding dimensions; क्षेत्रफलैक्य — sum of areas; षड्भिः — by six; वेध — depth; समखात — uniform excavation; सूचीखात — pointed excavation.

**अनुवाद:** Add the areas generated by the mouth, the bottom and the sums of their corresponding dimensions, and divide by six. This is the equalized area; multiply by depth for the volume. The volume of the pointed excavation is one-third of the corresponding uniform excavation.

**भावार्थ:** For mouth rectangle `(w,l)` and bottom `(u,v)` of parallel sections, the third area is `(w+u)(l+v)`, not the sum of the two areas. For a pointed excavation, the reference uniform excavation is defined from the mouth area and full depth. Commentary p.98 confirms the separate computations of three areas and division by six, then the pointed-case division by three. No general formula for arbitrary side profiles follows from endpoint dimensions alone.

**गणित:** `V=h[wl+uv+(w+u)(l+v)]/6`; for a pointed solid of mouth area `A`, `V_uniform=A h`, `V_pointed=A h/3`. **उपपत्ति (derived arithmetic):** dividing the third area by four gives the area of the rectangle with averaged corresponding dimensions. Expanding the sum yields `h(2wl+2uv+wv+ul)/6`. For rectangular linear taper the construction can be decomposed into the bottom prism, two direction-dependent wedge parts and corner pointed contributions. In the limiting case `u=v=0`, the same expression becomes `hwl/3`, verifying native-to-native consistency. The square-mouth proof and numerical examples are independent editorial reasoning, not a historical claim about a particular manuscript diagram. The existing `excavation_volume()` is reused; the new `pointed_excavation()` accepts a mouth area, making square and circle profiles available without duplicating their computations.

![Tapered excavation](../../assets/images/excavation-sections.svg)

## LIL-218

> मुखे दशद्वादशहस्ततुल्यं विस्तारदैर्घ्यं तु तले तदर्धम् ।
> यस्याः सखे सप्तकरश्च वेधः का खातसंख्या वद तत्र वाप्याम् ॥

**पदार्थ:** वापी — reservoir; मुख — top; तल — bottom; तदर्ध — half those dimensions; सप्तकर — seven hastas depth. **अनुवाद:** A reservoir is ten by twelve hastas at its mouth, half those dimensions at the bottom, and seven hastas deep. Tell its excavation volume.

**उदाहरण:** Mouth area 120, bottom area 30, sum-dimension area 15×18=270. Total 420; divide by six to obtain 70; multiply by seven to obtain **490 cubic hastas**. The companion diagram labels the three distinct area inputs, so the formula cannot be confused with an arithmetic mean of the two face areas. This repeats the earlier LIL study example without changing its value.

## LIL-219

> खातेऽथ तिग्मकरतुल्यचतुर्भुजे च किं स्यात्फलं नवमितः किल यत्र वेधः ।
> वृत्ते तथैव दशविस्तृतिपञ्चवेधे सूचीफलं वद तयोश्च पृथक्पृथङ्मे ॥

**पदार्थ:** तिग्मकर — Sun, here twelve by the numerical context and accompanying prose; चतुर्भुज — four-sided field; नवमित — nine; वृत्त — circular field; दशविस्तृति — diameter ten; पञ्चवेध — depth five; सूचीफल — pointed volume.

**अनुवाद:** Give the volume for the stated square-sided excavation, nine deep, and likewise for a circular one ten across and five deep; state their pointed volumes separately.

**उदाहरण and interpretation:** The numerical layout clarifies the square side as twelve. Uniform square volume `12×12×9=1296`; pointed 432. For the circular excavation, keep the two earlier circumference profiles independent. With सूक्ष्म `C/D=3927/1250`, area `3927/50`, uniform `3927/10`, pointed `1309/10`. With स्थूल `22/7`, area `550/7`, uniform `2750/7`, pointed `2750/21`. These match the source prose. The labels refer to textual approximation profiles, not exact physical measurements. The same `pointed_excavation()` accepts either area; no modern circular constant is imported.

## LIL-220

> उच्छ्रयेण गुणितं चितेः किल क्षेत्रसम्भवफलं घनं भवेत् ।
> इष्टकाघनहृते घने चितेरिष्टकापरिमितिश्च लभ्यते ॥
> इष्टकोच्छ्रयहृतोच्छ्रितेश्चितेः स्युः स्तराश्च दृषदां चितेरपि ॥

**पदार्थ:** चिति — built-up structure; उच्छ्रय/उच्छ्रिति — height; इष्टका — brick; घन — volume; परिमिति — count/measure; स्तर — course; दृषद् — stone. **अनुवाद:** Multiply the area of the structure by its height for the volume; dividing this by the volume of one brick gives the number of bricks. Divide structure height by brick height for the courses; likewise for a stone construction.

**गणित:** `V=LWH`, `v=bl×bw×bh`, `count=V/v`, `courses=H/bh` in consistent units. The commentary p.98 explicitly distinguishes individual brick volume and height and explains the rows called स्तर. For the source example brick dimensions are given in अङ्गुल and structure dimensions in हस्त: each dimension must be converted before volume multiplication. This is a volume quotient; it does not prove that a particular arrangement tiles the dimensions without cutting, gaps or mortar. Fractional count/course outputs are preserved as arithmetic quantities, not rounded to a construction procurement quantity. `brick_course_measure()` integrates the existing `brick_count()` calculation with explicit unit handling and course return.

## LIL-221

> अष्टादशाङ्गुलं दैर्घ्यं विस्तारो द्वादशाङ्गुलः ।
> उच्छ्रितिस्त्र्यङ्गुला यासामिष्टकास्ताश्चितौ किल ॥

**पदार्थ:** अष्टादश — eighteen; द्वादश — twelve; त्रि — three; अङ्गुल — the smaller unit. **अनुवाद:** The bricks in the structure measure eighteen aṅgulas in length, twelve in width and three in height.

**उदाहरण:** `1 हस्त=24 अङ्गुल` under the earlier native unit definitions. Thus a brick measures `3/4 × 1/2 × 1/8` हस्त and occupies `3/64` cubic हस्त. Do not divide the brick volume by 24 just once; the conversion ratio is cubed because the three dimensions are independently converted. The statement continues into the next locus.

## LIL-222

> यद्विस्तृतिः पञ्चकरा अष्टहस्तं दैर्घ्यं च यस्यां त्रिकरोच्छ्रितिश्च ।
> तस्यां चितौ किं फलमिष्टकानां संख्या च का ब्रूहि कति स्तराश्च ॥

**पदार्थ:** पञ्चकर — five hastas; अष्टहस्त — eight hastas; त्रिकरोच्छ्रिति — three hastas high; फल — measure; संख्या — count; स्तर — courses. **अनुवाद:** For this structure, five hastas wide, eight long and three high, tell the volume, how many bricks and how many courses.

**उदाहरण:** Ground area `5×8=40`, structure volume 120, brick volume `3/64`, count `120×64/3=2560`, courses `3/(1/8)=24`. All four quantities agree exactly with the transmitted numerical layout. The prose extends the method to stone structures. The diagram represents the unit conversion and volume quotient; it does not assert a physical brick placement plan.

![Brick and courses](../../assets/images/brick-courses.svg)

**Evidence boundary:** Seven loci reviewed (LIL-216 was previously reviewed at the example level). Independent root witnesses, full diplomatic manuscript transcriptions and independent grammatical proofing remain pending. Printed commentary p.98 has been inspected, not handwritten folios. [Code](../../src/lilavati_progression_and_solids.py) · [Tests](../../tests/test_cycle08.py).


