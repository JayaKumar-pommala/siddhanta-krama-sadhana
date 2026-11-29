# धनुः · ज्या · शर — Sanskrit Trigonometry and Astronomical Time

## A source-led mathematical dossier and native implementation specification

**Primary works:** सूर्यसिद्धान्तः (SS), आर्यभटीयम् (AB)  
**Scope:** the circle, angular units, half-chords, complementary and versed sines, the 24-entry table, numerical encoding, recurrence, interpolation, inversion, declination and sidereal time.  
**Status:** research dossier and standalone reference implementation.  
**Text policy:** Original Sanskrit root texts are primary evidence. Sanskrit commentaries composed before 1500 CE are eligible supplementary evidence; those composed after 1600 CE are reference only. The interval 1500–1600 CE (including both boundary years) and uncertain composition dates remain unclassified and are not used to establish rules pending clarification. Composition date, manuscript copy date and publication date are distinct. No Western translations or scholarly interpretations. English explanations are original mathematical derivations. Modern numerical functions are used only for independent validation.  
**Version:** v1 (1.0.0) · 2026-11-26

---

> **Collation supplement:** [पाण्डुलिपि-पाठसमीक्षा](collation/MANUSCRIPT_COLLATION.md) records newly verified traditional commentary evidence and a printed decimal discrepancy. Direct manuscript collation remains open.

## 1. Executive summary

The Sanskrit astronomical framework expresses the complete revolution in 21,600 कला and the sidereal day in 21,600 प्राण. The quadrantal half-chord table has 24 equal angular steps of 225 कला, and its terminal half-chord is 3438. These numerical conventions permit a unified arithmetic system for angle, geometry and sidereal time.

The fundamental relation is not that angle, length and time are physically identical: they are distinct quantities whose numerical scales correspond under explicitly stated conventions.

| Quantity | Native convention | Meaning |
|---|---:|---|
| भगण | 21600 कला | One full angular revolution |
| राशि | 1800 कला | One twelfth of a revolution |
| पद | 5400 कला | One quadrant |
| ज्या step | 225 कला | One twenty-fourth of a quadrant |
| त्रिज्या | 3438 | Radius of the tabular circle |
| नाक्षत्र अहोरात्र | 21600 प्राण | One sidereal revolution |
| परमापक्रमज्या | 1397 | SS maximum declination sine |

**Evidence labels used throughout:** `TEXT` = explicitly stated by a cited verse; `DECODED` = numerical meaning extracted from Sanskrit; `DERIVED` = mathematically inferred; `ENGINE` = proposed implementation choice; `VALIDATION` = independent modern numerical check. None of the latter three labels turns a modern formulation into an ancient quotation.

### Contents

- [§1 Executive summary](#1-executive-summary)
- [§2 Angular and temporal units](#2-angular-and-temporal-units)
- [§3 Bow geometry](#3-bow-geometry)
- [§4 The radius and π](#4-the-radius-and-π)
- [§5 Sanskrit table verses](#5-sanskrit-table-verses)
- [§6 Complete numerical ledger](#6-complete-numerical-ledger)
- [§7 Recurrence and geometric construction](#7-recurrence-and-geometric-construction)
- [§8 Interpolation and inverse operations](#8-interpolation-and-inverse-operations)
- [§9 Astronomical applications](#9-astronomical-applications)
- [§10 Native library architecture](#10-native-library-architecture)
- [§11 Reference implementation](#11-reference-implementation)
- [§12 Validation and acceptance](#12-validation-and-acceptance)
- [§13 Historical claims and research boundaries](#13-historical-claims-and-research-boundaries)
- [§14 Source registry](#14-source-registry)


## 2. Angular and temporal units

![Uniform rotation, time and angle conversion](../assets/images/prana-kala.png)

### 2.1 सूर्यसिद्धान्तः १.२८ — division of a revolution [SS1]

> विकलानां कला षष्ट्या तत्षष्ट्या भाग उच्यते ।  
> तत्त्रिंशता भवेद् राशिर् भगणो द्वादशैव ते ॥१.२८॥

`TEXT`: 60 विकला form a कला; 60 कला form a भाग; 30 भाग form a राशि; 12 राशि form a भगण. भाग here is the degree-sized division; अंश is also used as an angular term elsewhere.

```text
1 कला   = 60 विकला
1 भाग   = 60 कला
1 राशि  = 30 भाग = 1800 कला
1 भगण   = 12 राशि = 360 भाग = 21600 कला = 1296000 विकला
```

### 2.2 सूर्यसिद्धान्तः १.१०–१३ — time divisions [SS1]

> लोकानाम् अन्तकृत् कालः कालोऽन्यः कलनात्मकः ।  
> स द्विधा स्थूलसूक्ष्मत्वान् मूर्तश्चामूर्त उच्यते ॥१.१०॥

> प्राणादिः कथितो मूर्तस् त्रुट्याद्योऽमूर्तसंज्ञकः ।  
> षड्भिः प्राणैर् विनाडी स्यात् तत्षष्ट्या नाडिका स्मृता ॥१.११॥

> नाडीषष्ट्या तु नाक्षत्रम् अहोरात्रं प्रकीर्तितम् ।  
> तत्त्रिंशता भवेन्मासः सावनोऽर्कोदयैस्तथा ॥१.१२॥

> ऐन्दवस् तिथिभिस् तद्वत् संक्रान्त्या सौर उच्यते ।  
> मासैर् द्वादशभिर् वर्षं दिव्यं तदह उच्यते ॥१.१३॥

1.10 distinguishes calculable time and its gross/subtle subdivisions. 1.11 establishes the units from प्राण onward. 1.12 defines the sidereal day and also distinguishes sunrise-based reckoning. 1.13 distinguishes lunar and solar months. These different day/month definitions must not be collapsed into one calendar time base.

| Time unit | प्राण |
|---|---:|
| प्राण / असु | 1 |
| विनाडी | 6 |
| नाडी | 360 |
| नाक्षत्र अहोरात्र | 21600 |

`DERIVED`: a complete sidereal rotation has 21600 कला of rotational angle and takes 21600 प्राण. Under uniform sidereal rotation, one प्राण corresponds to one कला of rotation. It does **not** mean that the Sun, Moon or each rising ecliptic sign moves exactly one कला per प्राण.

### 2.3 आर्यभटीयम् गीतिकापादः ६ — direct angular/time statement [AB1]

> शशिराशयस् ठ चक्रं ते अंशकलायोजनानि यवञगुणास् ।  
> प्राणेन एति कलां भं खयुगांशे ग्रहजवस् भवांशे अर्कस् ॥१.६॥

The decisive clause is **प्राणेन एति कलां भम्**: in a प्राण the stellar sphere traverses one कला. The verse also contains astronomical numerical parameters; only the relevant angular/time clause is interpreted here. The displayed wording follows the segmented electronic witness [AB1], with the erroneous break भ वांशे joined to भवांशे, as confirmed by the Sanskrit root quotation and पदच्छेद in Bhāskara’s commentary [AB2C]. The commentary explicitly explains भस्य वांशः; the scan-backed electronic page [AB1P] also reads भवांशे. This is a documented editorial correction, not a new numerical interpretation.

This is stronger primary evidence for the angular/time correspondence than a deduction from the SS day count alone. It is a relative rotational reckoning, not a statement about a human breath having invariant SI duration.

### 2.4 सूर्यसिद्धान्तः ९.५ — कालांश in visibility calculations [SS9]

> ततो लग्नान्तरप्राणाः कालांशाः षष्टिभाजिताः ।  
> प्रतीच्यां षड्भयुतयोस् तद्वल् लग्नान्तरासवः ॥९.५॥

`TEXT`: in the specified rising/setting procedure, convert the interval of rising times expressed in प्राण to कालांश by dividing by 60. The latter half addresses the western calculation with the six-sign adjustment. This is not a formula for subtracting arbitrary ecliptic longitudes.

$$D=\frac{P}{60}$$

Here **D** = कालांश and **P** = लग्नान्तरप्राण. Sanskrit labels are outside the math renderer for portability.

| Uniform rotational angle | Sidereal time |
|---:|---:|
| 1 कला | 1 प्राण |
| 1 भाग | 60 प्राण |
| 225 कला | 225 प्राण |
| 800 कला | 800 प्राण |
| 1800 कला | 1800 प्राण |
| 5400 कला | 5400 प्राण |
| 21600 कला | 21600 प्राण |

800 कला is the equal 27-sector nakṣatra division, not an assertion about the angular extent of individual observed stars.

### 2.5 Civil and sidereal conversion [DERIVED / ENGINE]

For a nominal 86400-second day, 1 प्राण = 4 seconds, so 3438 प्राण = 3 h 49 min 12 s. For an illustrative modern sidereal day of 86164.0905 seconds, 1 प्राण ≈ 3.9890783 s; 3438 प्राण ≈ 3 h 48 min 34.45 s. Exactly one modern radian of uniform rotation would take about 3 h 48 min 33.44 s on that scale. The 3438 approximation is about one second longer.

The implementation must store which day model is used, rather than silently replacing a sidereal day with a civil day. ΔT, UTC/UT1/TT and timezone conversions belong at the time-mapping boundary, not in the algebra of the native sine table.

## 3. Bow geometry

![Exact bow geometry: chord, half-chord, radius, complementary sine and sagitta](../assets/images/dhanus-jya-shara.png)

```text
                         P (arc midpoint)
                         ●
                    .-'''│'''-.
                A ●------M------● B
                   \     │     /
                    \    │    /
                     \   │   /
                      \  │θ /
                       \ │ /
                         O (centre)
```

Let R = OB = OP, θ = angle MOB (half the central angle AOB), J = MB, K = OM and V = MP. For a minor arc (0 ≤ θ ≤ 90°):

| Sanskrit | Geometry | Modern verification identity |
|---|---|---|
| धनुः / चाप / कार्मुक | Arc APB | Arc length 2Rθ, θ in radians |
| ज्या (literal bowstring) | Full chord AB | 2R sin θ |
| ज्यार्ध / tabular ज्या | Half-chord MB | R sin θ |
| कोटिज्या | Perpendicular OM | R cos θ |
| शर / उत्क्रमज्या | Sagitta MP | R(1 − cos θ) |
| त्रिज्या / व्यासार्ध / त्रिजीवा | Radius OB | R |
| विष्कम्भ / व्यास | Diameter | 2R |

The table argument θ is a half-angle relative to the entire symmetric bow arc. Thus the first table entry corresponds to θ = 3°45′; the full symmetric chord spans 7°30′. At θ = 90°, the half-chord is the radius, whereas the full chord is the diameter.

### 3.1 आर्यभटीयम् गणितपादः १७ — right triangle and arrow [AB2]

> यश्चैव भुजावर्गः कोटीवर्गश्च कर्णवर्गः सः ।  
> वृत्ते शरसंवर्गोऽर्धज्यावर्गः स खलु धनुषोः ॥२.१७॥

The first half states that the sum of the squares of the two perpendicular sides gives the square of the hypotenuse. The second gives the product of the two sagittas corresponding to the chord as the square of its half-chord.

The two sagittas are V and 2R − V. From the right triangle:

$$J^2+K^2=R^2,\quad K=R-V$$

$$J^2=R^2-(R-V)^2=V(2R-V)$$

Consequently:

$$J=\sqrt{V(6876-V)},\quad V=3438-\sqrt{3438^2-J^2}$$

The second formula selects the minor-arc branch. For a major arc use the other sagitta, or retain the quadrant explicitly. These are derivations from the geometry, not additional Sanskrit verses.

### 3.2 Worked example

At θ = 30°, the canonical table gives J = 1719, K = J(60°) = 2978 and V = 460. These rounded integers satisfy K + V = 3438 exactly. They do not satisfy J² + K² = R² exactly: the residual is 3601 squared table units. If exact geometric closure is required, compute the complementary value with a square root instead, in a **separate** geometry profile. Do not replace a textual entry to force closure.

## 4. The radius and π

![Circle radius and one-radian arc](../assets/images/trijya-3438.png)

### 4.1 आर्यभटीयम् गणितपादः ९–१० [AB2]

> सर्वेषां क्षेत्राणां प्रसाध्य पार्श्वे फलं तदभ्यासः ।  
> परिधेः षड्भागज्या विष्कम्भार्धेन सा तुल्या ॥२.९॥

The second half identifies the full chord of one sixth of a circle with its radius. A 60° central arc therefore has a full chord R, or a half-chord R/2 at table argument 30°.

> चतुरधिकं शतमष्टगुणं द्वाषष्टिस्तथा सहस्राणाम् ।  
> अयुतद्वयविष्कम्भस्यासन्नो वृत्तपरिणाहः ॥२.१०॥

The circumference of a circle of diameter 20000 is approximately (104 × 8) + 62000 = 62832. The ratio is 3.1416. The term आसन्न denotes approximation.

`DERIVED`: set the circumference to 21600 units of arc length. The corresponding radius using this ratio is 21600/(2 × 3.1416) = 3437.738731856…, which rounds to 3438.

Using modern π solely as a check gives 3437.746770785… . Conversely, using exactly R = 3438 and C = 21600 implies π ≈ 3.1413612565. All are close but not numerically identical; the historical integer radius is an approximation.

### 4.2 Separate reference comparison: modern radian

A radian is the angle subtended when arc length equals radius. For circumference 21600, this angle has size 21600/(2π) ≈ 3437.74677 कला, or 57.2957795°. The integer 3438 कला corresponds to 57.3°. This is a reference comparison only. The native table uses a radius length; the native definitions and rules are established independently of modern angular units.

## 5. Sanskrit table verses

### 5.1 सूर्यसिद्धान्तः २.१५–१६ — generation rule [SS2]

> राशिलिप्ताष्टमो भागः प्रथमं ज्यार्धम् उच्यते ।  
> तत् तद्विभक्तलब्धोनमिश्रितं तद् द्वितीयकम् ॥२.१५॥

> आद्येनैवं क्रमात् पिण्डान् भक्त्वा लब्धोनसंयुताः ।  
> खण्डकाः स्युश् चतुर्विंशज्यार्धपिण्डाः क्रमाद् अमी ॥२.१६॥

`TEXT`: first half-chord = one eighth of a राशि in लिप्ता = 1800/8 = 225. The subsequent instruction uses division by the first sine and successive differences. The 24 aggregate half-chords are then listed. See §7 for the recurrence and its limitations.

### 5.2 सूर्यसिद्धान्तः २.१७–२२ — direct क्रमज्या entries [SS2]

> तत्त्वाश्विनोऽङ्काब्धिकृता रूपभूमिधरर्तवः ।  
> खाङ्काष्टौ पञ्चशून्येशा बाणरूपगुणेन्दवः ॥२.१७॥

> शून्यलोचनपञ्चैकाश् छिद्ररूपमुनीन्दवः ।  
> वियच्चन्द्रातिधृतयो गुणरन्ध्राम्बराश्विनः ॥२.१८॥

> मुनिषड्यमनेत्राणि चन्द्राग्निकृतदस्रकाः ।  
> पञ्चाष्टविषयाक्षीणि कुञ्जराश्विनगाश्विनः ॥२.१९॥

> रन्ध्रपञ्चाष्टकयमा वस्वद्र्यङ्कयमास् तथा ।  
> कृताष्टशून्यज्वलना नगाद्रिशशिवह्नयः ॥२.२०॥

> षट्पञ्चलोचनगुणाश् चन्द्रनेत्राग्निवह्नयः ।  
> यमाद्रिवह्निज्वलना रन्ध्रशून्यार्नवाग्नयः ॥२.२१॥

> रूपाग्निसागरगुणा वस्वग्निकृतवह्नयः ।  
> प्रोज्झ्योत्क्रमेण व्यासार्धाद् उत्क्रमज्यार्धपिण्डिकाः ॥२.२२॥

The numbers are expressed through भूतसङ्ख्या: a semantic numeral word or compound denotes a digit (or occasionally a multi-digit coefficient), with place values progressing from lower to higher. The final instruction in 2.22 derives the versed sines by subtracting the reversed sequence from the radius.

| Verse | Entries | Decoded values |
|---|---|---|
| 2.17 | 1–6 | 225, 449, 671, 890, 1105, 1315 |
| 2.18 | 7–10 | 1520, 1719, 1910, 2093 |
| 2.19 | 11–14 | 2267, 2431, 2585, 2728 |
| 2.20 | 15–18 | 2859, 2978, 3084, 3177 |
| 2.21 | 19–22 | 3256, 3321, 3372, 3409 |
| 2.22 | 23–24 | 3431, 3438 |

Examples of decoding:

| Expression | Place-value expansion | Result |
|---|---|---:|
| तत्त्वाश्विनः | 25 + 2 × 100 | 225 |
| अङ्काब्धिकृताः | 9 + 4 × 10 + 4 × 100 | 449 |
| रूपभूमिधरर्तवः | 1 + 7 × 10 + 6 × 100 | 671 |
| नगाद्रिशशिवह्नयः | 7 + 7 × 10 + 1 × 100 + 3 × 1000 | 3177 |
| रन्ध्रशून्यार्नवाग्नयः | 9 + 0 × 10 + 4 × 100 + 3 × 1000 | 3409 |
| वस्वग्निकृतवह्नयः | 8 + 3 × 10 + 4 × 100 + 3 × 1000 | 3438 |

Do not reverse the decimal digits within a multi-digit numeral word: तत्त्व = 25, and अश्विन् contributes 2 hundreds, giving 225 rather than 252. The separately observed annotation 224 is an online transcription error (§6.1).

**Source spelling:** SS2 prints रन्ध्रशून्यार्नवाग्नयः (with अर्नव). The standard spelling is अर्णव (normalized compound: रन्ध्रशून्यार्णवाग्नयः). The original source spelling is retained in the quotation and decoding table; both denote 4 here. This is not a numerical variant.

### 5.3 सूर्यसिद्धान्तः २.२३–२७ — उत्क्रमज्या entries [SS2]

> मुनयो रन्ध्रयमला रसषट्का मुनीश्वराः ।  
> द्व्यष्टैका रूपषड्दस्राः सागरार्थहुताशनाः ॥२.२३॥

> खर्तुवेदा नवाद्र्यर्था दिङ्नागास् त्र्यर्थकुञ्जराः ।  
> नगाम्बरवियच्चन्द्रा रूपभूधरशङ्कराः ॥२.२४॥

> शरार्णवहुताशैका भुजङ्गाक्षिशरेन्दवः ।  
> नवरूपमहीध्रैका गजैकाङ्कनिशाकराः ॥२.२५॥

> गुणाश्विरूपनेत्राणि पावकाग्निगुणाश्विनः ।  
> वस्वर्णवार्थयमलास् तुरङ्गर्तुनगाश्विनः ॥२.२६॥

> नवाष्टनवनेत्राणि पावकैकयमाग्नयः ।  
> गजाग्निसागरगुणा उत्क्रमज्यार्धपिण्डकाः ॥२.२७॥

The normalized numerical sequence is 7, 29, 66, 117, 182, 261, 354, 460, 579, 710, 853, 1007, 1171, 1345, 1528, 1719, 1918, 2123, 2333, 2548, 2767, 2989, 3213, 3438. The values are consistent with the rule of 2.22: V[n] = 3438 − J[24−n], including V[0] = 0.

### 5.4 आर्यभटीयम् गीतिकापादः २ — alphabetic numerals [AB1]

> वर्गाक्षराणि वर्गे अवर्गे अवर्गाक्षराणि कात् ङ्मौ यस् ।  
> खद्विनवके स्वरास् नव वर्गे अवर्गे नव अन्त्यवर्गे वा ॥१.२॥

The alphabetic notation assigns values to consonants and uses vowels to indicate successive place-value multipliers. For the sine-difference verse, the required consonant values are क–म = 1–25 in standard five-by-five order; य, र, ल, व, श, ष, स, ह = 30, 40, 50, 60, 70, 80, 90, 100. The vowel अ supplies factor 1 and इ supplies factor 100 in the relevant encodings. Conjuncts combine the values of their constituent consonants at the relevant place. The broader numerical scheme has additional vowel multipliers; these are not needed for this table.

### 5.5 आर्यभटीयम् गीतिकापादः १२ — encoded differences [AB1]

> मखि भखि फखि धखि णखि ञखि ङखि हस्झ स्ककि किष्ग श्घकि किघ्व ।  
> घ्लकि किग्र हक्य धकि किच स्ग झश ङ्व क्ल प्त फ छ कला अर्धज्यास् ॥१.१२॥

These are successive increments rather than cumulative values. Examples: मखि = 25 + 2×100 = 225; भखि = 24 + 200 = 224; फखि = 22 + 200 = 222; हस्झ = 100 + 90 + 9 = 199; प्त = 21 + 16 = 37; छ = 7.

**Numbering:** AB1 and the root verse in Bhāskara’s commentary [AB2C] number this verse 12, counting the introductory verses. The Parameśvara-associated edition [AB1ALT] labels the corresponding sine-difference verse 10; its encoded readings differ in places and are not silently merged into this profile. Throughout this dossier, AB 1.12 means the AB1/AB2C numbering and sequence.

Starting J[0] = 0, summing all 24 increments yields 3438. This supplies an independently structured representation of the same canonical sequence; it must remain separately attributed to AB, even when values coincide with SS.

## 6. Complete numerical ledger

![Twenty-four vertical sine ordinates on a quadrant](../assets/images/jya-24-table.png)

The following table is generated from the canonical direct sequence, its first and second differences, the corresponding alphabetic words and V[n] = R − J[24−n]. The modern reference columns use R = 3438, not an unrounded radius. `Δ² loss` = Δ[n−1] − Δ[n].

| n | कला | Angle | ज्या | AB word | Δ | Δ² loss | कोटिज्या | उत्क्रमज्या | Reference | Error |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0°00′ | 0 | — | — | — | 3438 | 0 | 0.000 | +0.000 |
| 1 | 225 | 3°45′ | 225 | मखि | 225 | — | 3431 | 7 | 224.856 | +0.144 |
| 2 | 450 | 7°30′ | 449 | भखि | 224 | 1 | 3409 | 29 | 448.749 | +0.251 |
| 3 | 675 | 11°15′ | 671 | फखि | 222 | 2 | 3372 | 66 | 670.721 | +0.279 |
| 4 | 900 | 15°00′ | 890 | धखि | 219 | 3 | 3321 | 117 | 889.820 | +0.180 |
| 5 | 1125 | 18°45′ | 1105 | णखि | 215 | 4 | 3256 | 182 | 1105.109 | -0.109 |
| 6 | 1350 | 22°30′ | 1315 | ञखि | 210 | 5 | 3177 | 261 | 1315.666 | -0.666 |
| 7 | 1575 | 26°15′ | 1520 | ङखि | 205 | 5 | 3084 | 354 | 1520.589 | -0.589 |
| 8 | 1800 | 30°00′ | 1719 | हस्झ | 199 | 6 | 2978 | 460 | 1719.000 | +0.000 |
| 9 | 2025 | 33°45′ | 1910 | स्ककि | 191 | 8 | 2859 | 579 | 1910.050 | -0.050 |
| 10 | 2250 | 37°30′ | 2093 | किष्ग | 183 | 8 | 2728 | 710 | 2092.922 | +0.078 |
| 11 | 2475 | 41°15′ | 2267 | श्घकि | 174 | 9 | 2585 | 853 | 2266.831 | +0.169 |
| 12 | 2700 | 45°00′ | 2431 | किघ्व | 164 | 10 | 2431 | 1007 | 2431.033 | -0.033 |
| 13 | 2925 | 48°45′ | 2585 | घ्लकि | 154 | 10 | 2267 | 1171 | 2584.825 | +0.175 |
| 14 | 3150 | 52°30′ | 2728 | किग्र | 143 | 11 | 2093 | 1345 | 2727.549 | +0.451 |
| 15 | 3375 | 56°15′ | 2859 | हक्य | 131 | 12 | 1910 | 1528 | 2858.593 | +0.407 |
| 16 | 3600 | 60°00′ | 2978 | धकि | 119 | 12 | 1719 | 1719 | 2977.395 | +0.605 |
| 17 | 3825 | 63°45′ | 3084 | किच | 106 | 13 | 1520 | 1918 | 3083.448 | +0.552 |
| 18 | 4050 | 67°30′ | 3177 | स्ग | 93 | 13 | 1315 | 2123 | 3176.298 | +0.702 |
| 19 | 4275 | 71°15′ | 3256 | झश | 79 | 14 | 1105 | 2333 | 3255.546 | +0.454 |
| 20 | 4500 | 75°00′ | 3321 | ङ्व | 65 | 14 | 890 | 2548 | 3320.853 | +0.147 |
| 21 | 4725 | 78°45′ | 3372 | क्ल | 51 | 14 | 671 | 2767 | 3371.940 | +0.060 |
| 22 | 4950 | 82°30′ | 3409 | प्त | 37 | 14 | 449 | 2989 | 3408.587 | +0.413 |
| 23 | 5175 | 86°15′ | 3431 | फ | 22 | 15 | 225 | 3213 | 3430.639 | +0.361 |
| 24 | 5400 | 90°00′ | 3438 | छ | 7 | 15 | 0 | 3438 | 3438.000 | +0.000 |

### 6.1 Transcription and numerical discrepancy ledger

The source text and its supplied numeric annotations must be kept separate. Some annotations are inconsistent with the actual Sanskrit number words. The following are observed in the online chapter transcriptions [SS2, SS2A]. The canonical values are also supported by the independent AB difference sequence and the complementary relation in SS 2.22.

| Location | Online annotation | Canonical value | Reason |
|---|---:|---:|---|
| SS 2.17 first | 224 | 225 | तत्त्व = 25, अश्विन् = 2; SS 2.15 directly yields 225 |
| SS 2.17 third | 691 | 671 | भूमिधर = 7 |
| SS 2.20 last | 3179 | 3177 | नग / अद्रि = 7 |
| SS 2.21 duplicate | 3372 repeated | 3372 once | SS2 displays five entries where the verse encodes four; the extra 3372 is an annotation duplication |
| SS 2.21 last | 3401 | 3409 | रन्ध्र = 9 |
| SS 2.24 second | omitted (460 followed by 710) | 579 | नव + अद्रि + अर्थ = 9 + 70 + 500; also 3438 − 2859 |
| SS 2.27 second | 3293 | 3213 | पावक = 3, एक = 1, यम = 2, अग्नि = 3; 3438 − 225 |

SS2 also omits the explicit ॥२.२३॥ closing marker after सागरार्थहुताशनाः; its adjacent link identifies the block as 2.23. The dossier supplies the verse-end label editorially, and does not infer manuscript verse boundaries from webpage formatting alone. The 2.21 duplication and 2.24 omission were rechecked directly on SS2.

These are discrepancies in **displayed annotations**, not established manuscript variants. The underlying Sanskrit as quoted supports the canonical numbers. Do not classify them as separate recensions until the original print witnesses have been collated. The online SS 2.16 apparatus also records alternate wording (लब्धोनितैर् युतैः; खण्डकैस्); keep such wording evidence in a separate witness ledger. A full manuscript-level collation is outside this dossier.

## 7. Recurrence and geometric construction

### 7.1 आर्यभटीयम् गणितपादः ११–१२ [AB2]

> समवृत्तपरिधिपादं छिन्द्यात् त्रिभुजात् चतुर्भुजात् च एव ।  
> समचापज्यार्धानि तु विष्कम्भार्धे यथा इष्टानि ॥२.११॥

> प्रथमाच्चापज्यार्धाद्यैरूनं खण्डितं द्वितीयार्धम् ।  
> तत्प्रथमज्यार्धांशैस्तैस्तैरूनानि शेषाणि ॥२.१२॥

**Editorial readings:** AB2 prints चतुर्भुजात्च, प्रथमात्चाप and तैस्तैसूनानि. For 2.11 the separated reading चतुर्भुजात् च is supported by AB2C. For 2.12 the corrected continuous reading is supported by the Parameśvara-associated Sanskrit text [AB2P]; AB2C prints the corresponding separated forms प्रथमात् चापज्यार्धात् and तैः तैः ऊनानि. The corrections are recorded rather than silently attributed to AB2.

The first verse concerns construction of half-chords in a quadrant from triangular and quadrilateral geometries and subdivision. The second describes how the successive half-chord differences diminish. The equations below are an explicit reconstruction of the arithmetic; they are not claimed as literal algebraic notation in the verse.

### 7.2 Native difference recurrence

Let J[n] denote the nth cumulative sine and d[n] the nth first difference. Interpreting SS 2.15–16 as the cumulative quotient rule:

$$J_0=0,\quad J_1=d_1=225$$
$$d_{n+1}=d_n-J_n/225$$
$$J_{n+1}=J_n+d_{n+1}$$

Equivalently, J[n+1] = 2J[n] − J[n−1] − J[n]/225. Each computed sine influences the next increment, so early truncation errors propagate.

Worked steps without intermediate rounding:

| n | Computed J | Textual J |
|---:|---:|---:|
| 1 | 225.000000 | 225 |
| 2 | 449.000000 | 449 |
| 3 | 671.004444 | 671 |
| 4 | 890.026647 | 890 |
| 5 | 1105.093175 | 1105 |
| 6 | 1315.248179 | 1315 |
| 24 | 3375.407295 | 3438 |

This unrounded recurrence fails to reproduce the endpoint by 62.592705 units. Alternative intermediate rounding policies give different sequences. They are experiments, not replacements for the explicit table. The implementation must not force the endpoint or modify the divisor and then claim to reproduce the exact textual algorithm.

`VALIDATION`: for a true sine sampled at angular step α = π/48, the exact modern second-difference coefficient is 2(1−cos α) ≈ 0.0042821535, while 1/225 ≈ 0.0044444444. Their difference explains the phase/amplitude drift. This is a mathematical diagnosis, not a claim that the text used modern analysis.

### 7.3 Geometric construction without trigonometric library calls [DERIVED]

From AB 2.9, a full chord of 60° equals R. Hence J(30°)=R/2. Also J(90°)=R. From AB 2.17, complementary and half-angle values may be derived using only squares and square roots:

$$K(\theta)=\sqrt{R^2-J(\theta)^2}$$
$$J(\theta/2)=\sqrt{\frac{R(R-K(\theta))}{2}}$$

This permits subdivision of 90° into 45°, 22°30′, 11°15′ and of 30° into 15°, 7°30′, 3°45′. For any two arguments a,b with signed components J and K, rotation geometry additionally gives:

$$J(a+b)=\frac{J(a)K(b)+K(a)J(b)}{R}$$
$$K(a+b)=\frac{K(a)K(b)-J(a)J(b)}{R}$$

The latter two equations are modern algebraic expressions of plane geometry, not quoted rules from these specific verses. They enable a separately labelled geometric reconstruction; high-precision square roots should be retained until the end. Do not claim this reconstruction proves the exact historical process used to produce every tabular integer.

## 8. Interpolation and inverse operations

### 8.1 सूर्यसिद्धान्तः २.२९–३० — केन्द्र, भुजज्या and कोटिज्या [SS2]

> ग्रहं संशोध्य मन्दोच्चात् तथा शीघ्राद् विशोध्य च ।  
> शेषं केन्द्रपदं तस्माद् भुजज्या कोटिर् एव च ॥२.२९॥

> गताद् भुजज्या विषमे गम्यात् कोटिः पदे भवेत् ।  
> युग्मे तु गम्याद् बाहुज्या कोटिज्या तु गताद् भवेत् ॥२.३०॥

The anomaly or केन्द्र is formed using the relevant longitude difference. Quadrant-dependent elapsed and remaining arcs determine the base and perpendicular sine magnitudes. The signs of corrections must be supplied by the specific planetary procedure, not discarded by quadrant folding.

### 8.2 सूर्यसिद्धान्तः २.३१–३२ — forward lookup [SS2]

> लिप्तास् तत्त्वयमैर् भक्ता लब्धं ज्यापिण्डिकं गताम् ।  
> गतगम्यान्तराभ्यस्तं विभजेत् तत्त्वलोचनैः ॥२.३१॥

> तदवाप्तफलं योज्यं ज्यापिण्डे गतसंज्ञके ।  
> स्यात् क्रमज्याविधिर् अयम् उत्क्रमज्यास्व् अपि स्मृतः ॥२.३२॥

`TEXT`: divide the argument in minutes by 225; take the previous tabular sine; multiply the remainder by the difference between following and preceding entries, divide by 225, and add. The same method applies to the versed sine table.

For 0 ≤ A < 5400, let n = floor(A/225), r = A − 225n. Then:

$$J(A)=J_n+\frac{r(J_{n+1}-J_n)}{225}$$

For A = 5400 return J[24] without reading a nonexistent J[25]. The identical interpolation of V gives V(A). Since both sequences are complementary and have equal spacing, V(A) = R − J(5400−A) throughout the quadrant under exact arithmetic.

Example for 24° = 1440 कला:

```text
n = 6; r = 90
J[6] = 1315; J[7] = 1520
J(1440) = 1315 + 90 × (1520 − 1315)/225 = 1397
```

### 8.3 सूर्यसिद्धान्तः २.३३ — inverse ज्या [SS2]

> ज्यां प्रोज्झ्य शेषं तत्त्वाश्विहतं तद्विवरोद्धृतम् ।  
> संख्यातत्त्वाश्विसंवर्गे संयोज्य धनुर् उच्यते ॥२.३३॥

For target y, choose the preceding entry J[n] and following entry J[n+1]. The arc is:

$$A=225n+\frac{225(y-J_n)}{J_{n+1}-J_n}$$

Example: y = 1397; n = 6, J[6] = 1315, J[7] = 1520. The remainder 82 yields 225×82/205 = 90. Thus the inverse arc is 1440 कला = 24°.

This inverse returns the principal quadrantal arc only. For example, J(30°)=J(150°); branch selection requires supplementary information. A signed principal inverse can be defined by odd symmetry as an engine convention.

## 9. Astronomical applications

### 9.1 सूर्यसिद्धान्तः २.१४, २.२८ — true positions and declination [SS2]

> तत्तद्गतिवशान् नित्यं यथा दृक्तुल्यतां ग्रहाः ।  
> प्रयान्ति तत् प्रवक्ष्यामि स्फुटीकरणम् आदरात् ॥२.१४॥

The verse introduces correction of planetary positions toward the observed positions. It supplies context for the sine rules that follow, but not a guarantee of modern ephemeris accuracy.

> परमापक्रमज्या तु सप्तरन्ध्रगुणेन्दवः ।  
> तद्गुणा ज्या त्रिजीवाप्ता तच्चापं क्रान्तिर् उच्यते ॥२.२८॥

सप्त = 7, रन्ध्र = 9, गुण = 3, इन्दु = 1: decoded in ascending place order, 1397. Multiply the longitude sine by 1397, divide by radius, then find the corresponding arc.

$$J(\delta)=\frac{1397 J(\lambda)}{3438}$$
$$\delta=J^{-1}\left(\frac{1397J(\lambda)}{3438}\right)$$

λ is measured from the equinoctial origin appropriate to the declination calculation; a sidereal longitude cannot be substituted without the required frame transformation. This rule gives the ecliptic-point declination; a body with nonzero latitude needs the subsequent latitude treatment.

| λ | J(λ) | J(δ) | δ under native interpolation |
|---:|---:|---:|---:|
| 0° | 0 | 0 | 0° |
| 30° | 1719 | 698.5 | 11°43′15.2″ approximately |
| 90° | 3438 | 1397 | 24° |
| 180° | 0 | 0 | 0° |
| 270° | −3438 | −1397 | −24° |

The recovery of 1397 at 24° is exact for the tabular interpolation, not for every modern sine formula. Store the literal textual constant instead of recalculating it using a modern epoch-dependent obliquity.

### 9.2 Downstream applications: scope and prerequisites

| Application | Native sine operations | Further source rules required |
|---|---|---|
| ग्रहस्फुट | ज्या, कोटिज्या, inverse ज्या | SS 2.34 onward: model constants, corrections and signs |
| क्रान्ति | scaled ज्या, inverse ज्या | SS 2.28; latitude extensions separately |
| चर / दिनमान | ज्या, कोटिज्या, inverse | SS 2.59–63 and local latitude rules |
| लग्न / उदयमान | signed quadrant geometry | appropriate rising-time and horizon rules |
| ग्रहण | chord geometry, projection, inverse | SS chapters 4–6, contact and parallax rules |
| दृक्कर्म / visibility | angular/time conversion | relevant positional corrections, SS 9.4–5 |
| पञ्चाङ्ग | cyclic कला arithmetic | SS 2.64–69 and regional calendrical rules |

The primitive library is a prerequisite, not a complete implementation of any of these models. Ecliptic longitude, right ascension, horizon altitude and sidereal rotation angle are distinct coordinate quantities. The existence of the bow metaphor does not establish any physical archery trajectory, star-distance model or cosmological scale.

## 10. Native library architecture

### 10.1 Ownership and dependency direction [ENGINE]

The standalone library separates immutable source profiles, angle and time units, native interpolation, geometric reconstruction and declination. Modern mathematics and external ephemerides are validation only; they must not silently replace native results.

```mermaid
flowchart TD
    S[Source registry: SS and AB] --> M[Native arithmetic: Kala, Jya, Prana]
    M --> A[Geometry and declination]
    V[Independent validation] -. compares only .-> M
    V -. compares only .-> A
```

### 10.2 Repository layout

The standalone `siddhanta-ganita` v1 repository provides the executable [`src/`](../src/) package, [`tests/`](../tests/), independent [`validation/`](../validation/), machine-readable [`data/`](../data/), [API contracts](../docs/API.md) and [formula register](../docs/FORMULAS.md). The root [README](../README.md) provides commands and the visual guide.

### 10.3 Profiles and provenance

| Profile identifier (proposed) | Data and algorithm | Status |
|---|---|---|
| `SS_TABLE_3438_V1` | Explicit canonical SS integers + linear interpolation | Primary SS production candidate |
| `AB_DIFF_3438_V1` | Cumulative AB alphabetic differences | Independent AB source profile |
| `SS_RECURRENCE_EXACT_V1` | SS 2.15–16, exact rational division | Research only; endpoint drift |
| `GEOMETRIC_RECONSTRUCTION_V1` | Square-root and rotation formulas | Derived, not textual table |
| `MODERN_REFERENCE_R3438` | Modern sine on identical radius | Validation only |

Record source ID, chapter/verse, witness ID, decoded data, table revision, interpolation policy, rounding policy, frame, time model, units and algorithm version with computed results. The input angle must not be confused with the returned scaled linear ordinate.

For example:

```json
{
  "profile": "SS_TABLE_3438_V1",
  "operation": "jya",
  "argument": {"value": 1440, "unit": "kala"},
  "result": {"value": 1397, "unit": "scaled_ordinate"},
  "radius": 3438,
  "source_refs": ["SS.2.15", "SS.2.17-22", "SS.2.31-32"],
  "interpolation": "linear_exact",
  "rounding": "none",
  "evidence": "TEXT_RULE_ON_DECODED_TABLE"
}
```

### 10.4 Type and numeric contracts

Use independent types `AngleKala`, `PranaDuration`, `ScaledOrdinate`, `CivilInstant`, and a coordinate frame. Angle and time are convertible only through an explicit rotational model. The canonical full turn is 21600 kala; a signed ordinate is in [−3438, 3438]; versed sine across a full circle is in [0, 6876]. Preserve fractions or fixed-point with documented rounding. Quantize only at a declared output boundary, not at every arithmetic step unless a source-specific algorithm requires that rounding. Exact inverse must reject invalid input rather than clamp it silently.

## 11. Reference implementation

The following original self-contained Python listing is retained for research reproducibility. The v1 standalone package uses validated immutable profiles, a strict exact-input contract, modular docstrings, and separately labelled geometric and numeral functions; see the [API guide](../docs/API.md). The listing below uses only standard-library rational arithmetic and binary search in the production path. No modern sine, cosine, inverse trigonometric function, or external ephemeris is used. It covers the textual table, signed full-circle lookup, inverse branch, versed sine, declination, and the separately labelled recurrence experiment.

```python
from bisect import bisect_right
from fractions import Fraction as F

R = 3438
STEP = 225
QUADRANT = 5400
HALF = 10800
TURN = 21600
PRANA_PER_SIDEREAL_DAY = 21600

SS_JYA = (
    0, 225, 449, 671, 890, 1105, 1315, 1520, 1719,
    1910, 2093, 2267, 2431, 2585, 2728, 2859, 2978,
    3084, 3177, 3256, 3321, 3372, 3409, 3431, 3438,
)
AB_DIFF = (
    225, 224, 222, 219, 215, 210, 205, 199, 191,
    183, 174, 164, 154, 143, 131, 119, 106, 93,
    79, 65, 51, 37, 22, 7,
)


def accumulate_differences(differences):
    values = [0]
    for delta in differences:
        values.append(values[-1] + delta)
    return tuple(values)


AB_JYA = accumulate_differences(AB_DIFF)
SS_VERSED = tuple(R - x for x in reversed(SS_JYA))


def quadrant_lookup(arc_kala, table=SS_JYA):
    a = F(arc_kala)
    if not 0 <= a <= QUADRANT:
        raise ValueError("quadrantal arc must be in [0, 5400]")
    if a == QUADRANT:
        return F(table[-1])
    n = int(a // STEP)
    r = a - n * STEP
    return table[n] + r * (table[n + 1] - table[n]) / STEP


def jya(arc_kala, table=SS_JYA):
    a = F(arc_kala) % TURN
    if a <= QUADRANT:
        return quadrant_lookup(a, table)
    if a <= HALF:
        return quadrant_lookup(HALF - a, table)
    if a <= HALF + QUADRANT:
        return -quadrant_lookup(a - HALF, table)
    return -quadrant_lookup(TURN - a, table)


def koti_jya(arc_kala, table=SS_JYA):
    return jya(QUADRANT - F(arc_kala), table)


def utkrama_jya(arc_kala, table=SS_JYA):
    return R - koti_jya(arc_kala, table)


def inverse_jya(value, table=SS_JYA):
    y = F(value)
    if not -R <= y <= R:
        raise ValueError("ordinate must be in [-3438, 3438]")
    if y < 0:
        return -inverse_jya(-y, table)
    if y == R:
        return F(QUADRANT)
    n = bisect_right(table, y) - 1
    return n * STEP + STEP * (y - table[n]) / (table[n + 1] - table[n])


def declination_ss(equinoctial_longitude_kala):
    # SS 2.28: ecliptic-point declination; not arbitrary latitude.
    return inverse_jya(F(1397, R) * jya(equinoctial_longitude_kala))


def sidereal_prana_to_rotation_kala(prana):
    # Unwrapped duration/rotation increment, not a civil instant.
    return F(prana)


def prana_to_seconds(prana, day_seconds):
    day = F(day_seconds)
    if day <= 0:
        raise ValueError("day duration must be positive")
    return F(prana) * day / PRANA_PER_SIDEREAL_DAY


def recurrence_exact(count=24):
    # Research only: unrounded interpretation of SS 2.15-16.
    if not 1 <= count <= 24:
        raise ValueError("count must be in [1, 24]")
    j = [F(0), F(225)]
    delta = F(225)
    for n in range(1, count):
        delta -= j[n] / STEP
        j.append(j[n] + delta)
    return tuple(j)
```

### 11.1 Unit tests (native arithmetic only)

```python
assert AB_JYA == SS_JYA
assert len(SS_JYA) == 25
assert sum(AB_DIFF) == 3438
assert all(a < b for a, b in zip(SS_JYA, SS_JYA[1:]))
assert jya(0) == jya(TURN) == 0
assert jya(QUADRANT) == R
assert jya(HALF + QUADRANT) == -R
assert jya(-1800) == -1719
assert jya(1440) == 1397
assert inverse_jya(1397) == 1440
assert declination_ss(QUADRANT) == 1440
assert declination_ss(3 * QUADRANT) == -1440
assert utkrama_jya(HALF) == 2 * R
assert prana_to_seconds(3438, 86400) == 13752
assert recurrence_exact()[-1] != R

for n in range(25):
    arc = n * STEP
    assert jya(arc) == SS_JYA[n]
    assert inverse_jya(SS_JYA[n]) == arc
    assert utkrama_jya(arc) == SS_VERSED[n]

for arc in range(QUADRANT + 1):
    assert inverse_jya(jya(arc)) == arc
    assert utkrama_jya(arc) == quadrant_lookup(arc, SS_VERSED)
    assert jya(arc + TURN) == jya(arc)
    assert jya(-arc) == -jya(arc)
```

The embedded native unit tests were executed successfully while preparing this dossier. This tests exact rational round-tripping of the tabular interpolant, not exact inversion of the physical sine. The embedded functions expect the two validated 3438 tables; the packaged public TableProfile validates monotonicity, length, endpoints and the fixed radius. For external decimal input, prefer a string or exact Decimal representation to avoid implicit binary-float conversion.

## 12. Validation and acceptance

### 12.1 Modern numerical comparison (validation only)

The following results were computed for this dossier using the explicit canonical table and `math.sin` with the same radius 3438. Modern functions were not used to generate the source table.

| Check | Result |
|---|---:|
| Maximum absolute error at 25 tabular nodes (including zero) | 0.702167 ordinate units |
| Node with maximum absolute error | n=18, 67°30′ |
| Maximum absolute error at every integer kala, 0–5400, using linear interpolation | 1.689376 ordinate units |
| Argument at maximum sampled interpolation error | 4614 kala = 76°54′ |
| Unrounded recurrence endpoint | 3375.407295 |
| Canonical endpoint | 3438 |

The ordinate error is not itself an angular error. Inverse error can be amplified near the maximum sine, where the slope is small. Do not advertise sub-arcminute angular accuracy solely because the sine-node residual is less than one scaled ordinate unit. The dense integer-kala check is a sample grid; it is not a proof of the continuous worst-case bound.

### 12.2 Validation gates

1. **Text:** verse IDs and original Devanagari, independent witness IDs, source-specific constants, discrepancies explicitly recorded.
2. **Table:** count, zero/radius endpoints, monotonicity and agreement of the independently decoded AB differences with canonical SS values.
3. **Arithmetic:** every node, interpolation, inverse, symmetry, endpoint behavior, invalid input, rounding isolation, and provenance.
4. **Geometry:** distinguish exact geometric identities from approximate integer table closure. Never modify source values to satisfy an exact equation.
5. **Astronomy:** validate each SS model separately. A successful declination example does not validate manda/śīghra corrections, eclipse geometry, sunrise or lagna.
6. **External comparisons:** fix epoch, observer location, coordinate frame, time scale, ayanāṃśa, and sunrise convention. Report errors in explicit units. Keep production and validation dependency graphs separate.

No Swiss Ephemeris/Dṛk comparison or actual planetary epoch scan was performed for this dossier.

### 12.3 Recommended acceptance examples for downstream applications

- SS 2.28: recover 1397 at 24° and a maximum declination of exactly 24° under the canonical interpolant.
- SS 9.5: convert 360 prana to 6 rotational time-degrees without applying this to arbitrary ecliptic sign rising times.
- Compare signed J and K in all quadrants, including negative angles and multiple revolutions.
- Benchmark integer/rational implementations against a fixed-point implementation with an explicitly chosen numerical tolerance. Do not compare performance against external ephemerides as if they were only sine lookup libraries.
- Preserve separate model IDs for SS/BSS/AB, including older and modified parameter sets. A shared sine table does not imply identical orbital models.

## 13. Historical claims and research boundaries

| Claim | Assessment |
|---|---|
| 3438 is the terminal tabulated half-chord | Explicit numerical evidence: SS 2.22 and AB 1.12 |
| 24 steps of 225 kala | Explicit SS 2.15–16 plus the table |
| The first half-chord equals its tabular argument | Explicit approximation; not exact continuous geometry |
| A bow, bowstring and arrow describe circle geometry | Supported by the Sanskrit terms and AB 2.17 |
| One prana corresponds to one kala of stellar-sphere rotation | Direct AB 1.6; SS 1.11–12 + 1.28 and 9.5 support the computational scale |
| R = 3438 is approximately one radian when expressed as arc length | Separate reference comparison; no authority over native definitions |
| The Sanskrit ज्या terminology passed through Arabic into Latin and English | Historical etymological claim beyond the cited Sanskrit passages; requires separate linguistic witnesses |
| Sanskrit texts give modern physical orbital geometry exactly | Not established; each model has its own constants, assumptions and numerical error |

The repository’s four technical diagrams are linked at their relevant sections. They are original computational illustrations, not reproductions of historical drawings. In the bow geometry θ is half the full central angle; in the quadrant the 24 vertical ordinates show scaled sine values. The sagitta is only the segment from the chord midpoint to the arc midpoint. The time diagram distinguishes the nominal civil conversion from the modern sidereal illustration. The linguistic history of the word sine and the first printed use of radian are not established by the Sanskrit verses; this dossier deliberately leaves their independent historical verification out of scope.

The text of the received SS and the date 499 CE associated with AB must not be used to assert a date for every constituent mathematical rule or an identical date for both works.

## 14. Source registry

All verse references use chapter/pāda and verse numbers, not page numbers in an unspecified edition. Sanskrit is quoted from ancient works; spacing, punctuation and some routine sandhi presentation are lightly normalized. The quoted verses are not a diplomatic edition or a complete recension of either work. The dossier includes the relevant verses for the present trigonometry/time topic; it does not reproduce every verse in the two astronomical treatises. The mathematical explanations are original derivations, not translations copied from a modern commentator.

| ID | Source and exact scope |
|---|---|
| SS1 | [सूर्यसिद्धान्तः — मध्यमाधिकारः](https://surya-siddhanta.vidhyamitra.com/1/), 1.10–13 and 1.28; Devanagari electronic text. |
| SS2 | [सूर्यसिद्धान्तः — स्पष्टाधिकारः](https://surya-siddhanta.vidhyamitra.com/2/), 2.14–33; Devanagari electronic text. The online decoded annotations are not treated as authoritative. |
| SS2A | [Sanskrit witness with variant annotations](https://www.siva.sh/surya-siddhanta/2/16-20), 2.16–20; useful for the displayed numeral discrepancy ledger. |
| SS9 | [सूर्यसिद्धान्तः — उदयास्ताधिकारः](https://surya-siddhanta.vidhyamitra.com/9/), 9.5; Devanagari electronic text. |
| AB1 | [आर्यभटीयम् — गीतिकापादः](https://sa.wikisource.org/wiki/%E0%A4%86%E0%A4%B0%E0%A5%8D%E0%A4%AF%E0%A4%AD%E0%A4%9F%E0%A5%80%E0%A4%AF%E0%A4%AE%E0%A5%8D/%E0%A4%AA%E0%A4%BE%E0%A4%A6%E0%A4%83_%E0%A5%A7), 1.2, 1.6, 1.12; electronic Sanskrit text. Alphabetic numerals retained as printed. |
| AB2 | [आर्यभटीयम् — गणितपादः](https://sa.wikisource.org/wiki/%E0%A4%86%E0%A4%B0%E0%A5%8D%E0%A4%AF%E0%A4%AD%E0%A4%9F%E0%A5%80%E0%A4%AF%E0%A4%AE%E0%A5%8D/%E0%A4%AA%E0%A4%BE%E0%A4%A6%E0%A4%83_%E0%A5%A8), 2.9–12, 2.17; electronic Sanskrit text, with lightly normalized spacing and sandhi. |
| AB2C | [आर्यभटीयम् with Bhāskara's commentary](https://sa.wikisource.org/wiki/%E0%A4%86%E0%A4%B0%E0%A5%8D%E0%A4%AF%E0%A4%AD%E0%A4%9F%E0%A5%80%E0%A4%AF%E0%A4%AE%E0%A5%8D_%E0%A4%AD%E0%A4%BE%E0%A4%B8%E0%A5%8D%E0%A4%95%E0%A4%B0-%E0%A4%B5%E0%A4%BF%E0%A4%B0%E0%A4%9A%E0%A4%BF%E0%A4%A4-%E0%A4%AD%E0%A4%BE%E0%A4%B7%E0%A5%8D%E0%A4%AF%E0%A5%8B%E0%A4%AA%E0%A5%87%E0%A4%A4%E0%A4%AE%E0%A5%8D); supplementary commentary witness, not merged into the root text. |
| AB1P | [आर्यभटीयम् scan-backed page 72](https://sa.wikisource.org/wiki/%E0%A4%AA%E0%A5%83%E0%A4%B7%E0%A5%8D%E0%A4%A0%E0%A4%AE%E0%A5%8D%3A%E0%A4%86%E0%A4%B0%E0%A5%8D%E0%A4%AF%E0%A4%AD%E0%A4%9F%E0%A5%80%E0%A4%AF%E0%A4%AE%E0%A5%8D.djvu/72); root verse 6 and पदच्छेद support भवांशे. Electronic page checked; scan image not independently inspected. |
| AB1ALT | [परमेश्वर-associated आर्यभटीयम्, page 36](https://ambuda.org/proofing/aarybhttiiym/36/revision/3088); sine-difference verse labelled 10; provisional proofread transcription, not used to overwrite AB1. |
| AB2P | [आर्यभटीयम् — परमेश्वर टीका, गणितपाद](https://bharatkosha.org/hi/granth/aryabhatiya-aryabhata-hindi/adhyay/२-गणित-पाद-ज्यामिति-त्रिकोणमिति-व-बीजगणित); Sanskrit root text of 2.12 used for corrected continuous reading. Hindi translation not used as evidence. |

All online resources consulted on 2026-11-26. AB1, AB2 and AB2C were recovered via their percent-encoded Wikisource URLs and their relevant Sanskrit passages checked. The GRETIL entry and the English translation previously listed are removed; uncollated witnesses are not presented as verified authorities. The SS2 and SS2A sites also host non-Sanskrit material; only their Sanskrit text and displayed numerical annotations are used here. Digital mirrors can share a common textual ancestor; agreement between websites is not proof of independent manuscript attestation. For a publication-grade collation, record scans of original editions with page/folio, exact reading, editorial notes and variant apparatus before freezing a definitive critical text.

### 14.1 GitHub integration recommendation

Use this document as `research/SANSKRIT_TRIGONOMETRY.md` and link to it from the project README. For a standalone Sanskrit mathematics repository, it may also serve as the main README after adding project-specific installation and licensing information. Final standalone repository name: `siddhanta-ganita`. The bundled README links this dossier, and all four image paths resolve relative to `research/`. Do not automatically apply the project's source-code license to third-party electronic editions or commentary. Retain the source links and respect any applicable transcription license.

**Conclusion:** The source-supported foundation is a 21600-unit revolution, a 21600-prana sidereal day, a 3438-radius half-chord table and explicit rules for direct/inverse interpolation. These form a practical standalone native arithmetic library, provided its distinct textual profiles, derived geometry and independent validation remain separate.

### Expanded commentary collation

See the [chronological registry](collation/commentary_chronology.csv), [34-locus coverage](collation/passage_coverage.csv), [apparatus variants](collation/apparatus_variants.csv) and [expanded collation report](collation/MANUSCRIPT_COLLATION.md). The 119 value is corroborated by early Sanskrit commentary; 117 remains an unresolved printed discrepancy. Direct folio collation remains open.

### Broader mathematical astronomy research

This dossier remains the v1 trigonometric foundation. Further mathematical subjects and the two early Mumbai manuscript witnesses are registered in the [expanded research scope](collation/EXPANDED_RESEARCH_SCOPE.md). The original 34-locus ledger is not expanded until actual new passages are identified. No new formula or Sanskrit reading is inferred from catalogue metadata.


## Expanded mathematical astronomy

See [the Sanskrit-led mathematical astronomy supplement](ASTRONOMICAL_MATHEMATICS.md) for the eight new domain kernels and explicit milestone gates.


## Consolidated verse collection and expansion

The [102-locus Sanskrit anthology](SANSKRIT_VERSES.md) includes this original trigonometric baseline and the expanded mathematical astronomy passages, with separate translations, meanings, witness qualifications and formula references. See the [expanded astronomy supplement](ASTRONOMICAL_MATHEMATICS.md) for tested kernels and [milestone ledger](../data/milestone_status.csv) for the open gates. Modern comparisons do not define or assess native meanings.

## Extended source studies

[Expanded Sanskrit anthology](SANSKRIT_VERSES.md) · [Research index](RESEARCH_INDEX.md) · [Trigonometry](TRIGONOMETRY.md) · [Circular geometry](CIRCULAR_GEOMETRY.md) · [Proofs](MATHEMATICAL_PROOFS.md). The lexical decoding of दिङ्नागास् in SS 2.24 remains an open witness question; the adopted ordinate 710 is preserved by the table complement rule.
