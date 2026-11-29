# Worker B — LIL-201–215: वृत्त, गोल, जीवा, धनुः and खात

**Status:** working verse-specific mathematical review; not independent Sanskrit proofreading or handwritten collation. [Root witness, Hayashi electronic Sanskrit](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), continuous loci 201–215 and associated prose, lines 853–914; [Devanagari conversion](https://sa.wikisource.org/wiki/लीलावती_2). [Early Paramēśvara commentary](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp.94–97 (PDF indices 103–106). Original Sanskrit is primary; early commentary clarifies the native rules. Modern terminology is explanatory reference only, not a source for the native formulas. See [native implementation](src/lilavati_series_and_circle.py), [tests](tests/test_cycle07.py), [source audit](S-ondemand-07.md).

<a id="lil-201"></a>

## LIL-201 — Three measures from circumference and diameter

**पदार्थ:** वृत्तक्षेत्र plane circle; परिधि circumference; व्यास diameter; पाद quarter; फल measured area; गोलपृष्ठ sphere surface; घन volume. Working rule: multiply circumference by one quarter of diameter; multiply that area by four for the outer surface of a sphere of the same diameter; multiply the latter by diameter and divide by six for volume. If C is the circumference from either source profile in 199 and D its diameter, plane area A=CD/4, sphere area B=4A, volume V=BD/6. These are native dependencies, not calculations from an imported constant. Commentary pp.94–95 distinguishes the surface measure from the volume measure. Existing `circle_measures()` retained. [Diagram](assets/circle-arc.svg).

<a id="lil-202"></a>

## LIL-202 — Original diameter seven example

Using the सूक्ष्म ratio 3927/1250 from 199, C=27489/1250=21+1239/1250, A=192423/5000=38+2423/5000, B=192423/1250=153+1173/1250, V=448987/2500=179+1487/2500. All four transmitted values agree with exact arithmetic. Electronic apparatus notes an alternative numeric field in the Āpaṭe reading of circumference; retain apparatus separately without emending the printed page on the basis of arithmetic alone. The rough ratio 22/7 gives distinct results: C=22, A=77/2, B=154, V=539/3.

<a id="lil-203"></a>

## LIL-203 — Direct area and rough sphere volume

Working rule: multiply squared diameter by 3927 and divide by 5000 for the more precise plane area; alternatively multiply by 11 and divide by 14 for the rough practical area. For the sphere, halve the cubed diameter and increase that half by its twenty-first part. Paramēśvara p.95 confirms that this is half of the cubed diameter, not the cube of the radius. Thus Vrough=D³/2+(D³/2)/21=11D³/21. Both alternative area rules coincide with the respective LIL-199–201 profiles; the alternative sphere rule is the rough one even when the precise area is requested. `alternate_area_and_volume()` explicitly distinguishes this mixed profile; the precise volume remains available through `circle_measures`. For D=7, Vrough=539/3; it differs from Vprecise=448987/2500 by 539/7500. No modern π is substituted.

<a id="lil-204"></a>

## LIL-204 — Recovering शर, जीवा and व्यास

**पदार्थ:** शर or बाण sagitta; जीवा here full chord; व्यास diameter; दलित halved; मूल root. For D, full chord J and smaller sagitta H, the three procedures are H=(D−√((D+J)(D−J)))/2; J=2√(H(D−H)); D=J²/(4H)+H. The first selects the minor segment; the larger sagitta D−H is a derived companion. The third requires H>0. Reasoning: the half-chord, centre-to-chord perpendicular and radius form a right triangle; its relation (J/2)²=H(D−H) gives the three equivalent calculations. Paramēśvara pp.95–96 explicitly distinguishes full जीवा from अर्धज्या. New `minor_sagitta()` retains a rational part and an exact करणी; existing forward and diameter procedures preserved.

<a id="lil-205"></a>

## LIL-205 — Original chord example

D=10, J=6. Sum=16, difference=4, product=64, root=8, sagitta=(10−8)/2=1. From H=1, J=2√9=6; from J=6 and H=1, D=9+1=10. All three original results reproduced. Tests examine 1,325 integer diameter/chord configurations, with exact forward/inverse checks whenever the resulting sagitta is rational and nonzero. Do not apply an inverse divide-by-sagitta step to a degenerate zero segment.

<a id="lil-206"></a>

## LIL-206 — Regular polygon numerical coefficients I

**पदार्थ:** समत्र्यस्र etc. regular polygon; भुजा side. The first four encoded numerators (in the received electronic reading) are 103923, 84853, 70534 and 60000, for 3–6 sides. The divisor is supplied in 208. Numerical words encode lengths in a diameter reference scale, not angles. The source apparatus reports wording variants in the first numeral expression; keep them separate. No new decoding from uninspected script is asserted.

<a id="lil-207"></a>

## LIL-207 — Regular polygon numerical coefficients II

The next three recorded numerators are 52055, 45922, 41031 for 7–9 sides. The electronic apparatus reports alternative number-word expressions in Śarma's edition for the first and last of these. Preserve the recorded numerical profile; do not infer a divergent value merely from a changed word without checking its numerical meaning.

<a id="lil-208"></a>

## LIL-208 — Common divisor and domain

Multiply the diameter by the prescribed numerator, divide by 120000. This gives a side of the corresponding inscribed regular polygon from triangle through nonagon. P.96 of the early commentary identifies the side as a full chord. The native table has a seven-entry domain; no extra coefficients generated using modern trigonometry. `polygon_side()` returns an exact fraction. [Polygon diagram](assets/polygon-coefficients.svg).

<a id="lil-209"></a>

## LIL-209 — Original diameter 2000 example

| Sides | Numerator | Source result as exact mixed fraction |
|---:|---:|---:|
|3|103923|1732 + 1/20|
|4|84853|1414 + 13/60|
|5|70534|1175 + 17/30|
|6|60000|1000|
|7|52055|867 + 7/12|
|8|45922|765 + 11/30|
|9|41031|683 + 17/20|

All seven numerical layouts reproduced exactly as numerator/60. The associated prose directs additional chord generation to another discussion; that is not a warrant to extend this table without a distinct source. Scaling and monotonic-order checks are included for 100 diameters.

<a id="lil-210"></a>

## LIL-210 — स्थूलजीवा from a known arc

**पदार्थ:** चाप arc; परिधि circumference; प्रथमाख्य first intermediate; जीवा full chord. P=a(C−a), Q=5C²/4−P, J=4DP/Q. The explicit rough profile is separate from the Siddhānta table. For a between 0 and C, P is nonnegative, Q positive. Replacing a by C−a yields the same chord. At half circumference J=D. Paramēśvara p.96 explicitly says the full chord is intended. The already implemented `approximate_chord()` is reused. No modern trigonometric approximation is used as production logic.

<a id="lil-211"></a>

## LIL-211 — Nine chord values and intermediate precision

Original D=240. The text simplifies circumference to 754 and its eighteenth part to 42; it also gives the normalized circumference 18 and arc indices 1..9. The transmitted chord row is 42,82,120,154,184,208,226,236,240. The following independently evaluated values deliberately retain each route's unrounded fractions until display.

| Arc index | Transmitted J | C=18, a=index | C=754, a=42×index |
|---:|---:|---:|---:|
|1|42|42.0618557|42.1714573|
|2|82|82.3592493|82.5667632|
|3|120|120.0000000|120.2863581|
|4|154|154.0401146|154.3785415|
|5|184|183.5294118|183.8857823|
|6|208|207.5675676|207.9015854|
|7|226|225.3658537|225.6330758|
|8|236|236.3076923|236.4622753|
|9|240|240.0000000|239.9978892|

The seventh normalised nearest integer is 225, whereas the rounded-length route gives 226. Conversely, the second rounded-length nearest integer is 83 instead of 82. No single nearest-integer policy across these two routes establishes the historical arithmetic layout. This is a precision-sensitive discrepancy, not proven corruption. Preserve source row unchanged; do not silently force all results to match.

<a id="lil-212"></a>

## LIL-212 — धनुरानयन, the independent inverse

**पदार्थ:** मौर्विका bowstring/full chord; धनुः arc; वृत्तिदल half circumference; पद root. The native inverse computes P=(5C²/4)J/(4D+J), then a=C/2−√(C²/4−P). P.97 of Paramēśvara explicitly treats this as an approximate arc from an approximate chord. This is the smaller-arc branch; the larger is C−a, derived from the same symmetry. Algebraic reasoning (editorial): J(5C²/4−P)=4DP, hence recover P, then a(C−a)=P implies (C/2−a)²=C²/4−P. This inverts the preceding approximation exactly for unrounded data, not an exact physical-circle measurement. `approximate_minor_arc()` returns the rational part and करणी separately. It never rounds a source input or replaces the prescribed root by a modern inverse trigonometric function. [Diagram](assets/circle-arc.svg).

<a id="lil-213"></a>

## LIL-213 — Original inverse examples

Given the nine rounded chords of LIL-211 and normalized C=18, the source gives recovered indices 1..9. Retain exact root expressions; approximate displays for orientation only:

| Chord | Recovered minor arc (decimal display) | Nearest index |
|---:|---:|---:|
|42|0.998503|1|
|82|1.990820|2|
|120|3.000000|3|
|154|3.998743|4|
|184|5.017521|5|
|208|6.020619|6|
|226|7.044336|7|
|236|7.959033|8|
|240|9.000000|9|

For first entry P=2835/167, approximately 16.976; the source arithmetic rounds intermediate P to 17 to obtain an exact square 64 and arc 1. Thus the original integer results are reproduced at their stated resolution, not falsely asserted as exact rational inverses of rounded chord data. Tests verify all nine rounding intervals by squared inequalities, and test exact inverse of the unrounded rule across integer arc inputs. Associated prose concludes क्षेत्रव्यवहार.

<a id="lil-214"></a>

## LIL-214 — खात, estimated excavation volume

**पदार्थ:** विस्तार width; दैर्घ्य length; वेध depth; सममिति equalized measurement; घनहस्त cubic हस्त. Working rule: average measurements taken at several locations separately for width, length and depth; multiply the equalized measurements for volume. Early commentary p.97 explicitly prescribes equal-interval sampling. This is a native measurement estimate for an irregular excavation, not an exact theorem for arbitrary correlated cross-sections. `sampled_excavation_volume()` requires positive measurements and nonempty sample sets. The existing separate frustum method is not substituted for this rule.

<a id="lil-215"></a>

## LIL-215 — First half of original excavation problem

The problem gives three measured lengths 10,11,12 हस्त and widths 6,5,7; it continues in LIL-216 with depths 2,4,3. Use the contextual second locus only to solve the incomplete question; it does not increase the counted target inventory. Means 11,6,3 produce 198 cubic हस्त, agreeing with the subsequent prose. Native example plus 1,000 constructed mean-volume checks pass. Retain 215–216 cross-locus link for the next review.
