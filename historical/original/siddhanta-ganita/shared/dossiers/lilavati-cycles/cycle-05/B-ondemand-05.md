# Worker B — diagonal and area constructions, LIL-176–185

Targeted re-review of the incomplete geometry gates (not new numbered loci). Root [continuous Sanskrit text](https://sa.wikisource.org/wiki/लीलावती_2), loci 176–185 and numerical prose; [Paramēśvara commentary](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp.86–89 (indices 95–98). Working lexical/procedural explanations, not complete grammatical or manuscript verification.

## LIL-176
**Meaning:** Find area, diagonals and perpendiculars for a quadrilateral of वदन 51, भूमि 75 and lateral sides 68 and 40. This example introduces an underdetermined problem unless a further constraint is supplied. These four lengths alone do not specify the shape. The following loci provide distinct additional conditions. Do not assume parallel opposite sides.

## LIL-177
**Meaning:** ज्ञाते अवलम्बे — with the perpendicular known, determine the diagonal; with the diagonal known, determine the perpendicular and thus the specified construction. In the intended triangle configurations the additional datum fixes the relevant lengths; branch orientation must be supplied if an altitude alone leaves a choice. Paramēśvara p.87 distinguishes the exterior perpendicular case, where the base may need to be increased rather than diminished by the projection. No unconditional uniqueness claim for arbitrary quadrilaterals.

## LIL-178
**Meaning:** Treat an internal triangle as having two sides consisting of the chosen diagonal and the lateral side, and the quadrilateral base as its base. Apply the previous triangle method. In the source example base 75, sides 68 and chosen diagonal 77 give projection (75²+68²−77²)/(2×75)=144/5; squared perpendicular = 68²−(144/5)² = (308/5)². The perpendicular is 308/5. The signed projection convention is an editorial computational extension.

## LIL-179
**Meaning:** From the lateral side squared subtract the given perpendicular squared, take the root as आबाधा. Subtract the resulting segment from the base, square, add perpendicular squared, take the root for the diagonal. The internal configuration from 178 gives (75−144/5)²+(308/5)²=5929; diagonal 77. For an exterior perpendicular the sign/branch must be fixed; this is not an unconditional inverse map. Commentary p.87 explicitly recognizes the exterior case.

## LIL-180
**Meaning:** Choose a first diagonal, construct the two triangles on its two sides, regard that diagonal as their common base, and obtain each altitude and projection using the earlier procedure. **Terms:** इष्ट chosen; कर्ण diagonal; त्र्यस्र triangle; क्ष्मा base; अवबाधा base segment. For the source chosen 77, one triangle with sides 68,75 gives projection 32, altitude 60; another with sides 51,40 gives projection 45, altitude 24. Projection origins are the same diagonal endpoint. The code preserves exact squared heights.

## LIL-181
**मूलपाठ (normalized working reading):** आबाधयोरेकककुभ्स्थयोर्यत् स्यादन्तरं तत्कृतिसंयुतस्य । लम्बैक्यवर्गस्य पदं द्वितीयः कर्णो भवेत्सर्वचतुर्भुजेषु ॥

**Meaning:** Take the difference of the two base segments measured from the same direction, square it, add the square of the sum of the perpendiculars, and take the root for the other diagonal. **पदार्थ:** एकककुभ्स्थ = situated in the same direction; अन्तर = difference; लम्बैक्य = sum of perpendiculars; पद = root. **उपपत्ति:** opposite-side altitudes can be transferred to the same rectangular construction; its diagonal spans their sum in one direction and the projection difference in the other. Paramēśvara p.88 explicitly gives the rectangular construction. For 180's data, 13²+84²=7225, root 85. No circularity assumption. Code restricts the returned numerical heights to rational roots; irrational height radicands remain exact in the separate triangle operation. The opposite-side configuration is a condition, not a modern theorem imposed on the text.

![Two triangles on the chosen diagonal](assets/diagonal-77-85.svg)

## LIL-182
**Meaning:** The chosen diagonal must fit geometric bounds; the text proposes constructing limiting triangles by joining smaller side pairs and comparing their altitudes. Full characterization of the stated bound needs further analysis. Basic independent implementation rejects degenerate triangles using strict triangle inequalities, not claimed to reproduce every constraint in this locus. **Important commentary status:** after the passage with incipit कर्णाश्रितस्वल्पभुजैक्यम्, printed p.88 contains एतत् प्रक्षिप्तमिति केचित्, reporting that some regard it as interpolated. Keep this as a historical report, not proof of interpolation or a reason to delete the verse. Exact witness comparison pending.

## LIL-183
**Meaning:** The actual area is the sum of the two triangles sharing the chosen diagonal. 77×60/2=2310; 77×24/2=924; total 3234. This matches the numerical layout and commentary p.89. It is not determined by four side lengths alone.

## LIL-184
**Meaning:** In a quadrilateral with equal perpendiculars and parallel top and bottom, treat the difference of the bases as a triangle base and the two lateral sides as triangle sides. Compute projections and the common perpendicular by the earlier triangle rule. Later example 186–187 supplies bases 60 and 25 and sides 52 and 39. Using exact arithmetic: difference 35; first projection 172/5, second 3/5; squared perpendicular 38016/25. Unlike the prior example this geometry fixes the two heights to be equal. Not valid for arbitrary shapes; equal top and bottom is a separate degenerate difference-base case for this procedure.

## LIL-185
**Meaning:** Subtract the corresponding base segment from the original base and add its square to the squared perpendicular; the root is a diagonal. The additional Sanskrit inequality describes the prescribed equal-perpendicular configuration. From 184's child example: (60−3/5)²+38016/25=5049 and (60−172/5)²+38016/25=2176. Retain both squared lengths exactly; the root text reports approximations for the roots. The software also exposes exact squared area as a derived representation. Full interpretation of the inequality and original approximating root procedure remain open. No new reading is adopted.

## Gate proposals
LIL-176–185: working meanings, lexical notes and native geometry audit. Original numerical data for 178–181,183–185 reproduced. See [native functions](src/lilavati_proportion_and_geometry.py) and [tests](tests/test_cycle05.py). LIL-182 remains unresolved in part; no claim of full source verification. Direct handwritten manuscript check and independent linguistic proofreading remain open.
