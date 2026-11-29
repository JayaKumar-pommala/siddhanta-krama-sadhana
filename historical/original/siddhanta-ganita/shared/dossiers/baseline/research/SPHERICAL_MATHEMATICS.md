# गोलगणितम् — Spherical mathematics and क्रान्ति

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 2.28](SANSKRIT_VERSES.md#ss-2-28), [SS 2.59](SANSKRIT_VERSES.md#ss-2-59), [SS 2.60](SANSKRIT_VERSES.md#ss-2-60), [SS 2.61](SANSKRIT_VERSES.md#ss-2-61), [SS 2.62](SANSKRIT_VERSES.md#ss-2-62), [SS 2.63](SANSKRIT_VERSES.md#ss-2-63), [SS 12.55](SANSKRIT_VERSES.md#ss-12-55), [SS 12.56](SANSKRIT_VERSES.md#ss-12-56), [SS 12.72](SANSKRIT_VERSES.md#ss-12-72). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## क्रान्ति and its native maximum

SS 2.28 states the maximum ordinate परमापक्रमज्या=1397. The ordinary table interpolation independently gives J(1440)=1397: J(1350)=1315, J(1575)=1520, remainder=90. For a position λ on the prescribed zero-विक्षेप path referred to the equinoctial origin, form Q=1397 J(λ)/3438, then recover क्रान्ति using धनुरानयन. At λ=1800, J=1719, Q=698.5; inverse lookup gives 102675/146 कला. At λ=5400 the arc is 1440. No modern tilt value is used to choose the constant. A distinct coordinate-origin rule is required for other positions.

## Day-circle section

SS 2.60 prescribes H=R−V(δ)=K(δ) for the day-circle half-diameter. This is a parallel circle radius, not altitude. With δ=1800, H=2978 and V=460. The drawing uses a cross-section and the rounded table values; exact geometric closure is not imposed on them.

![Native day-circle section](../assets/images/day-circle.svg)

## From विषुवच्छाया to चर and day/night

For the twelve-अङ्गुल equinoctial shadow B, the native steps in 2.61–63 are: X=J(δ) B/12; Q=R X/H; C=J⁻¹(Q). The geometric substitution B=12 J(φ)/K(φ) is an explicitly composed relation from the equinoctial shadow rule, yielding Q=R J(δ)J(φ)/(K(φ)K(δ)). In ordinary conditions, the text adds and subtracts the recovered arc from the quarter-duration, and doubles: day=A/2+2C, night=A/2−2C. Signed directions in the engine unify the northern and southern cases. The native verse 2.59 gives the moving-body अहोरात्र procedure A=21600+g u/1800, with source-defined rising duration u and motion g; it is recorded, not implemented by this API. The default supplied A=21600 is an explicit fixed-cycle scenario.

| Case | Result | Meaning |
|---|---|---|
| φ=0 | 10800 / 10800 प्राण | stated equatorial equality (SS 12.56) |
| δ=0 | 10800 / 10800 प्राण | zero चर for ordinary localities |
| C=300, A=21600 | 11400 / 10200 प्राण | addition and subtraction from quarter-cycle, then doubling |
| C=−300, A=21600 | 10200 / 11400 प्राण | reversed direction |

For the actual kernel example φ=1800, δ=1440, A=21600, day = 12585.577891 and night = 9014.422109 प्राण. Their exact rational sum is 21600. At out-of-domain horizon crossings the code classifies continuous day/night using saturation; this is a derived boundary convention and not an independently verified polar rule. An indeterminate continuous horizon condition raises an error. SS 12.55 and 12.72 supply qualitative viewpoint and pole-elevation relations; their vocabulary is retained without imposing modern coordinates.

**API:** [`src/declination.py`](../src/declination.py), [`src/astronomy_math.py`](../src/astronomy_math.py): `day_circle`, `day_night`. The complete sphere, stellar विक्षेप, and moving-body day remain open milestones.
