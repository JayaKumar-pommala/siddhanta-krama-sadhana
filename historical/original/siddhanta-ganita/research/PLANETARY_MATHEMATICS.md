# ग्रहगणितम् — Planetary mathematics

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 2.14](SANSKRIT_VERSES.md#ss-2-14), [SS 2.29](SANSKRIT_VERSES.md#ss-2-29), [SS 1.29](SANSKRIT_VERSES.md#ss-1-29), [SS 1.30](SANSKRIT_VERSES.md#ss-1-30), [SS 1.31](SANSKRIT_VERSES.md#ss-1-31), [SS 1.32](SANSKRIT_VERSES.md#ss-1-32), [SS 1.33](SANSKRIT_VERSES.md#ss-1-33), [SS 1.39](SANSKRIT_VERSES.md#ss-1-39), [SS 1.53](SANSKRIT_VERSES.md#ss-1-53), [SS 1.54](SANSKRIT_VERSES.md#ss-1-54), [SS 2.38](SANSKRIT_VERSES.md#ss-2-38), [SS 2.39](SANSKRIT_VERSES.md#ss-2-39). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Distinct model registers

SS 1.29–39 list a received युग cycle profile. Keep each count with its witness and denominator. In particular, mean बुध and शुक्र share the solar count, whereas their शीघ्र references have separate counts. चन्द्रोच्च and चन्द्रपात are additional registers; the latter is explicitly reverse-moving. The signed representation is an engineering implementation of that direction, not a new numerical witness.

| Body/register | Cycles per युग | Source |
|---|---:|---|
| `sun` | 4320000 | SS 1.29–33, 1.54 |
| `moon` | 57753336 | SS 1.29–33, 1.54 |
| `mars` | 2296832 | SS 1.29–33, 1.54 |
| `mercury_mean` | 4320000 | SS 1.29–33, 1.54 |
| `mercury_sighra` | 17937060 | SS 1.29–33, 1.54 |
| `jupiter` | 364220 | SS 1.29–33, 1.54 |
| `venus_mean` | 4320000 | SS 1.29–33, 1.54 |
| `venus_sighra` | 7022376 | SS 1.29–33, 1.54 |
| `saturn` | 146568 | SS 1.29–33, 1.54 |
| `moon_apogee` | 488203 | SS 1.29–33, 1.54 |
| `moon_node` | -232238 | SS 1.29–33, 1.54 |

D=1582237828−4320000=1577917828 terrestrial days from the stated stellar/solar counts. The native rule SS 1.53 is multiply elapsed दिनराशि by स्वभगण and divide by D; the fractional cycle is converted to भगण subdivisions. With a supplied origin A0 the code expresses this as (A0+21600 Nd/D) mod 21600. At d=0 return A0; at d=D the count is integral, so the normalized result returns A0. This is closure by construction, not a test of the historical epoch or observed positions. For d=1 and zero origin, the solar mean advance is 23328000000/394479457≈59.136159 कला. The reverse node is represented by a small negative advance and its positive cyclic representative.

![Separate mean-motion and correction stages](../assets/images/planetary-stages.svg)

## केन्द्र and मान्द magnitude

SS 2.29 forms anomalies by subtracting the ग्रह from मन्दोच्च and शीघ्र reference; SS 2.30 gives component magnitudes by quarter. SS 2.38 interpolates between the stated odd/even periphery values. In the bounded magnitude function, supply endpoints e,o in भाग, form j=abs(J(A)), p=e+(o−e)j/R. At j=0 and j=R this returns e and o respectively. SS 2.39 scales the भुज and कोटि components by p/360, then recovers the arc of the भुज component. 

Example (illustrative supplied endpoints, not historical planetary constants): A=1800, e=30,o=40; j=1719, p=35, j p/360=1337/8=167.125. Since this lies in the first table interval, its inverse is 1337/8 कला. The intermediate complementary component, correction sign, and iteration order must be obtained from the native sequence rather than inferred from this magnitude.

## Pending computational milestones

The current implementation does not select historical epoch, calculate absolute अहर्गण from a date, implement complete शीघ्र correction, the source's correction sign/iteration sequence, corrected daily motion, वक्रगति or ग्रहविक्षेप. These belong to the subsequent verses (see [milestone ledger](../data/milestone_status.csv)). Do not report this mean-position function as a full स्फुट ग्रह calculation. SS 2.14's observational aim does not by itself establish accuracy or fill missing formulas.

**API:** [`src/astronomy_math.py`](../src/astronomy_math.py) `mean_position`, `manda_magnitude`. The native tests check origin and cycle closure for the modeled counts.
