# अक्षांशगणना — Latitude from shadow

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 3.12](SANSKRIT_VERSES.md#ss-3-12), [SS 3.13](SANSKRIT_VERSES.md#ss-3-13), [SS 3.14](SANSKRIT_VERSES.md#ss-3-14). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## The specific equinoctial condition

SS 3.12–14 treat विषुवच्छाया or विषुवत्प्रभा on the north–south line. The verses run across their metrical boundaries; the current procedure takes the already established equinoctial noon shadow, not the preceding general correction. Let the gnomon be g and the equinoctial shadow be signed s. First compute H from the square-root rule in 3.8. Multiply the common radius by each length and divide by H. The resulting ordinates are अक्षज्या=Rs/H and लम्बज्या=Rg/H, not angles. Recover the required signed अक्ष by the native inverse. Do not interpret the arc in another coordinate system without an explicit conversion.

![Equinoctial shadow geometry](../assets/images/shadow-latitude.svg)

## Worked example

For g=12, northward equinoctial shadow s=9: H=15. Thus अक्षज्या=3438×9/15=2062.8, लम्बज्या=3438×12/15=2750.4. The first lies between J[9]=1910 and J[10]=2093; remainder=152.8. Applying the inverse gives A=2025+225×152.8/183=134985/61≈2212.868852 कला. A southward shadow of the same magnitude produces the negative arc using the current sign convention. At zero equinoctial shadow, अक्ष is zero. These are outcomes of the prescribed scaled triangle and table inversion; the independent complementary inverse is not forced to be exactly 5400−A.

## Domain boundaries

A non-equinoctial noon observation requires the source's declination/direction correction. An off-noon observation needs an additional time or direction determination. The text's qualitative ध्रुवोन्नति relation (SS 12.72) is documented in the [sphere chapter](SPHERICAL_MATHEMATICS.md), not substituted for this shadow rule. 

**API:** [`src/astronomy_math.py`](../src/astronomy_math.py) `equinox_latitude(g,s)` returns (signed अक्ष arc, अक्षज्या, लम्बज्या). The example above is verified by the documentation checks. A full location-observation pipeline is an open milestone.
