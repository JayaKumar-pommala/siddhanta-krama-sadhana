# सिद्धान्त गणित — expanded mathematical astronomy

**v1 research supplement | 2026-11-26**

This supplement extends the original 34-locus baseline (now included in the [102-locus consolidated anthology](SANSKRIT_VERSES.md)) across the eight previously pending domains. It is a bounded first implementation of the selected procedures, not a complete edition of सूर्यसिद्धान्त or a predictive ephemeris. Sanskrit root text is primary; pre-1500 CE commentary is eligible supplementary evidence. The interval 1500–1600 CE (including boundary years) and uncertain dates are held; post-1600 commentary is reference only. Modern units, concepts, formulas and models are for comparison or independent validation only. No modern astronomical formula establishes or interprets a native rule. Algebraic notation below is a transcription of native arithmetic or an explicitly labelled derived construction. The canonical table is unchanged. This is a standalone mathematical library.

**Evidence labels:** T = rule stated in Sanskrit; D = arithmetic or geometrical derivation from stated rules; E = explicit software convention; P = provisional reading; H = held pending evidence. Electronic root-text witness, printed commentary, OCR and directly examined manuscript folio are distinct categories. The Sanskrit below is a selected electronic witness in Devanagari, with straightforward spacing/sandhi normalization for readability. It is not a diplomatic manuscript transcription. A broken OCR token is explicitly marked where retained. No modern translation is used as textual authority.

## 1. Source register

The chapter links below contain the electronic Sanskrit passages consulted. These are not independent handwritten witnesses; multiple websites may reproduce the same digital text. Verse numbers follow the linked Wikisource chapter numbering, not every printed edition.

| ID | Root-text chapter | Source |
|---|---|---|
| SS1 | मध्यमाधिकारः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_मध्यमाधिकारः) |
| SS2 | स्पष्टाधिकारः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_स्पष्टाधिकारः) |
| SS3 | त्रिप्रश्नाधिकारः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_त्रिप्रश्नाधिकारः) |
| SS4 | चन्द्रग्रहणाधिकारः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_चन्द्रग्रहणाधिकारः) |
| SS5 | सूर्यग्रहणाधिकारः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_सूर्यग्रहणाधिकारः) |
| SS6 | छेद्यकाधिकारः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_छेद्यकाधिकारः) |
| SS9 | उदयास्ताधिकारः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_उदयास्ताधिकारः) |
| SS12 | भूगोलाध्यायः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_भूगोलाध्यायः) |
| SS13 | ज्यौतिषोपनिषदध्यायः | [Sanskrit text](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_ज्यौतिषोपनिषदध्यायः) |
| V3 | त्रिप्रश्नाधिकारः | [Second electronic text](https://surya-siddhanta.vidhyamitra.com/3/) |
| V5 | SS 5.11 | [Second electronic text](https://surya-siddhanta.vidhyamitra.com/5/11/) |

## 2. गोलगणित — day-circle and चर

### SS 2.60

> क्रान्तेः क्रमोत्क्रमज्ये द्वे कृत्वा तत्रोत्क्रमज्यया ।  
> हीना त्रिज्या दिनव्यासदलं तद्दक्षिणोत्तरम् ॥

**Translation:** Make the two quantities, the क्रमज्या and उत्क्रमज्या of क्रान्ति. Subtracting the उत्क्रमज्या from त्रिज्या gives the half-diameter of the day circle, southward or northward [according to the position].

**Meaning:** The day-circle radius depends on क्रान्ति. In the tabular system, `H = R − V(δ) = K(δ)`, where R is 3438. The radius is a scaled length, not an arc. Signed north/south conventions are explicit in the implementation.

### SS 2.61

> क्रान्तिज्या विषुवद्भाघ्नी क्षितिज्या द्वादशोद्धृता ।  
> त्रिज्यागुणाहोरात्रार्धकर्णाप्ता चरजासवः ॥

**Translation:** Multiply the क्रान्तिज्या by the equinoctial shadow and divide by twelve to obtain क्षितिज्या. Multiply by त्रिज्या and divide by the half-diameter of the day-and-night circle to obtain चरजा in its time reckoning.

**Meaning:** The intermediate ordinate must be converted to an arc by the next verse. Let B be the equinoctial shadow of a 12-अङ्गुल शङ्कु; `X = J(δ) B/12`; `Cj = R X/H`. The native table supplies the inverse ज्या. This is a source-led sequence, not a substituted modern spherical formula.

### SS 2.62–63 (first clause of 2.63)

> तत्कार्मुकमुदक्क्रान्तौ धनहानी पृथक्स्थिते ।  
> स्वाहोरात्रचतुर्भागे दिनरात्रिदले स्मृते ॥  
> याम्यक्रान्तौ विपर्यस्ते द्विगुणे तु दिनक्षपे ।

**Translation:** With northern क्रान्ति, add and subtract the arc of that quantity to the separately placed quarters of the body's own day-and-night period; these are the halves of day and night. For southern क्रान्ति reverse them. Twice these are the day and night.

**Text note:** Wikisource has a corrupt base reading धनशनी and reports धनहानी as variant C; the latter is displayed, with the variant explicitly noted. The following half of 2.63 extends the operation to stars with corrected क्रान्ति; it is not implemented here.

**Formulas (T/D):** `C = inverse_jya(Cj)`; `day = A/2 + 2C`, `night = A/2 − 2C`, with signed C and A the supplied अहोरात्र in प्राण. The signed implementation extends the directional instructions to a signed latitude and declination. At the equator or equinox, C=0. At a boundary with no ordinary rising or setting, the derived software convention distinguishes continuous day/night; the exactly degenerate horizon case is rejected. SS 2.59 gives an additional moving-body day rule, not included in the default fixed-cycle test.

### SS 12.55–56; 12.72 (scope anchors)

The root text distinguishes the appearance of the stellar rotation in northern and southern regions and the equal day/night of 30 नाडी at निरक्ष; it also connects approach toward मेरु with changing ध्रुवोन्नति. These passages are relevant to the wider गोल study; they are not a substitute for the explicit procedures in SS 2.60–63. These loci have since been individually quoted and translated in the [consolidated anthology](SANSKRIT_VERSES.md#ss-12-55); they remain outside this supplement’s original implemented kernels.

**Implemented:** `day_circle`, `day_night` in [`src/astronomy_math.py`](../src/astronomy_math.py).

**Worked examples:** fixed 21600-प्राण cycle, latitude 1800 कला, declination +1440 कला gives day 12585.5778906056 and night 9014.4221093944 प्राण. At the opposite declination the two swap. The numerical results are from the native table only. Full spherical framework, coordinate conversions, moving-body अहोरात्र and polar boundary treatment across additional witnesses remain open.

## 3. छायागणित — शङ्कु, छाया, कर्ण

### SS 3.8

> शङ्कुच्छायाकृतियुतेर्मूलं कर्णोऽस्य वर्गतः ।  
> प्रोज्झ्य शङ्कुकृतिं मूलं छाया शङ्कुर्विपर्ययात् ॥

**Translation:** The square root of the sum of the squares of the gnomon and shadow is the hypotenuse. From its square subtract the square of the gnomon and take the square root to obtain the shadow; conversely for the gnomon.

**Meaning:** All three lengths use the same linear unit. `H² = g² + s²`. The inverse forms `s = √(H²−g²)` and `g = √(H²−s²)` follow directly. The repository supplies the forward operation and the existing square-root geometry; no trigonometric function is required for this triangle.

### SS 3.20 (latter half), 3.21–22 (through first half)

> स्वाक्षार्कापक्रमयुतिर्दिक्साम्येऽन्तरमन्यथा ।  
> शेषं नतांशाः सूर्यस्य तद्बाहुज्या च कोटिज्या ।  
> शङ्कुमानाङ्गुलाभ्यस्ते भुजत्रिज्ये यथाक्रमम् ॥  
> कोटिज्यया विभज्याप्ते छायाकर्णावहर्दले ।

**Translation (working, excerpt):** Combine or take the difference of the local अक्ष and the Sun's अपक्रम according to direction. The result is the Sun's नतांश. Take its बाहुज्या and कोटिज्या; multiply the भुज and त्रिज्या by the gnomon measure respectively. Dividing by the कोटिज्या yields the noon shadow and hypotenuse.

**Meaning:** The directional wording is expressed in the signed coordinate convention `z=φ−δ`, northern values positive; it produces the northward/southward noon shadow. `s=g J(z)/K(z)` and `H=g R/K(z)`. A nonpositive noon elevation does not yield a finite illuminated shadow. The source is not a physical model of refraction or terrain. The first half of 3.20 and last half of 3.22 are separate operations and are not supplied in this extract.

**Implemented:** `shadow_triangle`, `noon_shadow`.

**Worked examples:** g=12, s=9 gives H=15; φ=δ gives s=0 and H=g. At a noon-horizon boundary the code rejects the division. Full off-noon shadow, दिशा construction, quadrant-specific correction and inverse time remain further work (SS 3.1–7, 3.23–41).

## 4. अक्षांश — latitude from विषुवच्छाया

### SS 3.12 (latter half), 3.13–14 (through first half)

> एवं विषुवती छाया स्वदेशे या दिनार्धजा ।  
> दक्षिणोत्तररेखायां सा तत्र विषुवत्प्रभा ॥  
> शङ्कुच्छायाहते त्रिज्ये विषुवत्कर्णभाजिते ।  
> लम्बाक्षज्ये तयोश्चापे लम्बाक्षौ दक्षिणौ सदा ।

**Translation:** The equinoctial shadow produced at noon in one's locality lies on the north–south line and is its विषुवत्प्रभा. Multiply the two radii by the gnomon and shadow respectively and divide by the equinoctial hypotenuse. These are the लम्बज्या and अक्षज्या; their arcs are the corresponding लम्ब and अक्ष.

**Meaning:** The positional relation is explicitly built from a measured triangle. For gnomon g, signed shadow s and H=√(g²+s²), `Kφ=Rg/H`, `Jφ=Rs/H`, `φ=inverse_jya(Jφ)`. The sign convention distinguishes northward and southward shadow, rather than treating the final directional phrase as a universal terrestrial latitude sign. The two computed ordinates satisfy the triangle relation to square-root precision. The table inverse is not forced to make the complementary ordinate exactly equal to K(φ), because the canonical rounded table is preserved.

**Implemented:** `equinox_latitude`.

**Worked example:** g=12, northward s=9 gives H=15, अक्षज्या=2062.8, लम्बज्या=2750.4, and अक्ष=2212.868852459 कला using the tabular inverse. Non-equinox observations require the separate correction procedures in 3.14–20; this input is not silently accepted as an equinoctial observation.

## 5. उदयास्त and लग्न — rising times and visibility thresholds

### SS 3.44–45

> खागाष्टयोऽर्थगोऽगैकाः शरत्र्यङ्कहिमांशवः ।  
> स्वदेशचरखण्डोना भवन्तीष्टोदयासवः ॥  
> व्यस्ता व्यस्तैर्युताः स्वैः स्वैः कर्कटाद्यास्ततस्त्रयः ।  
> उत्क्रमेण षडेवैते भवन्तीष्टास्तुलादयः ॥

**Translation:** The stated लङ्कोदय measures, diminished by the respective local चर segments, are the desired rising times. Reverse the three and add the corresponding segments in reverse order for the three beginning with कर्कट; the same six in reverse order give those beginning with तुला.

**Meaning:** The working numerical values for the three लङ्कोदय periods are 1670, 1795, 1935 प्राण. They sum to 5400. The compressed first numeral spelling खागाष्टयो is preserved from the electronic witness; the numeric profile is provisional pending the 1957 image/apparatus audit. The sign and order instructions are implemented without using a modern rising-time formula. If e=(1670,1795,1935) and c=(c1,c2,c3) is a sequence of local चर increments, then the first six are `(e−c) + reverse(e+c)` (concatenation), and the next six reverse the first six. All twelve sum to 21600. `local_rising_periods` composes the native declination and चर routines at 1800, 3600, 5400 कला to generate the increments (D).

### SS 3.46–48

> गतभोग्यासवः कार्या भास्करादिष्टकालिकात् ।  
> स्वोदयासुहता भुक्तभोग्या भक्ताः खवह्निभिः ॥  
> अभीष्टघटिकासुभ्यो भोग्यासून् प्रविशोधयेत् ।  
> तद्वत्तदेष्यलग्नासूनेवं यातात्तथोत्क्रमात् ॥  
> शेषं चेत्त्रिंशताभ्यस्तमशुद्धेन विभाजितम् ।  
> भागैर्युक्तं च हीनं च तल्लग्नं क्षितिजे तदा ॥

**Translation:** From the Sun's position at the desired time compute the elapsed and remaining rising periods. Multiply the traversed and remaining portions by their own rising times and divide by thirty. Subtract the remaining time from the desired time expressed in असु, and then the successive rising periods, or reverse the procedure for elapsed time. Multiply the remainder by thirty and divide by the unconsumed rising period; the resulting degrees added or subtracted give the लग्न at the horizon.

**Meaning:** Each राशि has a distinct local duration. Consume the remaining time in the initial राशि, then whole राशि periods, then interpolate within the last राशि. The implementation uses कला (1800 per राशि) and an exact cumulative time coordinate, which realizes the same arithmetic and allows negative offsets. It requires a known reference longitude and elapsed time relative to that rising point; it does not itself find sunrise or apply a civil clock correction.

### SS 9.6–9

> एकादशामरेज्यस्य तिथिसङ्ख्यार्कजस्य च ।  
> अस्तांशा भूमिपुत्रस्य दश सप्ताधिकास्ततः ॥  
> पश्चादस्तमयोऽष्टाभिरुदयः प्राङ्महत्तया ।  
> प्रागस्तमुदयः पश्चादल्पत्वाद्दशभिर्भृगोः ॥  
> एवं बुधो द्वादशभिश्चतुर्दशभिरंशकैः ।  
> वक्री शीघ्रगतिश्चार्कात्करोत्यस्तमयोदयौ ॥  
> एभ्योऽधिकैः कालभागैर्दृश्या न्यूनैरदर्शनाः ।  
> भवन्ति लोके खचरा भानुभाग्रस्तमूर्तयः ॥

**Translation:** The setting measures are eleven for Jupiter, the number of तिथि (fifteen) for Saturn, and seventeen for Mars. For Venus, western setting and eastern rising are at eight because of its greater size, and eastern setting and western rising at ten because of its smaller size. Likewise Mercury makes setting and rising from the Sun at twelve and fourteen degrees in retrograde and swift motion respectively. With कालभाग exceeding these the bodies are visible; below them they are not seen, their forms overcome by the Sun's brilliance.

**Meaning:** SS 9.5, already in the [anthology](SANSKRIT_VERSES.md), supplies the lagna-interval rule; these verses give the thresholds. Inputs must be the appropriate computed लग्नान्तरप्राण, not a raw longitudinal elongation. The code returns above, below, or boundary (equality not specified). No physical visibility forecast is implied.

| ग्रह | कालांश | Equivalent numerical interval in प्राण |
|---|---:|---:|
| गुरु | 11 | 660 |
| शनि | 15 | 900 |
| कुज | 17 | 1020 |
| शुक्र, larger | 8 | 480 |
| शुक्र, smaller | 10 | 600 |
| बुध, retrograde | 12 | 720 |
| बुध, swift | 14 | 840 |

**Implemented:** `rising_periods`, `local_rising_periods`, `rising_advance`, `visibility_threshold`, `visibility_by_kalamsa`. Full दॄक्कर्म, horizon event timing, continuous ephemeris and stellar threshold list (SS 9.12–18) remain pending.

## 6. ग्रहणगणित — contact geometry and नति

### SS 4.9–11

> छादको भास्करस्येन्दुरधःस्थो घनवद्भवेत् ।  
> भूच्छायां प्राङ्मुखश्चन्द्रो विशत्यस्य भवेदसौ ॥  
> तात्कालिकेन्दुविक्षेपं छाद्यच्छादकमानयोः ।  
> योगार्धात्प्रोज्झ्य यच्छेषं तावच्छन्नं तदुच्यते ॥  
> यद्ग्राह्यमधिके तस्मिन्सकलं न्यूनमन्यथा ।  
> योगार्धादधिके न स्याद्विक्षेपे ग्राससम्भवः ॥

**Translation:** The Moon below is the obscurer of the Sun, as a dense object would be; the eastward-moving Moon enters the Earth's shadow, which is its obscurer. From half the sum of the measures of obscured and obscurer subtract the Moon's instantaneous विक्षेप; the remainder is the extent covered. If it is greater than the measure of the obscured body, the eclipse is total; otherwise less. When विक्षेप exceeds half the sum there is no possibility of obscuration.

**Meaning:** The two apparent diameters and the absolute offset must be measured in compatible units. The rule describes linear ग्रास, not obscured area. Use `S=(a+b)/2`, `D=|a−b|/2`, `x=|viksepa|`; `grasp=min(a,max(0,S−x))`. External tangency is distinguished explicitly. When the obscurer is smaller and entirely within the obscured disc, containment does not mean total obscuration.

### SS 4.12–13

> ग्राह्यग्राहकसंयोगवियोगौ दलितौ पृथक् ।  
> विक्षेपवर्गहीनाभ्यां तद्वर्गाभ्यामुभे पदे ॥  
> षष्ठ्या संगुण्य सूर्येन्द्वोर्भुक्त्यन्तरविभाजिते ।  
> स्यातां स्थितिविमर्दार्धे नाडिकादिफले तयोः ॥

**Translation:** Separately halve the sum and difference of the measures of obscured and obscurer. From their respective squares subtract the square of विक्षेप, and take the two roots. Multiply by sixty and divide by the difference of the Sun's and Moon's daily motions; the results, in नाडिका and subdivisions, are the half-duration of the eclipse and half-duration of internal obscuration.

**Meaning:** Fixed contact geometry uses `outer=60√(S²−x²)/v` and, when `x≤D`, `inner=60√(D²−x²)/v`, with v the positive relative daily motion in कला per day. These are durations, not an eclipse date. SS 4.14–15 requires recomputing contact-time quantities iteratively, and 4.16–17 places contacts around the corrected पर्वान्त. Those steps are not implemented in this kernel.

**Worked example:** a=30, b=50, x=0, v=720 yields total obscuration, outer half-duration 10/3 नाडी, inner half-duration 5/6 नाडी. For x=24 the outer half-duration is 8/3 नाडी. At x=40 the circles touch externally, at x>40 no eclipse. These synthetic cases test native geometry only.

### SS 5.10–12

> दृक्क्षेपः शीततिग्मांश्वोर्मध्यभुक्त्यन्तराहतः ।  
> तिथिघ्नत्रिज्यया भक्तो लब्धं सावनतिर्भवेत् ॥  
> दृक्क्षेपात्सप्ततिहृताद्भवेद्वावनतिः फलम् ।  
> अथवा त्रिज्यया भक्तात्सप्तसप्तकसङ्गुणात् ॥  
> मध्यज्यादिग्वशात्सा च विज्ञेया दक्षिणोत्तरा ।  
> सेन्दुविक्षेपदिक्साम्ये युक्ता विश्लेषितान्यथा ॥

**Translation:** Multiply दृक्क्षेप by the difference of the mean daily motions of the Moon and Sun; divide by त्रिज्या multiplied by the number of तिथि [15]. The result is अवनति. Alternatively divide दृक्क्षेप by seventy, or multiply by seven times seven and divide by त्रिज्या. Its southward or northward direction is determined by the direction of मध्यज्या; combine with the Moon's विक्षेप if their directions coincide and subtract otherwise.

**Meaning:** The three alternatives are kept separate: `N=X*v/(15R)`, `N70=X/70`, `N49=49X/R`. सप्तसप्तक is read as seven groups of seven (49), not concatenated 77. The input X is a nonnegative scaled दृक्क्षेप supplied by a preceding rule; the routine returns magnitudes, not a signed local correction. No selection or averaging of alternatives is done. The geometric computation of दृक्क्षेप, लम्बन iteration and contact-specific differences (SS 5.1–9, 5.13–17) remain open.

**Implemented:** `eclipse_geometry`, `solar_nati`.

## 7. ग्रहगणित — mean motion and मान्द kernel

### SS 1.29–34 (number-word register)

The following original root-text couplets record the cycle parameters. Parenthesized digital annotations are deliberately omitted; values are separately decoded and labelled.

> युगे सूर्यज्ञशुक्राणां खचतुष्करदार्णवाः ।  
> कुजार्किगुरुशीघ्राणां भगणाः पूर्वयायिनाम् ॥  
> इन्दो रसाग्नित्रित्रीषुसप्तभूधरमार्गणाः ।  
> दस्रत्र्यष्टरसाङ्काक्षिलोचनानि कुजस्य तु ॥  
> बुधशीघ्रस्य शून्यर्तुखाद्रित्र्यङ्कनगेन्दवः ।  
> बृहस्पतेः खदस्राक्षिवेदषड्वह्नयस्तथा ॥  
> सितशीघ्रस्य षट्सप्तत्रियमाश्विखभूधराः ।  
> शनेर्भुजङ्गषट्पञ्चरसवेदनिशाकराः ॥  
> चन्द्रोच्चस्याग्निशून्याश्विवसुसर्पार्णवा युगे ।  
> वामं पातस्य वस्वग्नियमाश्विशिखिदस्रकाः ॥  
> भानामष्टाक्षिवस्वद्रित्रिद्विद्व्यष्टशरेन्दवः ।  
> भोदया भगणैः स्वैः स्वैरूनाः स्वस्वोदया युगे ॥

**Translation:** In a युग, the eastward revolutions of the Sun, Mercury and Venus [mean bodies] and the शीघ्र measures of Mars, Saturn and Jupiter are the stated common number. The following number expressions give the revolutions of the Moon, Mars, Mercury's शीघ्र, Jupiter, Venus's शीघ्र, Saturn, the Moon's उच्च, the reverse-moving lunar पात, and the stellar risings. The risings of each moving body are the stellar risings diminished by its own revolutions.

**Numerical meaning (working received-text profile):** numerical terms are read in ascending place order, with compound expressions sometimes giving more than one digit. The cycle denominator is independently obtained through SS 1.39 below. This is not a new critical recension, and manuscript/apparatus verification is pending.

| Parameter | भगण in युग | Direction / role |
|---|---:|---|
| सूर्य | 4320000 | eastward |
| चन्द्र | 57753336 | eastward |
| कुज | 2296832 | eastward |
| बुध (mean) | 4320000 | distinct from शीघ्र |
| बुधशीघ्र | 17937060 | separate parameter |
| गुरु | 364220 | eastward |
| शुक्र (mean) | 4320000 | distinct from शीघ्र |
| शुक्रशीघ्र | 7022376 | separate parameter |
| शनि | 146568 | eastward |
| चन्द्रोच्च | 488203 | eastward |
| चन्द्रपात | 232238 | reverse; signed −232238 |
| भोदया | 1582237828 | cycle count |

### SS 1.39 (second half), 1.53–54

> भवन्ति भोदया भानुभगणैरूनिताः क्वहाः ॥  
> यथा स्वभगणाभ्यस्तो दिनराशिः कुवासरैः ।  
> विभाजितो मध्यगत्या भगणादिर्ग्रहो भवेत् ॥  
> एवं स्वशीघ्रमन्दोच्चा ये प्रोक्ताः पूर्वयायिनः ।  
> विलोमगतयः पातास्तद्वच्चक्राद्विशोधिताः ॥

**Translation:** The stellar risings diminished by the Sun's revolutions give the terrestrial days. Multiply the day count by the body's own revolutions and divide by the terrestrial days: the body is thus obtained in revolutions and their subdivisions according to mean motion. Similarly compute the stated eastward शीघ्र and मन्द उच्च; reverse-moving nodes are subtracted from the circle.

**Meaning:** `B=1582237828−4320000=1577917828` days. For elapsed d and declared origin L0, the cyclic mean position is `(L0+21600*d*N/B) mod 21600` in कला. A signed negative N realizes reverse motion. The epoch is caller-supplied; the library does not choose a civil origin, compute अहर्गण from a date, or imply physical sky agreement. At d=B all integer revolution profiles return to their stated origin. For d=1, origin=0, the सूर्य mean advances 59.1361592753 कला and चन्द्र 790.5811287912 कला.

### SS 2.38–39

> ओजयुग्मान्तरगुणा भुजज्या त्रिज्ययोद्धृता ।  
> युग्मे वृत्ते धनर्णं स्यादोजादूनाधिके स्फुटम् ॥  
> तद्गुणे भुजकोटिज्ये भगणांशविभाजिते ।  
> तद्भुजज्याफलधनुर्मान्दं लिप्तादिकं फलम् ॥

**Translation:** Multiply the भुजज्या by the difference between the odd and even [peripheries] and divide by त्रिज्या. Apply the resulting increase or decrease to the even periphery according to the comparison with the odd one. Multiply the भुजज्या and कोटिज्या by that periphery and divide by the degrees of a revolution. The arc of the भुजज्या result gives the मान्द correction in लिप्ता and subdivisions.

**Meaning:** With supplied even and odd periphery values e,o in भाग and folded ordinate j, `p=e+(o−e)|j|/R`, `M=inverse_jya(|j|p/360)`. This module returns correction magnitude only, and does not prescribe source-specific signs or silently select a periphery table. SS 2.40–45 gives the शीघ्र geometry and four-stage sequence for the five planets; daily motion corrections, retrograde criteria and body-specific latitude (2.46–58) are next implementation gates. They must be verified separately, not replaced with modern orbital equations.

**Implemented:** `mean_position`, `manda_magnitude`. Working revolution constants are stored in the same module and exposed in a numerical table; no new epoch or physical model is selected.

## 8. यन्त्र — calibrated instrument and geometric construction

### SS 13.3–4

> भूभगोलस्य रचनां कुर्यादाश्चर्यकारिणीम् ।  
> अभीष्टं पृथिवीगोलं कारयित्वा तु दारवम् ॥  
> दण्डं तन्मध्यगं मेरोः उभयत्र विनिर्गतम् ।  
> आधारकक्षाद्वितयं कक्षा वैषुवती तथा ॥

**Translation:** Construct the terrestrial and stellar sphere arrangement; have a wooden terrestrial sphere of the desired size made. Place a rod through its middle extending out at the two Meru ends, two supporting rings and an equinoctial ring.

**Meaning:** This is a material construction with axial support and rings. SS 13.5–15 specifies further rings, their sizes and positions, the solar path and local horizon. A digital or physical assembly must retain these source distinctions. No mechanical dimensions beyond the stated relations are inferred here.

### SS 13.23 (electronic witness, final word corrupted)

> ताम्रपात्रमधश्छिद्रं न्यस्तं कुण्डेऽमलाम्भसि ।  
> षष्टिर्मज्जत्यहोरात्रे स्फुटं यन्त्रं कपालक[अस्पष्टम्] ॥

**Translation:** A copper vessel perforated underneath is set in a reservoir of clear water. It sinks sixty times in a day-and-night; this is the vessel instrument [last token needs image verification].

**Witness note:** The linked electronic text has the mixed-script string `कपालकgwम्` at the end. It is not silently restored to a guessed reading. The sixty-sinking rule in the readable portion is the only computational claim adopted. One sinking corresponds to one नाडी under this stated calibration; the code does not infer hole size, fluid dynamics, or a physical prototype.

**Implemented:** `water_clock_nadi`. The [consolidated verse collection](SANSKRIT_VERSES.md#ss-13-23) documents the alternative electronic ending कपालकम्. The instrument-construction milestone remains partial; the actual गोलयन्त्र construction, direction calibration and timing accuracy need separate documentation and physical verification.

## 9. छेद्यक — eclipse projection and three-point path

### SS 6.1–3

> न छेद्यकमृते यस्माद्भेदा ग्रहणयोः स्फुटाः ।  
> ज्ञायन्ते तत्प्रवक्ष्यामि छेद्यकज्ञानमुत्तमम् ॥  
> सुसाधितायामवनौ बिन्दुं कृत्वा ततो लिखेत् ।  
> सप्तवर्गाङ्गुलेनादौ मण्डलं वलनाश्रितम् ॥  
> ग्राह्यग्राहकयोगार्धसम्मितेन द्वितीयकम् ।  
> मण्डलं तत्समासाख्यं ग्राह्यार्धेन तृतीयकम् ॥

**Translation:** Since the distinctions of the two eclipses are not clearly known without छेद्यक, I shall explain the knowledge of छेद्यक. Make a point on a prepared surface; first draw the circle connected with वलन with a radius of seven squared अङ्गुल. Draw a second circle called समास with half the sum of the measures of obscured and obscurer, and a third with half the obscured measure.

**Meaning:** Draw three concentric reference circles, with radii 49 अङ्गुल, half the combined diameters, and half the obscured diameter, after applying a declared drawing scale to the angular measures. The circles are distinct mathematical objects. They do not alone determine the orientation of contact; that requires the directions and वलन procedures in SS 6.4–12.

### SS 6.14–16

> स्वसंज्ञितास्त्रयः कार्या विक्षेपाग्रेषु बिन्दवः ।  
> तत्र प्राङ्मध्ययोर्मध्ये तथा मौक्षिकमध्ययोः ॥  
> लिखेन्मत्स्यौ तयोर्मध्यान्मुखपुच्छविनिःसृतम् ।  
> प्रसार्य सूत्रद्वितयं तयोर्यत्र युतिर्भवेत् ॥  
> तत्र सूत्रेण विलिखेच्चापं बिन्दुत्रयस्पृशा ।  
> स पन्था ग्राहकस्योक्ता येनासौ सम्प्रयास्यति ॥

**Translation:** Mark three named points at the ends of the विक्षेप quantities. Between the first and middle, and the release and middle, draw the two fish-shaped constructions. Extend the two lines from the mouth and tail through their middles to their intersection. From there draw an arc with a thread touching all three points. That is said to be the path of the obscurer.

**Meaning:** Two perpendicular-bisector constructions determine the center of the circle through three marked points. This is an explicit geometric construction. The coordinate equations in the code are a derived algebraic realization, not a quoted Sanskrit formula. For points P=(x,y), Q=(u,v), S=(a,b), subtract their squared distances to the center (h,k) to obtain `2(u−x)h+2(v−y)k=u²+v²−x²−y²` and the analogous Q,S equation. Solve by exact arithmetic; collinear points are rejected. A circle through three drawing points is not necessarily a physical eclipse trajectory.

**Implemented:** `projection_circles`, `three_point_circle`. The directional वलन, contact point construction, complete scale and eclipse trace remain further work.

## 10. Milestone status and acceptance gates

All eight domains now have a root-text investigation and at least one executable, tested native operation. That is the bounded milestone achieved in this supplement, not complete coverage of every procedure of every chapter.

| Domain | Delivered kernel | Remaining gate |
|---|---|---|
| गोलगणित | Day-circle, चर, fixed-cycle day/night | Other spherical constructions, moving-body day, witness-specific boundary rules |
| छायागणित | Shadow triangle and noon shadow | Full directions, off-noon and inverse time |
| अक्षांश | Equinox shadow inversion | Non-equinox correction and longitudinal/geographical rules |
| उदयास्त | Local rising periods, लग्न advance, thresholds | Source-specific दृक्कर्म, reference sunrise and full visibility-event workflow |
| ग्रहणगणित | Fixed contact geometry, 3 नति alternatives | Diameters, local parallax/लम्बन, repeated corrections and actual event prediction |
| ग्रहगणित | Mean-position profiles, मान्द magnitude | अहर्गण epoch, शीघ्र sequence, signs, daily motion, retrograde and latitude |
| यन्त्र | Water-clock count relation, axial construction source | Full ring construction and physically calibrated instrument |
| छेद्यक | Three circle radii, three-point path | Directional वलन, full projection/contact diagram |
| Pre-1500 commentary | New public edition/OCR locator | Image verification, complete verse-by-verse witness comparison |
| Manuscript collation | Existing registry retained | Actual folio images and independent diplomatic transcriptions |

No unverified rule is promoted to the canonical table. A milestone is closed only when its stated boundary is implemented, tested, and documented; historical collation is a separate gate and cannot be closed by numeric agreement.

## 11. New early commentary acquisition finding

The previously sought 1957 Sanskrit edition of परमेश्वरकृत सूर्यसिद्धान्तविवरणम्, edited by कृपाशंकर शुक्ल, is publicly indexed at [Internet Archive](https://archive.org/details/suryasiddhanta-shukla). The [Lucknow Digital Library record](https://lucknowdigitallibrary.com/publications/surya-siddhanta-with-the-commentary-of-parameshvara) remains registration-gated. The archive item offers a PDF and a full-text stream. The PDF redirected to an inaccessible archive mirror in this session; a plain-text stream was retrieved but is severely corrupted OCR. It locates commentary on SS 3.27–40 and apparent apparatus entries, including pages 50–53, but cannot establish exact readings. No OCR lines are used to adopt a variant or claim a complete Sanskrit translation. The pre-1500 composition date and 1957 edition date are separate. The source is no longer merely a catalogue record, but the image-verification gate remains open. No directly inspected manuscript folio was added in this pass.

## 12. Reproduction

See [API supplement](../docs/ASTRONOMICAL_API.md), [formula register](../docs/FORMULAS.md) and [native milestone ledger](../data/milestone_status.csv). Run `python -m unittest discover -s tests -v` from the repository root. The new tests check identities, endpoints, invariants and rejection conditions. These are internal numerical checks, not observational validation. External models may be consulted only in a distinct comparison layer when requested. The original validation script remains unchanged.


## 13. Consolidated corpus update

The [complete anthology](SANSKRIT_VERSES.md#section-8) supersedes the grouped quotation layout for verse-by-verse study; this supplement preserves its original working extracts and numerical examples. It now includes six previously omitted half-verses, separate context at SS 1.35–38, 2.59, 3.43, 12.55–56, 12.72 and 13.5–15, and the alternate electronic reading of SS 13.23. The addition of context is not a claim of full implementation or manuscript collation.

## Extended topic studies

See the [research index](RESEARCH_INDEX.md) for topic chapters, expanded individual verse notes, proofs, illustrations, algorithm documentation and checked examples. The source kernels and full-domain milestone statuses remain unchanged.
