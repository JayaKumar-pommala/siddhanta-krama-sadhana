# उदयास्तगणितम् — Rising, setting and लग्न

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 9.5](SANSKRIT_VERSES.md#ss-9-5), [SS 3.43](SANSKRIT_VERSES.md#ss-3-43), [SS 3.44](SANSKRIT_VERSES.md#ss-3-44), [SS 3.45](SANSKRIT_VERSES.md#ss-3-45), [SS 3.46](SANSKRIT_VERSES.md#ss-3-46), [SS 3.47](SANSKRIT_VERSES.md#ss-3-47), [SS 3.48](SANSKRIT_VERSES.md#ss-3-48), [SS 9.6](SANSKRIT_VERSES.md#ss-9-6), [SS 9.7](SANSKRIT_VERSES.md#ss-9-7), [SS 9.8](SANSKRIT_VERSES.md#ss-9-8), [SS 9.9](SANSKRIT_VERSES.md#ss-9-9). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## लङ्कोदय and local durations

The reference procedure in SS 3.43–44 gives the received three initial durations 1670,1795,1935 प्राण. The successive चर arc values at one, two and three sign spans yield incremental चरखण्ड values. For each first group subtract the corresponding increments, reverse the order and add them for the next group; reverse all six to obtain the remaining six (3.45). This gives twelve strictly positive durations at ordinary localities and preserves the sum 21600. Positivity is checked; the simple representation is not valid for non-rising cases. The computation of the reference numbers themselves requires preceding source operands and is not independently re-derived here.

![Reference and local rising durations](../assets/images/local-rising-periods.svg)

| राशि | Reference प्राण | Local प्राण at φ=1800 कला |
|---|---:|---:|
| मेष | 1670 | 1257.294 |
| वृषभ | 1795 | 1455.026 |
| मिथुन | 1935 | 1794.891 |
| कर्कट | 1935 | 2075.109 |
| सिंह | 1795 | 2134.974 |
| कन्या | 1670 | 2082.706 |
| तुला | 1670 | 2082.706 |
| वृश्चिक | 1795 | 2134.974 |
| धनुस् | 1935 | 2075.109 |
| मकर | 1935 | 1794.891 |
| कुम्भ | 1795 | 1455.026 |
| मीन | 1670 | 1257.294 |

The displayed local values are rounded for reading; the algorithm maintains exact fractions. Sum of unrounded values is exactly 21600.

## लग्न arithmetic, SS 3.46–48

Let p be a sign's rising duration and a the traversed portion of its 1800 कला. The elapsed duration is p a/1800; remaining duration is p(1800−a)/1800. Start from the supplied reference position/time. Subtract the remaining current-sign duration and subsequent complete sign durations from the elapsed time. The last partial arc is 1800×residual/current-duration, added to the sign start. For an earlier time reverse the procedure. At reference p=1670 and a=600, the elapsed part is 1670/3 and remaining 3340/3. If the input starts at मेष zero and elapsed is 1670, the returned arc is exactly 1800. The implementation uses a cumulative piecewise-linear time coordinate for equivalent forward/backward traversal. A dated लग्न needs a reference time and solar position, neither supplied by this bounded function.

## कालांश and visibility branches, SS 9.5–9

The relevant lagna interval is computed first, and its count in प्राण divided by 60. For the western case the text applies a six-sign adjustment to both positions before finding the interval. The source thresholds are:

| ग्रह | Branch | कालांश | प्राण |
|---|---|---:|---:|
| गुरु | stated | 11 | 660 |
| शनि | stated | 15 | 900 |
| कुज | stated | 17 | 1020 |
| शुक्र | महत्त्व | 8 | 480 |
| शुक्र | अल्पत्व | 10 | 600 |
| बुध | वक्री | 12 | 720 |
| बुध | शीघ्रगति | 14 | 840 |

For the Jupiter threshold, 659 is below, 661 above, 660 at boundary. The code does not infer Venus/Mercury branch or calculate the preceding actual rising-time interval for a date. This is an explicit threshold of the textual procedure, not an atmospheric visibility forecast. See the individual Sanskrit notes for the east/west branch wording.

**API:** [`src/astronomy_math.py`](../src/astronomy_math.py) `rising_periods`, `local_rising_periods`, `rising_advance`, `visibility_threshold`, `visibility_by_kalamsa`. `prana_to_time_degrees` is in [`src/prana.py`](../src/prana.py). Full दृक्कर्म and dated events remain open.
