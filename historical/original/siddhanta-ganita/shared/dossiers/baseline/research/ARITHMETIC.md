# अङ्कगणित — Arithmetic and number places

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## दशगुणस्थान — decimal places

[Original Sanskrit, translation and lexical notes — AB 2.2](GENERAL_MATHEMATICS.md#general-ab-2-2)

The governing instruction is multiplication by ten at each successive place. The named sequence is not a claim about the origin of the written zero glyph. A positional number can be accumulated from its digits using the same rule.

**Formula:** p[k+1] = 10 p[k]; accumulated value v ← 10v + digit.

**Worked example:** 307 = (3×10+0)×10+7. The empty position contributes no units but retains the place.

**Implementation:** `src/arithmetic.py: place_value`.

## वर्ग एवं घन

[Original Sanskrit, translation and lexical notes — AB 2.3](GENERAL_MATHEMATICS.md#general-ab-2-3)

The numerical operation and its geometric realization are distinguished in one verse. Products of equal lengths yield the area or volume in corresponding units. The twelve edges characterize a cube, not twelve faces.

**Formula:** वर्ग = a×a; घन = a×a×a.

**Worked example:** Side 5 gives area 25 and volume 125.

**Implementation:** `src/arithmetic.py: square, cube`.

## धन, ऋण, ख — addition

[Original Sanskrit, translation and lexical notes — BSS 18.30](GENERAL_MATHEMATICS.md#general-bss-18-30)

The outcome for opposite signs is determined by the larger magnitude. The verse lists the zero case explicitly, so zero is not a missing value.

**Formula:** 7+(−7)=0; (−7)+(−3)=−10.

**Worked example:** −5+2=−3; 0+2=2.

**Implementation:** `src/arithmetic.py: signed_operation`.

## विशोधन — subtraction

[Original Sanskrit, translation and lexical notes — BSS 18.31](GENERAL_MATHEMATICS.md#general-bss-18-31)

Like-signed subtraction is not merely absolute difference. Reversal is necessary when the subtrahend has the greater magnitude. The next verse supplies the unlike-sign and zero rules.

**Formula:** For positive magnitudes x<y, x−y=−(y−x); −x−(−y)=y−x.

**Worked example:** 3−7=−4; −3−(−7)=4.

**Implementation:** `src/arithmetic.py: signed_operation`.

## शून्य एवं विपरीतचिह्न — subtraction

[Original Sanskrit, translation and lexical notes — BSS 18.32](GENERAL_MATHEMATICS.md#general-bss-18-32)

Subtracting unlike signs adds their magnitudes, preserving the sign of the minuend. This clarifies the executable signed subtraction profile without treating the whole series as a modern axiomatic system.

**Formula:** −a−b=−(a+b); a−(−b)=a+b for a,b≥0.

**Worked example:** −5−3=−8; 5−(−3)=8; 5−0=5.

**Implementation:** `src/arithmetic.py: signed_operation`.

## घात — signed multiplication

[Original Sanskrit, translation and lexical notes — BSS 18.33](GENERAL_MATHEMATICS.md#general-bss-18-33)

The sign is independent of the magnitude multiplication. Multiplication by zero is an explicit case.

**Formula:** (−a)(−b)=ab; (−a)b=−ab; 0×a=0.

**Worked example:** −4×−3=12; −4×3=−12; −4×0=0.

**Implementation:** `src/arithmetic.py: signed_operation`.

## भक्त — signed division and textual zero case

[Original Sanskrit, translation and lexical notes — BSS 18.34](GENERAL_MATHEMATICS.md#general-bss-18-34)

The zero-over-zero clause must be preserved as part of the historical text. It is not used as a rule in the executable rational-number profile: that profile has a separately declared nonzero divisor domain. No interpretation by modern conventions is imposed on the original clause.

**Formula:** For nonzero divisors, like signs yield positive and unlike signs negative. Textual 0/0 clause recorded separately.

**Worked example:** −12/−3=4; 12/−3=−4. Zero-divisor requests raise a domain exception.

**Implementation:** `src/arithmetic.py: signed_operation (nonzero domain)`.

## खच्छेद — zero denominator and square

[Original Sanskrit, translation and lexical notes — BSS 18.35](GENERAL_MATHEMATICS.md#general-bss-18-35)

The zero-denominator expression is retained as a historical textual object, not converted to an infinity, a regular fraction, or another later convention. The nonzero division and square clauses are separable. The compressed ending remains a working translation pending commentary.

**Formula:** a/0 is recorded as a zero-denominator expression; 0/a=0 for a≠0; (−a)²=a².

**Worked example:** 0/5=0; (−6)²=36. No arithmetic on a/0 in this profile.

**Implementation:** `src/arithmetic.py: square and signed_operation (partial)`.

