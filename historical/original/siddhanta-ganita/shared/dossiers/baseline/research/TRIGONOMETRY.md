# ज्यागणितम् — Trigonometry

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 2.15](SANSKRIT_VERSES.md#ss-2-15), [SS 2.16](SANSKRIT_VERSES.md#ss-2-16), [SS 2.17](SANSKRIT_VERSES.md#ss-2-17), [SS 2.18](SANSKRIT_VERSES.md#ss-2-18), [SS 2.19](SANSKRIT_VERSES.md#ss-2-19), [SS 2.20](SANSKRIT_VERSES.md#ss-2-20), [SS 2.21](SANSKRIT_VERSES.md#ss-2-21), [SS 2.22](SANSKRIT_VERSES.md#ss-2-22), [SS 2.23](SANSKRIT_VERSES.md#ss-2-23), [SS 2.24](SANSKRIT_VERSES.md#ss-2-24), [SS 2.25](SANSKRIT_VERSES.md#ss-2-25), [SS 2.26](SANSKRIT_VERSES.md#ss-2-26), [SS 2.27](SANSKRIT_VERSES.md#ss-2-27), [SS 2.30](SANSKRIT_VERSES.md#ss-2-30), [SS 2.31](SANSKRIT_VERSES.md#ss-2-31), [SS 2.32](SANSKRIT_VERSES.md#ss-2-32), [SS 2.33](SANSKRIT_VERSES.md#ss-2-33), [AB 1.2](SANSKRIT_VERSES.md#ab-1-2), [AB 1.12](SANSKRIT_VERSES.md#ab-1-12), [AB 2.12](SANSKRIT_VERSES.md#ab-2-12). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Native circle and the table

The source prescribes the step as one eighth of a राशि, not a modern angular conversion as its defining operation. A राशि contains 1800 कला, so the step is 225 कला. Four equal quarters partition the भगण of 21600 कला; each quarter contains 5400 कला, hence 24 steps. The table lists half-chords (ज्यार्ध), not full chords. In **SS 2.22** the last ordinary ordinate is 3438. Reverse the ordinary table and subtract each entry from 3438 to obtain उत्क्रमज्या. भास्कर प्रथम explicitly identifies half-chords as the objects of computation (see the anthology's commentary section). The AB numeral system gives the successive differences, a distinct textual witness for the table. 

![Native quadrant with 24 half-chords](../assets/images/jya-24-table.png)

| n | कला | ज्या J | कोटिज्या K | उत्क्रमज्या V | AB encoded difference | Difference |
|---:|---:|---:|---:|---:|---|---:|
| 0 | 0 | 0 | 3438 | 0 | — | — |
| 1 | 225 | 225 | 3431 | 7 | मखि | 225 |
| 2 | 450 | 449 | 3409 | 29 | भखि | 224 |
| 3 | 675 | 671 | 3372 | 66 | फखि | 222 |
| 4 | 900 | 890 | 3321 | 117 | धखि | 219 |
| 5 | 1125 | 1105 | 3256 | 182 | णखि | 215 |
| 6 | 1350 | 1315 | 3177 | 261 | ञखि | 210 |
| 7 | 1575 | 1520 | 3084 | 354 | ङखि | 205 |
| 8 | 1800 | 1719 | 2978 | 460 | हस्झ | 199 |
| 9 | 2025 | 1910 | 2859 | 579 | स्ककि | 191 |
| 10 | 2250 | 2093 | 2728 | 710 | किष्ग | 183 |
| 11 | 2475 | 2267 | 2585 | 853 | श्घकि | 174 |
| 12 | 2700 | 2431 | 2431 | 1007 | किघ्व | 164 |
| 13 | 2925 | 2585 | 2267 | 1171 | घ्लकि | 154 |
| 14 | 3150 | 2728 | 2093 | 1345 | किग्र | 143 |
| 15 | 3375 | 2859 | 1910 | 1528 | हक्य | 131 |
| 16 | 3600 | 2978 | 1719 | 1719 | धकि | 119 |
| 17 | 3825 | 3084 | 1520 | 1918 | किच | 106 |
| 18 | 4050 | 3177 | 1315 | 2123 | स्ग | 93 |
| 19 | 4275 | 3256 | 1105 | 2333 | झश | 79 |
| 20 | 4500 | 3321 | 890 | 2548 | ङ्व | 65 |
| 21 | 4725 | 3372 | 671 | 2767 | क्ल | 51 |
| 22 | 4950 | 3409 | 449 | 2989 | प्त | 37 |
| 23 | 5175 | 3431 | 225 | 3213 | फ | 22 |
| 24 | 5400 | 3438 | 0 | 3438 | छ | 7 |

## अक्षरसङ्ख्या and भूतसङ्ख्या

The consonant register in AB 1.2 assigns the five classes sequential integers 1–25 and the nonclass letters य, र, ल, व, श, ष, स, ह the values 30–100 in steps of ten. The required vowel multipliers for this verse are अ = 1 and इ = 100. Thus मखि is 25 + 2×100, प्त = 21 + 16, and धकि = 19 + 100. These are encoded numbers, not meaningful prose words. The code does not claim to decode every historical vowel scheme. The SS compound-number convention uses units-first place values, treating multi-digit number words with their appropriate place width: तत्त्वाश्विनः = 25 + 2×100. The new lexical notes retain an unresolved reading in SS 2.24 rather than force a word-value mapping to 710; the numerical register itself continues to use 710, independently supported by the reverse complement 3438−2728. See the [variant register](SANSKRIT_VERSES.md#section-4).

## Interpolation and inverse

Write an argument A in one quadrant as 225n+r. The lower and upper ordinates are J[n], J[n+1]. The exact rational interpolation is J[n]+r(J[n+1]−J[n])/225. On each interval, positivity of the difference makes the interpolant strictly increasing, so solving for r gives the inverse formula. The same computation is prescribed for the versed table. A=1440 uses n=6, r=90; add 90×205/225=82 to 1315 to obtain 1397. Recover A from 1397 by multiplying 82 by 225 and dividing by 205. At endpoints return the stored node directly.

![Forward and inverse interpolation](../assets/images/jya-interpolation.svg)

## Quadrants, sign and complementary values

SS 2.30 exchanges the elapsed and remaining arc in alternate quadrants. In the engine, normalize to a single भगण, fold the argument to [0,5400], and apply the sign separately. At A=7200, J=2978 and K=−1719 in the signed representation. This sign convention does not replace planetary direction rules. K(A)=J(5400−A), V(A)=R−K(A). The extension to a whole turn is engineering, not a separately quoted full-circle table.

## Recurrence and textual table

The initial loss is 1. The unrounded reconstruction tests d[n+1]=d[n]−J[n]/225 and J[n+1]=J[n]+d[n+1]. Its last ordinate is about 3375.407295; the textual table reaches 3438. Do not correct the recurrence by fitting its coefficient or renormalizing the endpoint. Keep three separate objects: SS integer table, AB cumulative differences and geometric or recurrence reconstructions. The printed 117 would lower the AB cumulative endpoint to 3436; early commentary and the adopted root encoding support 119. The alternative reading remains separately recorded.

**API:** [`src/jya.py`](../src/jya.py), [`src/numerals.py`](../src/numerals.py), [`src/profiles.py`](../src/profiles.py), [`src/recurrence.py`](../src/recurrence.py). Tests check 5401 integer कला positions per profile, endpoint behaviour, exact inverse of the interpolant and decoded differences. This is not manuscript collation or a statement of continuous geometric equality.
