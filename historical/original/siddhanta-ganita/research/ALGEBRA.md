# बीजगणित — Elementary algebra

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## संवर्ग और अन्तर — two unknown magnitudes

[Original Sanskrit, translation and lexical notes — AB 2.24](GENERAL_MATHEMATICS.md#general-ab-2-24)

The sum of two magnitudes has square equal to four times their product plus the square of their difference. Once the sum is known, the halves give the two factors. This kernel returns exact rational results only.

**Formula:** t²=4P+D²; x=(t+D)/2; y=(t−D)/2.

**Worked example:** Product 48, difference 2: t²=196, t=14, factors 8 and 6.

**Implementation:** `src/algebra.py: product_difference`.

## त्रैराशिक — proportional procedure

[Original Sanskrit, translation and lexical notes — AB 2.26](GENERAL_MATHEMATICS.md#general-ab-2-26)

Keep the three roles distinct: प्रमाण fixes the reference quantity, फल states its corresponding result, and इच्छा is the target quantity. The procedure presumes a constant proportional relation.

**Formula:** इच्छाफल = फल × इच्छा / प्रमाण.

**Worked example:** If 5 measures cost 12, 8 measures cost 96/5.

**Implementation:** `src/algebra.py: rule_of_three`.

## सङ्क्रमण — sum and difference

[Original Sanskrit, translation and lexical notes — BSS 18.36](GENERAL_MATHEMATICS.md#general-bss-18-36)

The first case determines two quantities from their sum and difference. The second first recovers the sum by factoring the difference of squares and requires a nonzero difference. The implementation directly covers the first case.

**Formula:** x=(S+D)/2; y=(S−D)/2. If D≠0, S=(x²−y²)/D.

**Worked example:** S=14,D=2 gives 8,6. With square difference 28 and D=2, the same sum is recovered.

**Implementation:** `src/algebra.py: sum_difference`.

## एकवर्णसमीकरण — equal expressions

[Original Sanskrit, translation and lexical notes — BSS 18.43](GENERAL_MATHEMATICS.md#general-bss-18-43)

Only the linear first clause is implemented: moving terms from equal expressions leaves a single coefficient of the unknown. The second clause concerns arranging terms for further equation solving and does not by itself establish the full quadratic procedure.

**Formula:** a x+b=c x+d ⇒ x=(d−b)/(a−c), a≠c.

**Worked example:** 3x+2=x+10 → x=4. Equal coefficients are explicitly classified.

**Implementation:** `src/algebra.py: linear_equal (first clause)`.

