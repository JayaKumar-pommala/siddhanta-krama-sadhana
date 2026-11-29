# क्षेत्रगणित — Plane geometry

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## स्थूलफल एवं सूक्ष्मफल

[Original Sanskrit, translation and lexical notes — BSS 12.21](GENERAL_MATHEMATICS.md#general-bss-12-21)

The four-factor construction gives a triangle when the fourth side is zero in the algebraic specialization. For quadrilaterals the implementation requires a cyclic configuration, since side lengths alone are insufficient in general. This is a stated domain restriction of the reconstruction, not an inserted Sanskrit reading. The coarse first clause is retained for research but not implemented here.

**Formula:** s=(a+b+c+d)/2; area²=(s−a)(s−b)(s−c)(s−d). Triangle: d=0.

**Worked example:** 3,4,5 triangle gives s=6 and area²=36. Cyclic rectangle 3,4,3,4 gives area²=144.

**Implementation:** `src/plane_geometry.py: triangle_area_squared, cyclic_quadrilateral_area_squared`.

## समचतुरश्रस्याक्ष्णया — doubling a square

[Original Sanskrit, translation and lexical notes — BaudhSS 0.9](GENERAL_MATHEMATICS.md#general-baudhss-0-9)

Take the cord from one corner to the opposite corner and use it as the side of the new square. The statement describes an area-doubling construction rather than a demand to express the cord as a rational number.

**Formula:** new side²=2a².

**Worked example:** For side 6, doubled area is 72 square units.

**Implementation:** `src/plane_geometry.py: diagonal_squared(a,a)`.

## दीर्घचतुरश्रस्याक्ष्णया — rectangle diagonal

[Original Sanskrit, translation and lexical notes — BaudhSS 0.12](GENERAL_MATHEMATICS.md#general-baudhss-0-12)

The areas of squares constructed on the two side cords sum to the area of the square constructed on the diagonal. The squared length is exact without requiring a root approximation.

**Formula:** d²=a²+b².

**Worked example:** Side cords 3 and 4 give squared diagonal 25; diagonal 5.

**Implementation:** `src/plane_geometry.py: diagonal_squared`.

## नानाचतुरश्रसमास — joining squares

[Original Sanskrit, translation and lexical notes — BaudhSS 1.1](GENERAL_MATHEMATICS.md#general-baudhss-1-1)

The construction uses the two original sides as perpendicular measures. The diagonal generates a square whose area is the sum. The working translation interprets the marking of the strip in context.

**Formula:** c²=a²+b².

**Worked example:** Squares of side 5 and 12 combine to a square of side 13.

**Implementation:** `src/plane_geometry.py: joined_square_side_squared`.

## द्विकरणी — fractional cord approximation

[Original Sanskrit, translation and lexical notes — BaudhSS 1.12](GENERAL_MATHEMATICS.md#general-baudhss-1-12)

The fourth refers to the third part and its own thirty-fourth is removed. This is a finite construction rule for the doubled-square diagonal. Its excess can be established solely by squaring the resulting fraction.

**Formula:** a(1+1/3+1/12−1/408)=577a/408. Since 577²−2×408²=1, its squared excess is a²/408².

**Worked example:** For a=408, the cord is 577; the target doubled area is 332928, constructed square 332929.

**Implementation:** `src/plane_geometry.py: double_square_side`.

## द्विकरणी — independent cord witness

[Original Sanskrit, translation and lexical notes — ApastSS 1.6](GENERAL_MATHEMATICS.md#general-apastss-1-6)

This witness gives the same arithmetic instruction as the separately recorded Baudhayana passage. It is not merged into that passage or treated as proof of independent historical origin. The same mathematical implementation serves two source references.

**Formula:** a×577/408.

**Worked example:** a=12 → 577/34; squared excess 1/1156 square units.

**Implementation:** `src/plane_geometry.py: double_square_side`.

![Technical construction](../assets/images/rope-geometry.svg)



## Cycle 08 research

[भुजा, कोटि and कर्ण](lilavati/LILAVATI_CYCLE_08.md).
