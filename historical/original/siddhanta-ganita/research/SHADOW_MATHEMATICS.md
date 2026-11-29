# छायागणितम् — Shadow mathematics

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 3.8](SANSKRIT_VERSES.md#ss-3-8), [SS 3.20](SANSKRIT_VERSES.md#ss-3-20), [SS 3.21](SANSKRIT_VERSES.md#ss-3-21), [SS 3.22](SANSKRIT_VERSES.md#ss-3-22). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Three sides of the shadow construction

SS 3.8 explicitly states the square-root operation for the शङ्कु, छाया and कर्ण. On a plane with the upright gnomon perpendicular to the ground, the shadow forms the second side and the ray segment forms the hypotenuse. Define g>0, s≥0, H≥g in one common length unit. H=√(g²+s²); s=√(H²−g²); g=√(H²−s²). For a signed shadow the sign belongs to direction, not to the length square.

![Gnomon shadow and hypotenuse](../assets/images/shadow-latitude.svg)

| शङ्कु | छाया | कर्ण | Verification |
|---:|---:|---:|---|
| 12 | 9 | 15 | 144+81=225 |
| 5 | 12 | 13 | 25+144=169 |
| 12 | 0 | 12 | shadow vanishes in the ideal construction |

## Noon procedure

SS 3.20–22 provide the calculation of नतांश and the proportional lengths. The former includes direction and a preceding correction context. In the bounded software implementation, latitude and declination use the explicit signed convention z=φ−δ; z is the supplied departure of the Sun from the zenith at noon. Compute j=J(z), k=K(z); the two numerators are g j and g R. Divide each by k to obtain signed shadow s and hypotenuse H. With φ=1800, δ=0 and g=12, the ordinates are 1719 and 2978: s=10314/1489≈6.926797, H=20628/1489≈13.853593. These are tabular proportional outputs, not a separate square-root closure guarantee. The exact geometry identity and rounded table arithmetic must remain distinct.

When the prescribed noon object is on or below the horizon, no finite illuminated noon shadow is returned. The iterative solar correction mentioned in 3.20 is not implemented by this shadow kernel. The second clause of 3.22 belongs to a following calculation and is not treated as an independent implemented formula.

## Observation requirements

An actual measurement needs a level surface, a vertical gnomon, consistent units, true noon for the procedure and a direction observation. Off-noon or tilted-shadow inversion is not inferred from this limited chapter selection. The [latitude chapter](LATITUDE_CALCULATIONS.md) applies the special equinoctial construction. 

**API:** [`src/astronomy_math.py`](../src/astronomy_math.py) `shadow_triangle`, `noon_shadow`. Tests check a perfect square, sign behaviour, and invalid geometric inputs.
