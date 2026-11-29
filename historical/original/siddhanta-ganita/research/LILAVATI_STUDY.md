# लीलावती — systematic mathematical study

**Siddhanta Ganita v1 — mathematics-first supplement.** This is a subject survey of the treatise and detailed study of 20 additional passage groups; it is not a full verse-by-verse edition of the entire treatise. The previous 18 LIL loci are retained independently in [ADVANCED_MATHEMATICS.md](ADVANCED_MATHEMATICS.md). Some of the new groups span more than one numbered verse; numbers restart in the geometry section. Count groups, not individual ślokas. No modern mathematical source determines the original rules. English translations and algebraic representations below are editorial reconstructions from the Sanskrit, not quotation from an existing translation.

## Subject coverage and next gates

The section headings were surveyed in the Sanskrit electronic witness. This matrix identifies research areas, not a claim to have transcribed every verse. Prior implementations may be from other works; cross-source collation remains separate.

| Section | Covered in this pass or earlier | Remaining |
|---|---|---|
| परिभाषा and संख्या | Decimal place values in AB; LIL unit/number headings located | LIL-specific units, alternate lists and interpolated later units |
| परिकर्म | Square offset, prior arithmetic and native roots | All LIL multiplication/division layouts and root variants |
| भिन्नपरिकर्म | Self-share addition/subtraction and prior fraction operations | Full mixed/nested fractions, independent LIL fractional powers |
| शून्यपरिकर्म | Root-text section located; prior BSS profile separate | LIL zero rules and precise symbolic treatment |
| व्यस्तविधि, इष्टकर्म, शेषजाति | Inversion and proportional trial | All examples, nonproportional cases and remaining-portion problems |
| संक्रमण, वर्गकर्म, मूलगुणक | Difference reconstruction, root equation | Remaining special square constructions and mixed-root equations |
| त्रैराशिक, पञ्चराशिकादि | Direct/inverse and compound proportionality | Exchange and all higher-order historical layouts |
| मिश्रव्यवहार | Allocation, filling and two-grade mixing | Interest, equal-profit capital, exchange, gem and other alloy rules |
| छन्दश्चिति | Prior choice/counting kernels from other sources | Independent LIL 47–49 collation and examples |
| श्रेढी | Progressions and successive accumulations | Inverse count and other special series examples |
| क्षेत्रव्यवहार | Triangle construction, measurement and quadrilateral warning | All field configurations, polygon constants, diagonals and सूचीक्षेत्र |
| वृत्तव्यवहार | Prior circumference, sphere and chords; direct rough chord | Arc inversion, alternate formulas, full example collation |
| खात | Linearly varying rectangular excavation | Irregular mean-measure rule and all examples |
| चिति | Prior volume/brick count | Courses and varied constructions |
| क्रकच | Section located | Sawing rules and historical unit conventions |
| राशि | Section located | Heap measurements and material-specific profiles |
| छाया | Lamp and shadow | Two-position measurement and other source rules |
| कुट्टक | Prior five-locus quotient method | Remaining alternative LIL procedures |
| अङ्कपाश | Prior arrangements, repeated digits, digit sums | Additional examples and independent witnesses |

## Source and chronology policy

- [LIL-W3: लीलावती ३](https://sa.wikisource.org/wiki/लीलावती_३) supplies the public-domain root Sanskrit; punctuation and uncertain online readings are retained, not silently harmonized.
- [LIL-UOH: University of Hyderabad typed edition](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html) contains the second half beginning with क्षेत्रव्यवहार. Numbering differs: triangle construction 147; triangle measurement 165–166; direct chord 210 and example 211; excavation rule through 217. Its बुद्धिविलासिनी and लीलावतीविवरण layers are **not** adopted as authorities. Cross-checks here use root verses/examples only.
- [LIL-W1938: 1938 edited Sanskrit edition](https://sa.wikisource.org/wiki/लीलावती) supplies a supplementary subject index and electronic root readings; modern editorial explanations are reference only.
- [Catalogue record 13484](https://www.wisdomlib.org/history/compilation/catalogue-sanskrit-manuscripts-madras/ocr/1537598/111) identifies नारायण's कर्मप्रदीपिका commentary, beginning folio 60a of manuscript 13386. Composition date and exact target passages not yet verified. Catalogue discovery is not a direct folio examination.
- [National Mission for Manuscripts publication, colophon citation](https://namami.gov.in/sites/default/files/Prakshika/Ganitmrtalahari%20%2803.02.2021%29_0.pdf) records गणेश's बुद्धिविलासिनी at Śaka 1467 (1545 CE); date metadata only, not textual authority. It is on hold (1500–1600), not eligible pre-1500 evidence. UoH's other commentary is also excluded pending exact identity and dating. Modern editor and post-1600 sources are reference only.
- Candidate acquisitions: कर्मप्रदीपिका (नारायण), गणितामृतसागरी (गङ्गाधर) and early परमेश्वर commentary if verified. None has been accepted as a new direct witness in this pass.

## Detailed passage study


<a id="lil-study-parikarma-9"></a>
### parikarma 9 — वर्ग — square by chosen offset

**मूलपाठः — electronic witness, local numbering:**

> खण्डद्वयस्याभिहतिर्द्विनिघ्नी तत् खण्डवर्गैक्ययुता कृतिर्वा ।  
> इष्टोनयुग्राशिवधः कृतिः स्यादिष्टस्य वर्गेण समन्वितो वा ।।९।।  

**पदविभाग / पदार्थ (selected):** खण्डद्वय — two parts; अभिहति — product; इष्ट — chosen offset; कृति — square

**अनुवादः:** Twice the product of the two parts, added to their squared sum, gives the square. Or multiply the quantity diminished and increased by a chosen amount and add the square of that amount.

**भावार्थः / उपपत्तिः:** If a number is split into parts u and v, its square comprises their two squares and two equal rectangles. The second instruction avoids squaring a difficult number directly, by choosing a convenient offset.

**गणितसूत्रम् — reconstructed notation:** `(u+v)^2=u^2+2uv+v^2; n²=(n−e)(n+e)+e²`

**उदाहरणम्:** 297²=294×300+9=88209.

**गणनाविधि / implementation:** `square_shift`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, parikarma 9](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-fractions-17-18"></a>
### fractions 17–18 — भागानुबन्ध / भागापवाह

**मूलपाठः — electronic witness, local numbering:**

> छेदघ्नरूपेषु लवा धनर्णमेकस्य भागा अधिकोनकाश्चेत् ।।१७।।  
> स्वांशाधिकोनः खलु यत्र तत्र भागानुबन्धे च लवापवाहे ।  
> तलस्थहारेण हरं निहन्यात् स्वांशाधिकोनेन तु तेन भागान् ।।१८।।  

**पदविभाग / पदार्थ (selected):** लव — numerator or fractional share; छेद — denominator; स्वांश — own share; अधिक/ऊन — increased/decreased

**अनुवादः:** For a unit increased or diminished by fractions, combine the numerator with the denominator as appropriate. Where a quantity is increased or diminished by its own fraction, multiply the denominator by the lower denominator and the numerator by that denominator increased or decreased by its numerator.

**भावार्थः / उपपत्तिः:** The self-share case multiplies the present quantity, not its original whole, by a signed fraction increment. Nested shares must be applied in their specified order. The first clause also covers mixed-unit representation; this API handles only the self-share clause.

**गणितसूत्रम् — reconstructed notation:** `v=a/b; share=c/d; v_new=a(d+c)/(bd) with signed c`

**उदाहरणम्:** A quarter increased by its third becomes 1/3; then increased by its half becomes 1/2.

**गणनाविधि / implementation:** `fraction_adjust`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, fractions 17–18](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-reverse-23-24"></a>
### reverse 23–24 — व्यस्तविधि — inverse operations

**मूलपाठः — electronic witness, local numbering:**

> छेदं गुणं गुणं च्छेदं वर्गं मूलं पदं कृतिम् ।  
> ऋणं स्वं स्वमृणं कुर्याद् दृश्ये राशिप्रसिद्धये ।।२३।।  
> अथ स्वांशाधिको ने तु लवाढ्योनो हरो हरः ।  
> अंशस्त्वविकृतस्तत्र विलोमे शेषमुक्तवत् ।।२४।।  

**पदविभाग / पदार्थ (selected):** व्यस्त/विलोम — reverse; दृश्य — observed result; छेद — divisor; गुण — multiplier; पद — root; स्वांश — own fraction

**अनुवादः:** Make division multiplication, multiplication division, square root and root square, negative positive and positive negative, to recover the quantity from the observed result. For its own fractional increase or decrease, use the denominator augmented or diminished by the numerator, with the numerator otherwise unchanged in the reverse procedure.

**भावार्थः / उपपत्तिः:** Undo the latest operation first. For a self-share, the forward factor (d+c)/d is inverted to d/(d+c). Square inversion requires selecting a branch; the executable magnitude profile assumes a nonnegative intermediate and an exact rational root.

**गणितसूत्रम् — reconstructed notation:** `v←v−a, v+a, v/a, va, √v, v² or v/(1+c/d), according to the forward operation`

**उदाहरणम्:** Forward 5×3+2=17; square gives 289. Reverse 289→17→15→5.

**गणनाविधि / implementation:** `reverse_operations`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, reverse 23–24](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

![व्यस्तविधि — inverse operations](../assets/images/lilavati-reverse.svg)

<a id="lil-study-ishta-25"></a>
### ishta 25 — इष्टकर्म — chosen trial

**मूलपाठः — electronic witness, local numbering:**

> उद्देशकालापवदिष्टराशिः क्षुण्णो हृतोंऽशै रहितो युतो वा ।  
> इष्टाहतं दृष्टमनेन भक्तं राशिर्भवेत् प्रोक्तमितीष्टकर्म ।।२५।।  

**पदविभाग / पदार्थ (selected):** इष्टराशि — chosen quantity; दृष्ट — observed; हृत — divided; भक्त — divided

**अनुवादः:** Apply the stated operations to a chosen quantity; multiply the observed result by the chosen quantity and divide by its computed result to obtain the quantity.

**भावार्थः / उपपत्तिः:** The trial and the unknown must undergo the same homogeneous operation. If a trial x0 yields y0, the same scaling factor takes y0 to the observed y and x0 to the required x. This is not a universal solver for nonproportional operations.

**गणितसूत्रम् — reconstructed notation:** `x=x0 y/y0`

**उदाहरणम्:** Trial 6 yields 15; observed 35 gives 6×35/15=14.

**गणनाविधि / implementation:** `ishta_scale`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, ishta 25](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-sankramana-26"></a>
### sankramana 26 — वर्गसंक्रमण — recover from differences

**मूलपाठः — electronic witness, local numbering:**

> वर्गान्तरं राशिवियोगभक्तं योगस्तः प्रोक्तवदेव राशी ॥२६॥  

**पदविभाग / पदार्थ (selected):** वर्गान्तर — difference of squares; वियोग — difference; योग — sum

**अनुवादः:** Divide the difference of the squares by the difference of the quantities to get their sum; thereafter obtain the quantities as previously stated.

**भावार्थः / उपपत्तिः:** The immediately preceding संक्रमण rule splits sum and difference into two halves. This is a factor identity and a reconstruction rule, not a claim that it explicitly generates primes. The witness has योगस्तः, retained as printed online; the reading of that connective is provisional.

**गणितसूत्रम् — reconstructed notation:** `s=(a²−b²)/d; a=(s+d)/2; b=(s−d)/2`

**उदाहरणम्:** Original numerical example: difference 8, square difference 400 → sum 50 → 29 and 21.

**गणनाविधि / implementation:** `square_difference_pair`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, sankramana 26](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-mulagunaka-31"></a>
### mulagunaka 31 — मूलगुणक — quantity and its root

**मूलपाठः — electronic witness, local numbering:**

> गुणघ्नमूलोनयुतस्य राशेर्दृष्टस्य युक्तस्य गुणार्द्धकृत्या ।  
> मूलं गुणार्द्धेन युतं विहीनं वर्गीकृतं प्रोष्टुरभीष्टराशिः ॥३१॥  

**पदविभाग / पदार्थ (selected):** गुणघ्नमूल — multiplied root; गुणार्द्ध — half coefficient; वर्गीकृत — squared

**अनुवादः:** Add the square of half the multiplier to the observed quantity formed by adding or subtracting the multiplied root. Extract the root, increase or diminish it by half the multiplier as appropriate, and square to obtain the required quantity.

**भावार्थः / उपपत्तिः:** Write u=√x as a nonnegative quantity. Completing the square in u produces the stated rule. Signed coefficients and multiple admissible roots are handled explicitly by the implementation; the spelling प्रोष्टु is retained from the witness, not silently amended.

**गणितसूत्रम् — reconstructed notation:** `u²+cu=v; (u+c/2)²=v+c²/4; x=u²`

**उदाहरणम्:** The adjacent example gives x+9√x=1240. Add (9/2)² to get 5041/4; its root is 71/2. Subtract 9/2 to get 31; x=961.

**गणनाविधि / implementation:** `root_quantity_solutions`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, mulagunaka 31](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-proportion-33"></a>
### proportion 33 — त्रैराशिक — three quantities

**मूलपाठः — electronic witness, local numbering:**

> प्रमाणमिच्छा च समानजातौ  
> आद्यन्तयोः तत्फलमन्यजातिः ।  
> मध्ये तदिच्छाहतमाद्य हृत्स्या-  
> दिच्छाफलं व्यस्तविधिर्विलोमे ।।३३।।  

**पदविभाग / पदार्थ (selected):** प्रमाण — reference measure; इच्छा — desired measure; फल — result; समानजाति — same kind

**अनुवादः:** The reference and desired quantities of the same kind occupy the first and last positions; their result, of another kind, stands in the middle. Multiply it by the desired quantity and divide by the reference to obtain the desired result. Reverse the procedure in the inverse case.

**भावार्थः / उपपत्तिः:** The arrangement prevents mixing incompatible quantities. A constant ratio is required for the direct case, and a constant product for the inverse case. The prior AB proportional function already covers the direct rule.

**गणितसूत्रम् — reconstructed notation:** `f_new=f×i/p; inverse f_new=f×p/i`

**उदाहरणम्:** Reference 7 measures gives 100 units; inverse with measure 5 gives 140 units.

**गणनाविधि / implementation:** `inverse_proportion`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, proportion 33](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-proportion-34"></a>
### proportion 34 — व्यस्तत्रैराशिक — inverse proportion

**मूलपाठः — electronic witness, local numbering:**

> इच्छावृद्धौ फले ह्रासो ह्रासे वृद्धिश्च जायते ।  
> व्यस्तं त्रैराशिकं तत्र ज्ञेयं गणितकोविदैः ॥३४॥  

**पदविभाग / पदार्थ (selected):** वृद्धि — increase; ह्रास — decrease; व्यस्त — inverse

**अनुवादः:** Where an increase in the desired quantity produces a decrease in the result, and a decrease produces an increase, the inverse rule of three is to be understood.

**भावार्थः / उपपत्तिः:** The rule concerns inverse proportionality in the specified problem class; decreasing behavior alone does not establish constant product for arbitrary functions. With fixed total quantity, number of containers is inversely proportional to capacity.

**गणितसूत्रम् — reconstructed notation:** `p f=i f_new`

**उदाहरणम्:** 100 containers of capacity 7 hold the same quantity as 140 of capacity 5 (700 units).

**गणनाविधि / implementation:** `inverse_proportion`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, proportion 34](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-proportion-35"></a>
### proportion 35 — पञ्चराशिकादि — compound proportion

**मूलपाठः — electronic witness, local numbering:**

> पञ्चसप्तनवराशिकादिकेऽन्योऽन्यपक्षनयनं फलच्छिदाम् ।  
> संविधाय बहुराशिजे वधे स्वल्पराशिवधभाजिते फलम् ॥३५॥  

**पदविभाग / पदार्थ (selected):** पञ्च/सप्त/नव — five/seven/nine quantities; पक्ष — side of setup; वध — product; फलच्छिद् — result divisors

**अनुवादः:** In rules with five, seven, nine and other quantities, transfer the result denominators to the opposite sides as prescribed, then divide the product of the more numerous side by that of the less numerous side to obtain the result.

**भावार्थः / उपपत्तिः:** The compound calculation is multiplication of several properly arranged ratios. The source arrangement is reconstructed in the API through explicitly declared direct and inverse pairs; it is not assumed every ratio points in the same direction.

**गणितसूत्रम् — reconstructed notation:** `f_new=f×Π(i/p)direct×Π(p/i)inverse`

**उदाहरणम्:** The adjacent example: 5 interest units on 100 for one month; on 16 for twelve months gives 5×16/100×12=48/5. This is a proportional, not compound-interest, example.

**गणनाविधि / implementation:** `compound_proportion`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, proportion 35](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-mishra-unnumbered-after-36"></a>
### mishra unnumbered-after-36 — प्रक्षेपक — proportional allocation

**मूलपाठः — electronic witness, local numbering:**

> प्रक्षेपका मिश्रहता विभक्ताः प्रक्षेपयोगेन पृथक् फलानि ।  

**पदविभाग / पदार्थ (selected):** प्रक्षेपक — contributed weight; मिश्र — combined quantity; योग — sum; पृथक् — separately

**अनुवादः:** Multiply the contributions by the combined quantity and divide by their sum to obtain the individual results.

**भावार्थः / उपपत्तिः:** Each share is a contribution-weighted fraction of the total. For nonnegative contributions the shares remain nonnegative and add back to the total. Distinguish allocation of total holdings from allocation of profit alone.

**गणितसूत्रम् — reconstructed notation:** `s_i=T w_i/Σw`

**उदाहरणम्:** Original example contributions 51, 68, 85 and total 300 give 75, 100, 125; gains are 24, 32, 40.

**गणनाविधि / implementation:** `allocate_proportion`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, mishra unnumbered-after-36](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-mishra-40"></a>
### mishra 40 — वापीपरिपूर्ति — simultaneous filling

**मूलपाठः — electronic witness, local numbering:**

> भजेच्छिदोंऽशैरथ तैर्विमिश्रै रूपं भजेत् स्यात् परिपूर्तिकालः ॥४०॥  

**पदविभाग / पदार्थ (selected):** छिद् — denominators; अंश — numerators; विमिश्र — combined; रूप — unit; परिपूर्तिकाल — time to fill

**अनुवादः:** Divide the denominators by the numerators [to obtain the component rates], and divide unity by their combined value to obtain the filling time.

**भावार्थः / उपपत्तिः:** Represent each time by its reciprocal full-vessel rate; add the rates, then invert. The original example gives a day, half day, third day and sixth day. Constant simultaneous positive rates are the problem assumptions.

**गणितसूत्रम् — reconstructed notation:** `T=1/(Σ1/t_i)`

**उदाहरणम्:** Rates 1,2,3,6 vessels per day sum to 12; combined time 1/12 day.

**गणनाविधि / implementation:** `filling_time`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, mishra 40](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-suvarna-46"></a>
### suvarna 46 — सुवर्ण — mixing two grades

**मूलपाठः — electronic witness, local numbering:**

> साध्येनोनोऽनल्पवर्णो विधेयः साध्यो वर्णः स्वल्पवर्णोनितश्च ।  
> इष्टक्षुण्णो शेषके स्वर्णमाने स्यातां स्वल्पाऽनल्पयोर्वर्णयोस्ते ॥४६॥  

**पदविभाग / पदार्थ (selected):** वर्ण — grade; साध्य — desired; स्वल्प/अनल्प — lower/higher; शेष — differences

**अनुवादः:** Diminish the higher grade by the desired grade, and the desired grade by the lower grade. Multiply the two remainders by a chosen factor to obtain the respective amounts of the lower and higher grades.

**भावार्थः / उपपत्तिः:** The two weighted deviations cancel around the desired grade: the excess on one side equals the deficit on the other. A common scaling determines the total amount. This assumes consistent grade units and additive quantities.

**गणितसूत्रम् — reconstructed notation:** `w_low:w_high=(high−target):(target−low)`

**उदाहरणम्:** Grades 10,16 with target 12 give 4:2; for total 30 choose 20 and 10. Weighted grade=(200+160)/30=12.

**गणनाविधि / implementation:** `alloy_ratio; allocate_proportion`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, suvarna 46](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-shredhi-50"></a>
### shredhi 50 — सङ्कलितैक्य — sum of successive sums

**मूलपाठः — electronic witness, local numbering:**

> सैकपदघ्नपदार्द्धमथैकाद्यङ्कयुतिः किल संकलिताख्या ।  
> सा द्वियुतेन पदेन विनिघ्नी स्यात् त्रिहृता खलु संकलितैक्यम् ॥५०॥  

**पदविभाग / पदार्थ (selected):** पद — count; सङ्कलित — accumulation; सङ्कलितैक्य — sum of accumulations

**अनुवादः:** Half the number of terms multiplied by that number increased by one is the sum of the integers beginning with one. Multiply this by the number of terms increased by two and divide by three to obtain the sum of such sums.

**भावार्थः / उपपत्तिः:** Each earlier integer occurs in several partial sums. The second rule sums the triangular accumulations, not the squares themselves and not prime numbers. Its first difference is the triangular sum.

**गणितसूत्रम् — reconstructed notation:** `S=n(n+1)/2; A=S(n+2)/3`

**उदाहरणम्:** n=9 gives S=45 and A=165. A(n)−A(n−1)=S(n).

**गणनाविधि / implementation:** `accumulated_sums`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, shredhi 50](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-kshetra-7"></a>
### kshetra 7 — जात्यत्रिभुज — construction of three sides

**मूलपाठः — electronic witness, local numbering:**

> इष्टयोराहतिर्द्विघ्नो कोटिर्वर्गान्तरं भुजः ।  
> कृतियोगस्तयोरेवं कर्णश्चाकरणीगतः ॥७॥  

**पदविभाग / पदार्थ (selected):** इष्ट — chosen values; कोटि — perpendicular; भुजा — side; कर्ण — diagonal; अकरणीगत — not requiring an irrational root

**अनुवादः:** Twice the product of two chosen quantities is the perpendicular, their difference of squares is the base, and their sum of squares the hypotenuse, free from a root expression.

**भावार्थः / उपपत्तिः:** Choose p>q>0. Expanding the two squares of the first two sides cancels the opposing product terms, leaving the square of the third. This is an independent triangle construction rule; no primitivity or unique enumeration is asserted. UoH local verse 147 corroborates the locus.

**गणितसूत्रम् — reconstructed notation:** `(2pq)²+(p²−q²)²=(p²+q²)²`

**उदाहरणम्:** p=3, q=2 gives sides 12,5,13.

**गणनाविधि / implementation:** `right_triangle`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, kshetra 7](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

<a id="lil-study-kshetra-16-17"></a>
### kshetra 16–17 — आबाधा / लम्ब — triangle measurement

**मूलपाठः — electronic witness, local numbering:**

> त्रिभुजे भुजयोर्योगस्तदन्तरगुणे भुवा हृतो लब्ध्वा ।  
> द्विष्ठा भूरूनयुता दलिताबाधे तयोः स्याताम् ॥१६॥  
> स्वाबाधा-भुजकृत्यारन्तरमूलं प्रजायते लम्बः ।  
> लम्बगुणं भूम्यर्द्धं स्पष्टं त्रिभुजे फलं भवति ॥१७॥  

**पदविभाग / पदार्थ (selected):** आबाधा — base segments; भू — base; लम्ब — altitude; फल — area

**अनुवादः:** Divide the product of the sum and difference of the two sides by the base. Diminish and increase the base by that quantity and halve to obtain the two base segments. Extract the root of the difference of the squared side and its squared segment to obtain altitude. Half the base times altitude is the exact triangular area.

**भावार्थः / उपपत्तिः:** The difference between the two side squares equals the difference between the squared base segments because their altitude is common. Signed segments allow an altitude outside the base. A strict triangle inequality is necessary.

**गणितसूत्रम् — reconstructed notation:** `x=(b²+l²−r²)/(2b); y=b−x; h²=l²−x²; area²=b²h²/4`

**उदाहरणम्:** Base 14, other sides 13 and 15 → segments 5 and 9, altitude 12, area 84. UoH 165–167 includes the same example.

**गणनाविधि / implementation:** `triangle_measure`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, kshetra 16–17](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

![आबाधा / लम्ब — triangle measurement](../assets/images/lilavati-triangle.svg)

<a id="lil-study-kshetra-18-19"></a>
### kshetra 18–19 — चतुर्भुज — limit of side-only area rules

**मूलपाठः — electronic witness, local numbering:**

> सर्व्वदोर्युतिदलं चतुःस्थितं बाहुभिर्विरहितं च तद्बधात् ।  
> मूलमस्फुटफलं चतुर्भुजे स्पष्टमेवमुदितं त्रिबाहुके ॥१८॥  
> चतुर्भुजस्याऽनियतौ हि कर्णौ  
> कथं ततोऽस्मिन् नियतं फलं स्यात् ।  
> प्रसाधितौ तच्छ्रवणौ यदाद्यैः  
> स्वकल्पितौ तावितरत्र न स्तः ॥१९॥  

**पदविभाग / पदार्थ (selected):** अस्फुट — not exact/determinate; स्पष्ट — exact; अनियत — not fixed; कर्ण — diagonal

**अनुवादः:** Take half the sum of all sides, subtract each side separately and extract the root of the product. This gives an inexact area for a quadrilateral but an exact one for a triangle. Since the diagonals of a quadrilateral are not fixed, how could its area be fixed? Diagonals established by earlier rules are chosen and need not occur in another figure.

**भावार्थः / उपपत्तिः:** The text itself distinguishes the determined triangle from a quadrilateral with unspecified shape. Do not present a four-side formula as universal. For a triangle the fourth side can be set to zero in the four-factor expression. The software uses the altitude rule, not an unconstrained quadrilateral-area API.

**गणितसूत्रम् — reconstructed notation:** `Triangle: A²=s(s−a)(s−b)(s−c), derived with fourth side zero; general quadrilateral: underdetermined`

**उदाहरणम्:** Four sides all 5: a square area 25, a rhombus with height 3 area 15. Both have identical side lengths; different diagonals and areas.

**गणनाविधि / implementation:** `No general quadrilateral area API; triangle_measure for triangle only.`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, kshetra 18–19](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

![चतुर्भुज — limit of side-only area rules](../assets/images/lilavati-quadrilateral.svg)

<a id="lil-study-kshetra-47-arc-rule"></a>
### kshetra 47 (arc rule) — स्थूलजीवा — direct approximate chord

**मूलपाठः — electronic witness, local numbering:**

> चापोननिघ्नपरिधिः प्रथमाह्वयः स्यात्  
> पञ्चाहतः परिधिवर्गचतुर्थभागः ।  
> आद्योनितेन खलु तेन भजेच्चतुर्घ्न-  
> व्यासाहतं प्रथममाप्तमिह ज्यका स्यात् ॥४७॥  

**पदविभाग / पदार्थ (selected):** चाप — arc; परिधि — circumference; प्रथम — initial product; व्यास — diameter; जीवा — full chord in this procedure

**अनुवादः:** Form the initial product of the arc and the circumference diminished by that arc. Multiply a quarter of the squared circumference by five, subtract the initial product, and divide four times the diameter times the initial product by the result to obtain the chord.

**भावार्थः / उपपत्तिः:** The heading calls this a rough chord procedure. A full-circle arc a has complement C−a, giving identical products; at the semicircle the result equals the diameter. The formula is an independent profile and must not replace the canonical half-chord table. The compact first compound is read in light of the whole rule and the following example; UoH 210 supplies a second root locus and 211 an example (later commentaries on that page are excluded as authority).

**गणितसूत्रम् — reconstructed notation:** `P=a(C−a); chord=4DP/(5C²/4−P)`

**उदाहरणम्:** Using the adjacent example scale C=18, D=240, a=1: P=17, denominator 388, numerator 16320, result 4080/97≈42.0619. At a=9 the chord is 240.

**गणनाविधि / implementation:** `approximate_chord`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, kshetra 47 (arc rule)](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

![स्थूलजीवा — direct approximate chord](../assets/images/lilavati-chord.svg)

<a id="lil-study-khata-50-51"></a>
### khata 50–51 — खात — excavation and pointed volume

**मूलपाठः — electronic witness, local numbering:**

> मुखज-तलज-तद्युतिज-क्षेत्रफलैक्यं हृतं षड्भिः ॥५०॥  
> क्षेत्रफलं सममेतद् वेधगुणं घनफलं स्पष्टम् ।  
> समखातफलत्यंशः सूचीखाते फलं भवति ॥५१॥  

**पदविभाग / पदार्थ (selected):** मुख — top; तल — bottom; वेध — depth; घनफल — volume; सूची — pointed excavation

**अनुवादः:** Add the areas formed from the mouth, bottom and their combined dimensions, divide by six and multiply by depth to obtain the volume. A pointed excavation has one third the corresponding uniform volume.

**भावार्थः / उपपत्तिः:** For rectangular parallel faces, the area formed from the summed lengths and widths is four times the midpoint area when dimensions vary linearly. Expanding the stated sum proves the one-third limit when the lower face collapses to a point. Arbitrary curved or irregular sections are not established by this rule. The electronic त्यंशः is retained; context indicates one third, corroborated by the numerical example and UoH 217 root passage.

**गणितसूत्रम् — reconstructed notation:** `V=h[wl+uv+(w+u)(l+v)]/6`

**उदाहरणम्:** Source example: top 10×12, bottom 5×6, depth 7 → 7(120+30+270)/6=490. Pointed 12×12, depth 9 gives 432.

**गणनाविधि / implementation:** `excavation_volume`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, khata 50–51](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

![खात — excavation and pointed volume](../assets/images/lilavati-excavation.svg)

<a id="lil-study-chaya-unnumbered-before-59"></a>
### chaya unnumbered-before-59 — छाया — lamp shadow

**मूलपाठः — electronic witness, local numbering:**

> शङ्कुः प्रदीपतल-शङ्कुतलान्तरघ्नः  
> छाया भवेद् विनरदीपशिखौच्य भक्तः ।  

**पदविभाग / पदार्थ (selected):** शङ्कु — gnomon; प्रदीप — lamp; तलान्तर — ground separation; छाया — shadow; औच्य — height

**अनुवादः:** Multiply the gnomon height by the ground distance from lamp to gnomon, and divide by the lamp height diminished by the gnomon height to obtain the shadow.

**भावार्थः / उपपत्तिः:** The upper line of sight gives two triangles with equal slope. On level ground, lamp height must exceed gnomon height for a finite shadow extending away from the lamp. This is a local artificial-light construction, not an astronomical solar model.

**गणितसूत्रम् — reconstructed notation:** `s=h d/(H−h)`

**उदाहरणम्:** Gnomon height 1, lamp height 7/2, separation 3: s=6/5 in the same unit.

**गणनाविधि / implementation:** `lamp_shadow`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, chaya unnumbered-before-59](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

![छाया — lamp shadow](../assets/images/lilavati-lamp.svg)

<a id="lil-study-chaya-59"></a>
### chaya 59 — दीपौच्च — recover lamp height

**मूलपाठः — electronic witness, local numbering:**

> छायाहृते तु नरदीपतलान्तरघ्ने  
> शङ्कौ भवेन्नरयुते खलु दीपकौच्च्यम् ॥५९॥  

**पदविभाग / पदार्थ (selected):** छायाहृत — divided by shadow; नर — gnomon; दीपतलान्तर — distance to lamp base; दीपकौच्च्य — lamp height

**अनुवादः:** Multiply the gnomon by the distance from its base to the lamp, divide by its shadow, and add the gnomon height to obtain the lamp height.

**भावार्थः / उपपत्तिः:** This is the exact inverse of the preceding rule when the distance and shadow are positive. It demonstrates measurement from a known reference without requiring trigonometric functions.

**गणितसूत्रम् — reconstructed notation:** `H=h+h d/s`

**उदाहरणम्:** h=1, d=3, s=6/5 → H=7/2.

**गणनाविधि / implementation:** `lamp_height`; see [documented module](../src/lilavati_procedures.py) and [tests](../tests/test_lilavati_procedures.py).

**Evidence:** [LIL-W3, chaya 59](https://sa.wikisource.org/wiki/लीलावती_३); working root-text transcription and independent translation, not manuscript-verified. No eligible commentary newly collated.

![दीपौच्च — recover lamp height](../assets/images/lilavati-lamp.svg)

## Independent native profile comparison

For the original 3438-radius scale and 21600-unit circumference, input the doubled arc `2A` to the LIL full-chord procedure, divide the output by two, and compare it against the independent SS table. This comparison is an editorial common-scale exercise, not an assertion that the two texts share a single mandated approximation.

| कला A | SS table | LIL half-chord | LIL − SS |
|---:|---:|---:|---:|
| 0 | 0 | 0.000000 | +0.000000 |
| 225 | 225 | 228.148253 | +3.148253 |
| 450 | 449 | 453.796270 | +4.796270 |
| 675 | 671 | 676.327869 | +5.327869 |
| 900 | 890 | 895.100592 | +5.100592 |
| 1125 | 1105 | 1109.448405 | +4.448405 |
| 1350 | 1315 | 1318.684932 | +3.684932 |
| 1575 | 1520 | 1522.107212 | +2.107212 |
| 1800 | 1719 | 1719.000000 | +0.000000 |
| 2025 | 1910 | 1908.640569 | -1.359431 |
| 2250 | 2093 | 2090.304000 | -2.696000 |
| 2475 | 2267 | 2263.268904 | -3.731096 |
| 2700 | 2431 | 2426.823529 | -4.176471 |
| 2925 | 2585 | 2580.272165 | -4.727835 |
| 3150 | 2728 | 2722.941764 | -5.058236 |
| 3375 | 2859 | 2854.188679 | -4.811321 |
| 3600 | 2978 | 2973.405405 | -4.594595 |
| 3825 | 3084 | 3080.027199 | -3.972801 |
| 4050 | 3177 | 3173.538462 | -3.461538 |
| 4275 | 3256 | 3253.478746 | -2.521254 |
| 4500 | 3321 | 3319.448276 | -1.551724 |
| 4725 | 3372 | 3371.112840 | -0.887160 |
| 4950 | 3409 | 3408.207972 | -0.792028 |
| 5175 | 3431 | 3430.542299 | -0.457701 |
| 5400 | 3438 | 3438.000000 | +0.000000 |

Largest absolute difference at the 25 nodes: **5.327869** scaled units at 675 कला. The zero and quadrant endpoints agree exactly. Neither textual profile is overwritten.

[Exact fractional comparison CSV](../data/lilavati_chord_comparison.csv).

[Separate commentary candidate register](../data/lilavati_commentary_registry.csv).

## Research completion ledger

[Research and completion ledger](lilavati/LILAVATI_LEDGER.md) — 272 numbered reference slots, existing passage-group crosswalk, subject backlog, examples, and evidence-gated milestones. The machine-readable ledger is the source of truth.


## Opening reference audit

[Opening loci 1–54](lilavati/OPENING_LOCUS_AUDIT.md) · [Source acquisition and direct manuscript evidence](lilavati/SOURCE_ACQUISITION_AUDIT.md) · [Completion ledger](lilavati/LILAVATI_LEDGER.md).


## Subsequent research cycles

[Continuous-number research index](lilavati/RESEARCH_CYCLE_INDEX.md) · [Implemented formula supplement](../docs/LILAVATI_CYCLE_FORMULAS.md) · [Historical ledger](lilavati/LILAVATI_LEDGER.md). Later work remains a separate evidence layer; not all root verses have been completely translated, proofread or collated.


## Cycle 08 research

[Loci 127–136 and 216–222, exact numerical examples and native implementations](lilavati/LILAVATI_CYCLE_08.md).
