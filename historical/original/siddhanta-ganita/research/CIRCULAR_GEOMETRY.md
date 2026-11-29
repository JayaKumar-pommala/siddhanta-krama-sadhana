# वृत्तगणितम् — Circular geometry

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [AB 2.9](SANSKRIT_VERSES.md#ab-2-9), [AB 2.10](SANSKRIT_VERSES.md#ab-2-10), [AB 2.11](SANSKRIT_VERSES.md#ab-2-11), [AB 2.17](SANSKRIT_VERSES.md#ab-2-17). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Full chord, half-chord and two sagittas

The full chord AB connects two points on a circle. Its midpoint M is on the perpendicular from center O. Let J=MB, K=OM, R=OB. A diameter through M cuts the circle into two segments whose sagittas V1=R−K and V2=R+K satisfy V1+V2=2R. The first half of AB 2.17 supplies the relation J²+K²=R²; the second gives J²=V1V2. The geometry of the two arcs is essential: taking just one sagitta squared is not the stated product.

![Two complementary sagittas and half-chord](../assets/images/sagitta-proof.svg)

**उपपत्ति (derived proof):** substitute K=R−V1 into J²=R²−K². Expand to 2RV1−V1²=V1(2R−V1). For exact lengths R=5, V1=2, V2=8, K=3 and J=4, both expressions produce 16. In the native scale R=3438, V1=1719 produces √8864883≈2977.395338, while the ordinary table gives J(3600)=2978. The exact geometric expression is not used to rewrite the tabular witness.

## Circumference and diameter

AB 2.10 explicitly calls the circumference approximate (आसन्न). With diameter 20000 the prescribed arithmetic is (100+4)×8+62000=62832. If the circumference is assigned 21600 units, proportionality gives diameter 21600×20000/62832 and radius 21600×10000/62832≈3437.738732 (rounded to 3438). The derivation is supported by the recorded early सूर्यदेव commentary; the root numerical rule is distinct from the scaled-radius derivation.

![Traditional radius and circumference](../assets/images/trijya-3438.png)

## Subdivision from a regular figure

AB 2.9 gives the full chord of one sixth of the circumference as the radius. Bisecting the chord gives the half-chord at half that arc: 1800 कला → R/2=1719. For a square inscribed in the circle, equal perpendicular components give J²=K²=R²/2 at 2700 कला. AB 2.11 gives the triangle/quadrilateral construction prescription; early commentary supplies supporting geometric examples. A **derived** iterative construction starts with J(1800)=R/2, computes K=√(R²−J²), then halves the argument with J_new=√[R(R−K)/2]. Three halvings give 225 कला. Exact component rotations can generate further points; their algebraic representation in code is derived, not a distinct Sanskrit verse.

## Branches and numerical closure

For an input half-chord J, minor sagitta is R−√(R²−J²), major sagitta R+√(R²−J²). A given length J does not select one branch. Use the stable expression J²/(R+√(R²−J²)) for the minor branch near zero; this rationalization is an engineering expression of the same geometry. The rounded table obeys its prescribed discrete values, not every continuous identity: 1719²+2978²−3438²=3601. Never force exact closure in the textual profile.

**API:** [`src/geometry.py`](../src/geometry.py) provides the square-root reconstruction, half-angle and component rotation. [`tests/test_native.py`](../tests/test_native.py) checks the geometry. See the [proof register](MATHEMATICAL_PROOFS.md) for the derivation of half-angle and rotation.
