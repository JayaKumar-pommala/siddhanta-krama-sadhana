# ग्रहणगणितम् — Eclipse geometry

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 4.9](SANSKRIT_VERSES.md#ss-4-9), [SS 4.10](SANSKRIT_VERSES.md#ss-4-10), [SS 4.11](SANSKRIT_VERSES.md#ss-4-11), [SS 4.12](SANSKRIT_VERSES.md#ss-4-12), [SS 4.13](SANSKRIT_VERSES.md#ss-4-13), [SS 5.10](SANSKRIT_VERSES.md#ss-5-10), [SS 5.11](SANSKRIT_VERSES.md#ss-5-11), [SS 5.12](SANSKRIT_VERSES.md#ss-5-12). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Distinguish the two eclipses

SS 4.9 differentiates the Sun obscured by the Moon and the Moon entering the Earth's shadow. For the given event, use the correct apparent diameters of the ग्राह्य (obscured body) and ग्राहक (obscurer). SS 4.10–11 give the linear obscuration and eligibility. For diameters a,b and transverse separation x, let S=(a+b)/2 and D=abs(a−b)/2. The raw linear grasp is S−abs(x). In the bounded implementation, restrict the returned covered extent to the obscured diameter and zero if there is no overlap. This is a linear length, not an area percentage. The special smaller-contained case and tangency classification are explicit derived geometric boundary states.

## Contact roots and time intervals

At external contact, the center distance is S; at internal contact it is D. Applying the right-triangle square relation to the direction along the relative path, the squared displacement is S²−x² or D²−x². SS 4.12 prescribes their square roots separately. A negative radicand means that contact type does not exist. SS 4.13 then multiplies the along-path distance by 60 and divides by the supplied relative daily motion v, producing the half-duration in नाडी. Do not use this formula to infer v or the input diameters from a date.

![Eclipse contact triangle and discs](../assets/images/eclipse-contacts.svg)

For a=30, b=50, v=720 कला/day:

| x | Condition | Linear ग्रास | Outer half-duration | Inner half-duration |
|---:|---|---:|---:|---:|
| 0 | total | 30 | 3.333333 | 0.833333 |
| 6 | total | 30 | 3.295620 | 0.666667 |
| 10 | total | 30 | 3.227486 | 0.000000 |
| 15 | partial | 25 | 3.090083 | — |
| 40 | external_tangent | 0 | 0.000000 | — |
| 41 | none | 0 | — | — |

The values are fixed-geometry examples. At x=6 the outer root is √1564 and inner root 8; the latter gives 8×60/720=2/3 नाडी. The source's subsequent refinement of contacts, local solar geometry and actual conjunction are not implemented by this kernel.

## अवनति alternatives, SS 5.10–12

The root text presents alternatives with वा; retain them separately. Given a nonnegative prescribed दृक्क्षेप ordinate X and mean daily motion difference v, the expressions are Xv/(15R), X/70 and 49X/R. With X=1719 and v=720, these yield 24, 1719/70, 49/2 कला. They are not averaged or selected by closeness to modern calculations. Verse 5.12 specifies direction from the preceding मध्यज्या and addition/subtraction with lunar विक्षेप according to directional agreement. That preceding construction remains a prerequisite; the API returns magnitudes only.

**API:** [`src/astronomy_math.py`](../src/astronomy_math.py) `eclipse_geometry` and `solar_nati`. Full dated eclipse prediction requires native conjunction search, apparent diameters, लम्बन, signed अवनति, and iterative contacts. See [geometrical projection](GEOMETRICAL_PROJECTIONS.md) for the separate drawing procedure.
