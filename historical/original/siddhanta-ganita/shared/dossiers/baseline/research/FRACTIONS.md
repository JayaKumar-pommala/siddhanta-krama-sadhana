# भिन्नगणित — Fractions

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## सवर्णत्व — common denominator

[Original Sanskrit, translation and lexical notes — AB 2.27](GENERAL_MATHEMATICS.md#general-ab-2-27)

This is a related source for common-denominator treatment. The separate BSS 12.2–4 rules state the arithmetic operations more explicitly, so the AB locus is retained without silently substituting the other text.

**Formula:** For a/b and c/d, equivalent representations ad/bd and bc/bd.

**Worked example:** 2/3=10/15 and 4/5=12/15.

**Implementation:** `src/arithmetic.py: fraction_add (BSS profile); AB comparison`.

## सङ्कलित एवं व्यवकलित

[Original Sanskrit, translation and lexical notes — BSS 12.2](GENERAL_MATHEMATICS.md#general-bss-12-2)

The method constructs the product denominator rather than demanding the least common denominator. Retaining that denominator preserves the textual operation; simplifying the result is optional.

**Formula:** (a/b)±(c/d)=(ad±bc)/(bd).

**Worked example:** 1/3+1/4=7/12; 1/3−1/4=1/12.

**Implementation:** `src/arithmetic.py: fraction_add`.

## प्रत्युत्पन्न — fraction multiplication

[Original Sanskrit, translation and lexical notes — BSS 12.3](GENERAL_MATHEMATICS.md#general-bss-12-3)

The first clause handles mixed quantities before multiplication. The code accepts already converted numerator-denominator pairs; conversion uses wb+a for w+a/b. The second clause is applicable to multiple factors by repetition.

**Formula:** (w+a/b)=(wb+a)/b; (a/b)(c/d)=ac/bd.

**Worked example:** 1+1/2 becomes 3/2; times 2/5 gives 6/10.

**Implementation:** `src/arithmetic.py: fraction_multiply`.

## भागहार — fraction division

[Original Sanskrit, translation and lexical notes — BSS 12.4](GENERAL_MATHEMATICS.md#general-bss-12-4)

The exchange applies to the divisor, not the dividend. A nonzero divisor is an explicit software domain restriction. The raw result preserves the product denominator.

**Formula:** (a/b)/(c/d)=ad/bc (c≠0).

**Worked example:** 2/3 ÷ 4/5 = 10/12.

**Implementation:** `src/arithmetic.py: fraction_divide`.

