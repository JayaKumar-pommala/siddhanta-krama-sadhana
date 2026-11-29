# वर्गमूल एवं घनमूल — Root extraction

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## वर्गमूल — square root

[Original Sanskrit, translation and lexical notes — AB 2.4](GENERAL_MATHEMATICS.md#general-ab-2-4)

The division and subtraction clauses describe a place-wise extraction, not a numerical approximation chosen by a modern library. If the accumulated root is extended by a digit, the next square consists of the previous scaled square, a doubled cross-product and the square of the digit. The trial digit must fit the available remainder.

**Formula:** For base b=10r and new digit d, subtract 2bd+d² from the brought-down remainder.

**Worked example:** 15625 → groups 1|56|25; digits 1,2,5. Remainders 0,12,0. Final 125.

**Implementation:** `src/roots.py: square_root`.

## घनमूल — cube root

[Original Sanskrit, translation and lexical notes — AB 2.5](GENERAL_MATHEMATICS.md#general-ab-2-5)

The three subtractions correspond to extending a cube by one decimal digit. Grouping places in threes implements the place structure. The source describes the terms; maximal digit search and the explicit leftover are the software realization.

**Formula:** With b=10r, subtract 3b²d+3bd²+d³.

**Worked example:** 1953125 → 1|953|125; digits 1,2,5; remainders 0,225,0; cube 125³=1953125.

**Implementation:** `src/roots.py: cube_root`.

![Technical construction](../assets/images/root-extraction.svg)

