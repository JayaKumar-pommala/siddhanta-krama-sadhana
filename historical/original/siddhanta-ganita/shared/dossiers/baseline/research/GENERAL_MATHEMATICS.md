# General Sanskrit mathematics — गणितम्

This is the first mathematics-first expansion of Siddhanta Ganita v1. Original Sanskrit verse/sūtra readings, independent working English translations, selected lexical notes, procedural readings, mathematical derivations, examples and implementation references are distinguished. Root-text Sanskrit (not translations) is used as evidence. The Sanskrit passages below are ancient public-domain text; electronic source attribution is provided. Normalization and unverified readings are marked; no newly inspected handwritten folio or pre-1500 commentary is claimed.

The original 102 verse loci remain in [SANSKRIT_VERSES.md](SANSKRIT_VERSES.md). The new corpus includes sūtras as well as verses. The source-first policy is frozen; modern concepts are comparison/reference/validation only. Arithmetic expressions in the notes are transparent representations of source operations, not imported rules.

<a id="general-ab-2-2"></a>
### AB 2.2 — दशगुणस्थान — decimal places

**मूलपाठः**

> एकं दश च शतं च सहस्रमयुतनियुते तथा प्रयुतम् ।
> कोट्यर्बुदं च वृन्दं स्थानात् स्थानं दशगुणं स्यात् ॥

**पदविभाग / पदार्थ (selected):** एकम्, दश, शत, सहस्र — successive place names; स्थानात् स्थानम् — from place to place; दशगुणम् — tenfold.

**अनुवादः:** One, ten, hundred, thousand, ayuta, niyuta, prayuta, koti, arbuda and vrinda: from place to place the value is tenfold.

**भावार्थः / प्रक्रियार्थः:** The governing instruction is multiplication by ten at each successive place. The named sequence is not a claim about the origin of the written zero glyph. A positional number can be accumulated from its digits using the same rule.

**गणितसूत्रम् / derived realization:** p[k+1] = 10 p[k]; accumulated value v ← 10v + digit.

**उदाहरणम्:** 307 = (3×10+0)×10+7. The empty position contributes no units but retains the place.

**Implementation:** `src/arithmetic.py: place_value`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Working sandhi-normalized reading checked against the Sanskrit electronic text; separate from alphabetic numerical encoding in AB 1.2.


<a id="general-ab-2-3"></a>
### AB 2.3 — वर्ग एवं घन

**मूलपाठः**

> वर्गः समचतुरश्रस्फलं च सदृशद्वयस्य संवर्गः ।
> सदृशत्रयसंवर्गो घनस्तथा द्वादशाश्रिः स्यात् ॥

**पदविभाग / पदार्थ (selected):** समचतुरश्र — square; फल — area/result; सदृश — equal; संवर्ग — product; द्वादशाश्रि — twelve-edged.

**अनुवादः:** The square is the area of an equal-sided quadrilateral and the product of two equal quantities. The product of three equal quantities is the cube, also the twelve-edged solid.

**भावार्थः / प्रक्रियार्थः:** The numerical operation and its geometric realization are distinguished in one verse. Products of equal lengths yield the area or volume in corresponding units. The twelve edges characterize a cube, not twelve faces.

**गणितसूत्रम् / derived realization:** वर्ग = a×a; घन = a×a×a.

**उदाहरणम्:** Side 5 gives area 25 and volume 125.

**Implementation:** `src/arithmetic.py: square, cube`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Electronic root-text reading; independent manuscript collation pending.


<a id="general-ab-2-4"></a>
### AB 2.4 — वर्गमूल — square root

**मूलपाठः**

> भागं हरेदवर्गान्नित्यं द्विगुणेन वर्गमूलेन ।
> वर्गाद्वर्गे शुद्धे लब्धं स्थानान्तरे मूलम् ॥

**पदविभाग / पदार्थ (selected):** अवर्ग — non-square place; द्विगुणेन — by twice; वर्गमूल — square root; शुद्धे — after subtraction; स्थानान्तर — next place.

**अनुवादः:** Divide at the non-square place by twice the root; after subtracting the square from the square place, the quotient is the root digit in the next place.

**भावार्थः / प्रक्रियार्थः:** The division and subtraction clauses describe a place-wise extraction, not a numerical approximation chosen by a modern library. If the accumulated root is extended by a digit, the next square consists of the previous scaled square, a doubled cross-product and the square of the digit. The trial digit must fit the available remainder.

**गणितसूत्रम् / derived realization:** For base b=10r and new digit d, subtract 2bd+d² from the brought-down remainder.

**उदाहरणम्:** 15625 → groups 1|56|25; digits 1,2,5. Remainders 0,12,0. Final 125.

**Implementation:** `src/roots.py: square_root`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Working normalized Sanskrit; early सूर्यदेव commentary on this verse is an additional acquisition/check target, not claimed newly collated. Digit selection and remainder convention are implementation derivations.

![Technical illustration](../assets/images/root-extraction.svg)


<a id="general-ab-2-5"></a>
### AB 2.5 — घनमूल — cube root

**मूलपाठः**

> अघनाद्भजेद् द्वितीयात् त्रिगुणेन घनस्य मूलवर्गेण ।
> वर्गस्त्रिपूर्वगुणितः शोध्यः प्रथमाद् घनश्च घनात् ॥

**पदविभाग / पदार्थ (selected):** अघन — non-cube place; द्वितीय — second; त्रिगुण — threefold; मूलवर्ग — square of root; शोध्य — to be subtracted.

**अनुवादः:** Divide from the second non-cube place by three times the square of the root; subtract the square [of the new digit] multiplied by three and the preceding root from the first, and the cube from the cube place.

**भावार्थः / प्रक्रियार्थः:** The three subtractions correspond to extending a cube by one decimal digit. Grouping places in threes implements the place structure. The source describes the terms; maximal digit search and the explicit leftover are the software realization.

**गणितसूत्रम् / derived realization:** With b=10r, subtract 3b²d+3bd²+d³.

**उदाहरणम्:** 1953125 → 1|953|125; digits 1,2,5; remainders 0,225,0; cube 125³=1953125.

**Implementation:** `src/roots.py: cube_root`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Working normalized reading; no new direct commentary collation.

![Technical illustration](../assets/images/root-extraction.svg)


<a id="general-ab-2-19"></a>
### AB 2.19 — श्रेढी — accumulated progression

**मूलपाठः**

> इष्टं व्येकं दलितं सपूर्वमुत्तरगुणं समुखं मध्यम् ।
> इष्टगुणितमिष्टधनं त्वथ वाद्यन्तं पदार्धहतम् ॥

**पदविभाग / पदार्थ (selected):** इष्ट — desired count; व्येक — diminished by one; दलित — halved; उत्तर — increment; मुख — initial term; मध्यम — mean; धन — accumulated amount.

**अनुवादः:** Halve the desired number diminished by one, add the preceding count, multiply by the increment and add the first term: this is the mean. Multiplied by the desired count it is the desired sum; alternatively multiply the sum of the first and last terms by half the number of terms.

**भावार्थः / प्रक्रियार्थः:** The rule can cover a block after preceding terms. The code exposes the contiguous block by passing its actual first term. Reversing the order pairs each term with a term whose sum is constant, giving the endpoint form independently of the compact wording.

**गणितसूत्रम् / derived realization:** S = n[a+(n−1)d/2] = n(a+last)/2. For p prior terms, a is replaced by a+pd.

**उदाहरणम्:** 3,7,11,15,19 sum to 55; mean 11. Starting after two terms gives 11,15,19 with sum 45.

**Implementation:** `src/series.py: progression_sum`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Working normalized reading; block-offset interpretation marked explicitly as working.

![Technical illustration](../assets/images/progression.svg)


<a id="general-ab-2-22"></a>
### AB 2.22 — वर्गचिति एवं घनचिति

**मूलपाठः**

> सैकसगच्छपदानां क्रमात् त्रिसंवर्गितस्य षष्ठोऽंशः ।
> वर्गचितिघनः स भवेत् चितिवर्गो घनचितिघनश्च ॥

**पदविभाग / पदार्थ (selected):** गच्छ — count; सैक — increased by one; त्रिसंवर्गित — product of three; षष्ठांश — sixth; वर्गचिति — square accumulation; घनचिति — cube accumulation.

**अनुवादः:** The sixth part of the successive product of the count, the count plus one and their sum is the accumulation of squares; the square of the accumulation [of integers] is the accumulation of cubes.

**भावार्थः / प्रक्रियार्थः:** For n consecutive integers beginning at one, the three factors are n, n+1 and 2n+1. Subtracting the expression for n−1 leaves n². Similarly the difference between successive squared triangular sums is n³. These are arithmetic derivations, not claims that the verse supplies a particular proof.

**गणितसूत्रम् / derived realization:** Σk² = n(n+1)(2n+1)/6; Σk³ = [n(n+1)/2]².

**उदाहरणम्:** n=5: squares 55, cubes 225.

**Implementation:** `src/series.py: square_sum, cube_sum`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Electronic root-text reading; independent manuscript collation pending.


<a id="general-ab-2-23"></a>
### AB 2.23 — संवर्ग — pairwise products

**मूलपाठः**

> सम्पर्कस्य हि वर्गाद् विशोधयेदेव वर्गसम्पर्कम् ।
> यत्तस्य भवति अर्धं विद्याद् गुणकारसंवर्गम् ॥

**पदविभाग / पदार्थ (selected):** सम्पर्क — aggregate; वर्गसम्पर्क — sum of squares; विशोधयेत् — subtract; अर्ध — half; संवर्ग — product.

**अनुवादः:** Subtract the aggregate of squares from the square of the aggregate; know half the remainder as the aggregate of products.

**भावार्थः / प्रक्रियार्थः:** Expansion of the square of a sum includes each product of distinct terms twice. The subtraction removes each individual square; halving counts each pair once.

**गणितसूत्रम् / derived realization:** Σ(i<j) aᵢaⱼ = ((Σa)²−Σa²)/2.

**उदाहरणम्:** 2,3,4: (81−29)/2=26 = 6+8+12.

**Implementation:** `src/series.py: pair_product_sum`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Electronic root-text reading; independent manuscript collation pending.


<a id="general-ab-2-24"></a>
### AB 2.24 — संवर्ग और अन्तर — two unknown magnitudes

**मूलपाठः**

> द्विकृतिगुणात् संवर्गाद् द्व्यन्तरवर्गेण संयुतान्मूलम् ।
> अन्तरयुक्तं हीनं तद्गुणकारद्वयं दलितम् ॥

**पदविभाग / पदार्थ (selected):** द्विकृति — square of two; संवर्ग — product; अन्तरवर्ग — square of difference; मूल — root; दलित — halved.

**अनुवादः:** Take the root of four times the product increased by the square of the difference of the two; that root augmented and diminished by the difference, each halved, gives the two factors.

**भावार्थः / प्रक्रियार्थः:** The sum of two magnitudes has square equal to four times their product plus the square of their difference. Once the sum is known, the halves give the two factors. This kernel returns exact rational results only.

**गणितसूत्रम् / derived realization:** t²=4P+D²; x=(t+D)/2; y=(t−D)/2.

**उदाहरणम्:** Product 48, difference 2: t²=196, t=14, factors 8 and 6.

**Implementation:** `src/algebra.py: product_difference`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Working normalized reading; no general quadratic solver inferred from this verse.


<a id="general-ab-2-26"></a>
### AB 2.26 — त्रैराशिक — proportional procedure

**मूलपाठः**

> त्रैराशिकफलराशिं तमथेच्छाराशिना हतं कृत्वा ।
> लब्धं प्रमाणभजितं तस्मादिच्छाफलमिदं स्यात् ॥

**पदविभाग / पदार्थ (selected):** फलराशि — known result; इच्छाराशि — desired quantity; हतम् — multiplied; प्रमाण — reference quantity; भाजितम् — divided.

**अनुवादः:** Multiply the known result in the rule of three by the desired quantity; divide the obtained amount by the reference quantity to obtain the desired result.

**भावार्थः / प्रक्रियार्थः:** Keep the three roles distinct: प्रमाण fixes the reference quantity, फल states its corresponding result, and इच्छा is the target quantity. The procedure presumes a constant proportional relation.

**गणितसूत्रम् / derived realization:** इच्छाफल = फल × इच्छा / प्रमाण.

**उदाहरणम्:** If 5 measures cost 12, 8 measures cost 96/5.

**Implementation:** `src/algebra.py: rule_of_three`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Electronic root-text reading; independent manuscript collation pending.


<a id="general-ab-2-27"></a>
### AB 2.27 — सवर्णत्व — common denominator

**मूलपाठः**

> छेदाः परस्परहता भवन्ति गुणकारभागहाराणाम् ।
> छेदगुणं सच्छेदं परस्परं तत्सवर्णत्वम् ॥

**पदविभाग / पदार्थ (selected):** छेद — denominator; परस्परहत — multiplied mutually; सवर्णत्व — common form.

**अनुवादः:** The denominators of multipliers and divisors are multiplied mutually; reciprocal multiplication by the denominators makes the fractions of like denomination.

**भावार्थः / प्रक्रियार्थः:** This is a related source for common-denominator treatment. The separate BSS 12.2–4 rules state the arithmetic operations more explicitly, so the AB locus is retained without silently substituting the other text.

**गणितसूत्रम् / derived realization:** For a/b and c/d, equivalent representations ad/bd and bc/bd.

**उदाहरणम्:** 2/3=10/15 and 4/5=12/15.

**Implementation:** `src/arithmetic.py: fraction_add (BSS profile); AB comparison`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/आर्यभटीयम्/पादः_२). Electronic root-text reading; independent manuscript collation pending.


<a id="general-bss-12-2"></a>
### BSS 12.2 — सङ्कलित एवं व्यवकलित

**मूलपाठः**

> विपरीत-छेद-गुणास् राश्योस् छेद-अंशकास् सम-छेदास् ।
> सङ्कलिते अंशास् योज्यास् व्यवकलिते अंश-अन्तरम् कार्यम् ॥

**पदविभाग / पदार्थ (selected):** विपरीतछेद — opposite denominator; अंश — numerator; समछेद — equal denominators; सङ्कलित — addition; व्यवकलित — subtraction.

**अनुवादः:** Multiply numerator and denominator of each of the two quantities by the opposite denominator; with equal denominators add the numerators for addition, and take their difference for subtraction.

**भावार्थः / प्रक्रियार्थः:** The method constructs the product denominator rather than demanding the least common denominator. Retaining that denominator preserves the textual operation; simplifying the result is optional.

**गणितसूत्रम् / derived realization:** (a/b)±(c/d)=(ad±bc)/(bd).

**उदाहरणम्:** 1/3+1/4=7/12; 1/3−1/4=1/12.

**Implementation:** `src/arithmetic.py: fraction_add`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Segmented electronic witness; no modern translation used.


<a id="general-bss-12-3"></a>
### BSS 12.3 — प्रत्युत्पन्न — fraction multiplication

**मूलपाठः**

> रूपाणि छेद-गुणानि अंश-युतानि द्वयोस् बहूनाम् वा ।
> प्रत्युत्पन्नस् भवति छेद-वधेन उद्धृतस् अंश-वधस् ॥

**पदविभाग / पदार्थ (selected):** रूप — integral part; छेदगुण — multiplied by denominator; अंशयुत — added to numerator; वध — product.

**अनुवादः:** Multiply the integral parts by their denominators and add the numerators, for two quantities or many; the product of numerators divided by the product of denominators is the product.

**भावार्थः / प्रक्रियार्थः:** The first clause handles mixed quantities before multiplication. The code accepts already converted numerator-denominator pairs; conversion uses wb+a for w+a/b. The second clause is applicable to multiple factors by repetition.

**गणितसूत्रम् / derived realization:** (w+a/b)=(wb+a)/b; (a/b)(c/d)=ac/bd.

**उदाहरणम्:** 1+1/2 becomes 3/2; times 2/5 gives 6/10.

**Implementation:** `src/arithmetic.py: fraction_multiply`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Electronic root-text reading; independent manuscript collation pending.


<a id="general-bss-12-4"></a>
### BSS 12.4 — भागहार — fraction division

**मूलपाठः**

> परिवर्त्य भाग-हार-छेद-अंशौ छेद-संगुण-छेदस् ।
> अंशस् अंश-गुणस् भाज्यस्य भाग-हारस् सवर्णितयोस् ॥

**पदविभाग / पदार्थ (selected):** परिवर्त्य — exchange; भागहार — divisor; भाज्य — dividend; छेद — denominator; अंश — numerator.

**अनुवादः:** Exchange the denominator and numerator of the divisor; multiply the denominator by denominator and the numerator by numerator in the converted division.

**भावार्थः / प्रक्रियार्थः:** The exchange applies to the divisor, not the dividend. A nonzero divisor is an explicit software domain restriction. The raw result preserves the product denominator.

**गणितसूत्रम् / derived realization:** (a/b)/(c/d)=ad/bc (c≠0).

**उदाहरणम्:** 2/3 ÷ 4/5 = 10/12.

**Implementation:** `src/arithmetic.py: fraction_divide`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Segmented witness with the normal परिवर्त्य spelling; edition reports परिवर्त्त्य as an editorial spelling.


<a id="general-bss-12-21"></a>
### BSS 12.21 — स्थूलफल एवं सूक्ष्मफल

**मूलपाठः**

> स्थूल-फलम् त्रि-चतुर्-भुज-बाहु-प्रतिबाहु-योग-दल-घातस् ।
> भुज-योग-अर्ध-चतुष्टय-भुज-ऊन-घातात् पदम् सूक्ष्मम् ॥

**पदविभाग / पदार्थ (selected):** स्थूलफल — coarse area; भुज — side; प्रतिबाहु — opposite side; योगार्ध — half-sum; पद — root; सूक्ष्म — fine/exact.

**अनुवादः:** The coarse area of the three- or four-sided figure is the product of half the sums of the sides and opposite sides; the fine area is the root of the product of the four half-sum-minus-side quantities.

**भावार्थः / प्रक्रियार्थः:** The four-factor construction gives a triangle when the fourth side is zero in the algebraic specialization. For quadrilaterals the implementation requires a cyclic configuration, since side lengths alone are insufficient in general. This is a stated domain restriction of the reconstruction, not an inserted Sanskrit reading. The coarse first clause is retained for research but not implemented here.

**गणितसूत्रम् / derived realization:** s=(a+b+c+d)/2; area²=(s−a)(s−b)(s−c)(s−d). Triangle: d=0.

**उदाहरणम्:** 3,4,5 triangle gives s=6 and area²=36. Cyclic rectangle 3,4,3,4 gives area²=144.

**Implementation:** `src/plane_geometry.py: triangle_area_squared, cyclic_quadrilateral_area_squared`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Working translation; commentary verification of the geometric domain remains open.

![Technical illustration](../assets/images/rope-geometry.svg)


<a id="general-bss-18-30"></a>
### BSS 18.30 — धन, ऋण, ख — addition

**मूलपाठः**

> धनयोस् धनम् ऋणम् ऋणयोस् धन-ऋणयोस् अन्तरम् सम-ऐक्यम् खम् ।
> ऋणम् ऐक्यम् च धनम् ऋण-धन-शून्ययोस् शून्ययोस् शून्यम् ॥

**पदविभाग / पदार्थ (selected):** धन — positive quantity; ऋण — negative quantity; अन्तर — difference; ऐक्य — aggregate; ख/शून्य — zero.

**अनुवादः:** The sum of two positives is positive, of two negatives negative; of a positive and a negative, their difference; equal opposite quantities give zero. The sum with zero is the negative or positive quantity itself, and of two zeros is zero.

**भावार्थः / प्रक्रियार्थः:** The outcome for opposite signs is determined by the larger magnitude. The verse lists the zero case explicitly, so zero is not a missing value.

**गणितसूत्रम् / derived realization:** 7+(−7)=0; (−7)+(−3)=−10.

**उदाहरणम्:** −5+2=−3; 0+2=2.

**Implementation:** `src/arithmetic.py: signed_operation`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Working segmented Sanskrit; श्ऊन्य typo normalized to शून्य and recorded here.


<a id="general-bss-18-31"></a>
### BSS 18.31 — विशोधन — subtraction

**मूलपाठः**

> ऊनम् अधिकात् विशोध्यम् धनम् धनात् ऋणम् ऋणात् अधिकम् ऊनात् ।
> व्यस्तम् तद्-अन्तरम् स्यात् ऋणम् धनम् धनम् ऋणम् भवति ॥

**पदविभाग / पदार्थ (selected):** ऊन — smaller; अधिक — greater; विशोध्यम् — to be subtracted; व्यस्त — reversed.

**अनुवादः:** Subtract the lesser from the greater, positive from positive, negative from negative; when the greater is subtracted from the lesser the difference is reversed, negative becoming positive and positive negative [as applicable].

**भावार्थः / प्रक्रियार्थः:** Like-signed subtraction is not merely absolute difference. Reversal is necessary when the subtrahend has the greater magnitude. The next verse supplies the unlike-sign and zero rules.

**गणितसूत्रम् / derived realization:** For positive magnitudes x<y, x−y=−(y−x); −x−(−y)=y−x.

**उदाहरणम्:** 3−7=−4; −3−(−7)=4.

**Implementation:** `src/arithmetic.py: signed_operation`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Electronic root-text reading; independent manuscript collation pending.


<a id="general-bss-18-32"></a>
### BSS 18.32 — शून्य एवं विपरीतचिह्न — subtraction

**मूलपाठः**

> शून्य-विहीनम् ऋणम् ऋणम् धनम् धनम् भवति शून्यम् आकाशम् ।
> शोध्यम् यदा धनम् ऋणात् ऋणम् धनात् वा तदा क्षेप्यम् ॥

**पदविभाग / पदार्थ (selected):** विहीन — diminished by; शोध्यम् — subtrahend; क्षेप्यम् — to be added; आकाश — zero.

**अनुवादः:** A negative diminished by zero is negative, a positive is positive and zero is zero. When a positive is to be subtracted from a negative, or a negative from a positive, then [the magnitude] is to be added.

**भावार्थः / प्रक्रियार्थः:** Subtracting unlike signs adds their magnitudes, preserving the sign of the minuend. This clarifies the executable signed subtraction profile without treating the whole series as a modern axiomatic system.

**गणितसूत्रम् / derived realization:** −a−b=−(a+b); a−(−b)=a+b for a,b≥0.

**उदाहरणम्:** −5−3=−8; 5−(−3)=8; 5−0=5.

**Implementation:** `src/arithmetic.py: signed_operation`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). श्ऊन्य typo normalized to शून्य.


<a id="general-bss-18-33"></a>
### BSS 18.33 — घात — signed multiplication

**मूलपाठः**

> ऋणम् ऋण-धनयोस् घातस् धनम् ऋणयोस् धन-वधस् धनम् भवति ।
> शून्य-ऋणयोस् ख-धनयोस् ख-शून्ययोस् वा वधस् शून्यम् ॥

**पदविभाग / पदार्थ (selected):** घात/वध — product; धन — positive; ऋण — negative; शून्य — zero.

**अनुवादः:** The product of a negative and a positive is negative; of two negatives positive, and of two positives positive. The product of zero and a negative, zero and a positive, or zero and zero is zero.

**भावार्थः / प्रक्रियार्थः:** The sign is independent of the magnitude multiplication. Multiplication by zero is an explicit case.

**गणितसूत्रम् / derived realization:** (−a)(−b)=ab; (−a)b=−ab; 0×a=0.

**उदाहरणम्:** −4×−3=12; −4×3=−12; −4×0=0.

**Implementation:** `src/arithmetic.py: signed_operation`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). श्ऊन्य typo normalized to शून्य.


<a id="general-bss-18-34"></a>
### BSS 18.34 — भक्त — signed division and textual zero case

**मूलपाठः**

> धन-भक्तम् धनम् ऋण-हृतम् ऋणम् धनम् भवति खम् ख-भक्तम् खम् ।
> भक्तम् ऋणेन धनम् ऋणम् धनेन हृतम् ऋणम् ऋणम् भवति ॥

**पदविभाग / पदार्थ (selected):** भक्त/हृत — divided; धन — positive; ऋण — negative; ख — zero.

**अनुवादः:** A positive divided by a positive, and a negative divided by a negative, is positive; zero divided by zero is zero [the textual statement]. A positive divided by a negative is negative; a negative divided by a positive is negative.

**भावार्थः / प्रक्रियार्थः:** The zero-over-zero clause must be preserved as part of the historical text. It is not used as a rule in the executable rational-number profile: that profile has a separately declared nonzero divisor domain. No interpretation by modern conventions is imposed on the original clause.

**गणितसूत्रम् / derived realization:** For nonzero divisors, like signs yield positive and unlike signs negative. Textual 0/0 clause recorded separately.

**उदाहरणम्:** −12/−3=4; 12/−3=−4. Zero-divisor requests raise a domain exception.

**Implementation:** `src/arithmetic.py: signed_operation (nonzero domain)`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Electronic root-text reading; independent manuscript collation pending.


<a id="general-bss-18-35"></a>
### BSS 18.35 — खच्छेद — zero denominator and square

**मूलपाठः**

> ख-उद्धृतम् ऋणम् धनम् वा तद्-छेदम् खम् ऋण-धन-विभक्तम् वा ।
> ऋण-धनयोस् वर्गस् स्वम् खम् खस्य पदम् कृतिस् यत् तत् ॥

**पदविभाग / पदार्थ (selected):** खोद्धृत — divided by zero; छेद — denominator; वर्ग — square; स्व — positive; पद — root.

**अनुवादः:** A negative or positive divided by zero has that [zero] as denominator; zero divided by a negative or positive [is zero]. The square of a negative or positive is positive; zero is the root and square of zero.

**भावार्थः / प्रक्रियार्थः:** The zero-denominator expression is retained as a historical textual object, not converted to an infinity, a regular fraction, or another later convention. The nonzero division and square clauses are separable. The compressed ending remains a working translation pending commentary.

**गणितसूत्रम् / derived realization:** a/0 is recorded as a zero-denominator expression; 0/a=0 for a≠0; (−a)²=a².

**उदाहरणम्:** 0/5=0; (−6)²=36. No arithmetic on a/0 in this profile.

**Implementation:** `src/arithmetic.py: square and signed_operation (partial)`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Electronic root-text reading; independent manuscript collation pending.


<a id="general-bss-18-36"></a>
### BSS 18.36 — सङ्क्रमण — sum and difference

**मूलपाठः**

> योगस् अन्तर-युत-हीनस् द्वि-हृतस् सङ्क्रमणम् अन्तर-विभक्तम् वा ।
> वर्ग-अन्तरम् अन्तर-युत-हीनम् द्वि-हृतम् विषम-कर्म ॥

**पदविभाग / पदार्थ (selected):** योग — sum; अन्तर — difference; युत/हीन — augmented/diminished; द्विहृत — halved.

**अनुवादः:** The sum increased and decreased by the difference, each divided by two, gives the transition; alternatively, the difference of squares divided by the difference, augmented and diminished by the difference and halved, is the unequal-quantity procedure.

**भावार्थः / प्रक्रियार्थः:** The first case determines two quantities from their sum and difference. The second first recovers the sum by factoring the difference of squares and requires a nonzero difference. The implementation directly covers the first case.

**गणितसूत्रम् / derived realization:** x=(S+D)/2; y=(S−D)/2. If D≠0, S=(x²−y²)/D.

**उदाहरणम्:** S=14,D=2 gives 8,6. With square difference 28 and D=2, the same sum is recovered.

**Implementation:** `src/algebra.py: sum_difference`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Electronic root-text reading; independent manuscript collation pending.


<a id="general-bss-18-43"></a>
### BSS 18.43 — एकवर्णसमीकरण — equal expressions

**मूलपाठः**

> अव्यक्त-अन्तर-भक्तम् व्यस्तम् रूप-अन्तरम् समे अव्यक्तस् ।
> वर्ग-अव्यक्तास् शोध्यास् यस्मात् रूपाणि तद्-अधस्तात् ॥

**पदविभाग / पदार्थ (selected):** अव्यक्त — unknown quantity; अन्तर — difference; व्यस्त — reversed; रूप — constant; समे — in equality.

**अनुवादः:** In equality the unknown is the reversed difference of constants divided by the difference of unknown [coefficients]. The square and unknown terms are to be subtracted from one [side], and constants from the other.

**भावार्थः / प्रक्रियार्थः:** Only the linear first clause is implemented: moving terms from equal expressions leaves a single coefficient of the unknown. The second clause concerns arranging terms for further equation solving and does not by itself establish the full quadratic procedure.

**गणितसूत्रम् / derived realization:** a x+b=c x+d ⇒ x=(d−b)/(a−c), a≠c.

**उदाहरणम्:** 3x+2=x+10 → x=4. Equal coefficients are explicitly classified.

**Implementation:** `src/algebra.py: linear_equal (first clause)`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/ब्राह्मस्फुटसिद्धान्तः). Devanagari working segmented reading corroborated by the Sanskrit edition transcription; second-clause translation provisional.


<a id="general-baudhss-0-9"></a>
### BaudhSS 0.9 — समचतुरश्रस्याक्ष्णया — doubling a square

**मूलपाठः**

> समचतुरश्रस्याक्ष्णयारज्जुर्द्विस्तावतीं भूमिं करोति ।

**पदविभाग / पदार्थ (selected):** समचतुरश्र — square; अक्ष्णया रज्जु — diagonal cord; द्विस्तावती — twice as much; भूमि — area.

**अनुवादः:** The diagonal cord of a square makes an area twice as large.

**भावार्थः / प्रक्रियार्थः:** Take the cord from one corner to the opposite corner and use it as the side of the new square. The statement describes an area-doubling construction rather than a demand to express the cord as a rational number.

**गणितसूत्रम् / derived realization:** new side²=2a².

**उदाहरणम्:** For side 6, doubled area is 72 square units.

**Implementation:** `src/plane_geometry.py: diagonal_squared(a,a)`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/बौधायनशुल्बसूत्रम्). Numbering follows the electronic witness section 0, sūtra 9; other editions number the opening section differently.

![Technical illustration](../assets/images/rope-geometry.svg)


<a id="general-baudhss-0-12"></a>
### BaudhSS 0.12 — दीर्घचतुरश्रस्याक्ष्णया — rectangle diagonal

**मूलपाठः**

> दीर्घचतुरश्रस्याक्ष्णयारज्जुः पार्श्वमानी तिर्यङ्मानी च यत्पृथग्भूते कुरुतस्तदुभयं करोति ।

**पदविभाग / पदार्थ (selected):** दीर्घचतुरश्र — rectangle; पार्श्वमानी — side-measuring cord; तिर्यङ्मानी — transverse measuring cord; पृथग्भूते — separately.

**अनुवादः:** The diagonal cord of the rectangle produces together what the side-measuring and transverse-measuring cords produce separately.

**भावार्थः / प्रक्रियार्थः:** The areas of squares constructed on the two side cords sum to the area of the square constructed on the diagonal. The squared length is exact without requiring a root approximation.

**गणितसूत्रम् / derived realization:** d²=a²+b².

**उदाहरणम्:** Side cords 3 and 4 give squared diagonal 25; diagonal 5.

**Implementation:** `src/plane_geometry.py: diagonal_squared`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/बौधायनशुल्बसूत्रम्). Electronic witness 0.12; rope construction is the source framing.

![Technical illustration](../assets/images/rope-geometry.svg)


<a id="general-baudhss-1-1"></a>
### BaudhSS 1.1 — नानाचतुरश्रसमास — joining squares

**मूलपाठः**

> नानाचतुरश्रे समस्यन्कनीयसः करण्या वर्षीयसो वृध्रमुल्लिखेत् । वृध्रस्याक्ष्णयारज्जुः समस्तयोः पार्श्वमानी भवति ।

**पदविभाग / पदार्थ (selected):** नानाचतुरश्र — unequal squares; कनीयस् — smaller; वर्षीयस् — larger; अक्ष्णया — diagonal; पार्श्वमानी — side measure.

**अनुवादः:** In combining unequal squares, mark a rectangular strip of the larger using the side of the smaller; the diagonal cord of that rectangle becomes the side of the combined square.

**भावार्थः / प्रक्रियार्थः:** The construction uses the two original sides as perpendicular measures. The diagonal generates a square whose area is the sum. The working translation interprets the marking of the strip in context.

**गणितसूत्रम् / derived realization:** c²=a²+b².

**उदाहरणम्:** Squares of side 5 and 12 combine to a square of side 13.

**Implementation:** `src/plane_geometry.py: joined_square_side_squared`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/बौधायनशुल्बसूत्रम्). Numbering follows the online section 1; direct construction commentary not yet collated.

![Technical illustration](../assets/images/rope-geometry.svg)


<a id="general-baudhss-1-12"></a>
### BaudhSS 1.12 — द्विकरणी — fractional cord approximation

**मूलपाठः**

> प्रमाणं तृतीयेन वर्धयेत्तच्च चतुर्थेनात्मचतुस्त्रिंशोनेन । सविशेषः ।

**पदविभाग / पदार्थ (selected):** प्रमाण — original measure; तृतीय — third; चतुर्थ — fourth; आत्मचतुस्त्रिंशोन — diminished by its own thirty-fourth; सविशेष — with an excess.

**अनुवादः:** Increase the measure by its third, and that by its fourth diminished by its own thirty-fourth. It is with an excess.

**भावार्थः / प्रक्रियार्थः:** The fourth refers to the third part and its own thirty-fourth is removed. This is a finite construction rule for the doubled-square diagonal. Its excess can be established solely by squaring the resulting fraction.

**गणितसूत्रम् / derived realization:** a(1+1/3+1/12−1/408)=577a/408. Since 577²−2×408²=1, its squared excess is a²/408².

**उदाहरणम्:** For a=408, the cord is 577; the target doubled area is 332928, constructed square 332929.

**Implementation:** `src/plane_geometry.py: double_square_side`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/बौधायनशुल्बसूत्रम्). Numbering follows the electronic witness; independent wording also in Apastamba 1.6.

![Technical illustration](../assets/images/rope-geometry.svg)


<a id="general-apastss-1-6"></a>
### ApastSS 1.6 — द्विकरणी — independent cord witness

**मूलपाठः**

> प्रमाणं तृतीयेन वर्धयेत्तच्चतुर्थेनात्मचतुस्त्रिंशोनेन सविशेषः ॥

**पदविभाग / पदार्थ (selected):** प्रमाण — measure; तृतीय — third; चतुर्थ — fourth; सविशेष — with excess.

**अनुवादः:** Increase the measure by one third and that by one fourth diminished by its own thirty-fourth; with an excess.

**भावार्थः / प्रक्रियार्थः:** This witness gives the same arithmetic instruction as the separately recorded Baudhayana passage. It is not merged into that passage or treated as proof of independent historical origin. The same mathematical implementation serves two source references.

**गणितसूत्रम् / derived realization:** a×577/408.

**उदाहरणम्:** a=12 → 577/34; squared excess 1/1156 square units.

**Implementation:** `src/plane_geometry.py: double_square_side`.

**Witness:** [Sanskrit source](https://sa.wikisource.org/wiki/कल्पः/शुल्बसूत्राणि/आपस्तम्बशुल्बसूत्राणि). Electronic witness numbering 1.6; alternate editions subdivide the sūtra differently.

![Technical illustration](../assets/images/rope-geometry.svg)

