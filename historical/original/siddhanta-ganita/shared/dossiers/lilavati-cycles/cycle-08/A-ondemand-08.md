# Worker A — cycle 08: श्रेढी, समवृत्त and क्षेत्र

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

**Implementation:** `progression_count()` in [cycle 08 source](src/lilavati_progression_and_solids.py). Constant or decreasing rows are outside the newly implemented source-specific contract. A non-square discriminant or fractional count is explicitly rejected, not rounded.

![Inverse term-count construction](assets/progression-count-18.svg)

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

![Three count classes](assets/metre-classes.svg)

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

**गणित:** `K²=B²+C²`, `C²=K²−B²`, `B²=K²−C²`. Positive perpendicular legs are assumed; a supplied hypotenuse must exceed the known leg. Return exact करणी for irrational roots. The adjacent original LIL-137 example (contextual only) uses 3,4,5 and all three directions. The `right_side_root` callable is a common interface for this verse. Earlier शुल्बसूत्र diagonal-area and आर्यभटीयम् 2.17 results remain separate source evidence; see [existing foundational proof dossier](../../../../research/MATHEMATICAL_PROOFS.md). No historical priority inference from the common mathematical identity.

**Evidence boundaries:** Working root readings, translations and computational reasoning are present for the ten numbered loci. Independent Sanskrit proofreading, full padaccheda/anvaya in critical form, manuscript image collation and complete early-commentary comparison are not closed. Existing code for progressions and currency is reused. See [tests](tests/test_cycle08.py).
