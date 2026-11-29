# श्रेढीगणित — Series

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## श्रेढी — accumulated progression

[Original Sanskrit, translation and lexical notes — AB 2.19](GENERAL_MATHEMATICS.md#general-ab-2-19)

The rule can cover a block after preceding terms. The code exposes the contiguous block by passing its actual first term. Reversing the order pairs each term with a term whose sum is constant, giving the endpoint form independently of the compact wording.

**Formula:** S = n[a+(n−1)d/2] = n(a+last)/2. For p prior terms, a is replaced by a+pd.

**Worked example:** 3,7,11,15,19 sum to 55; mean 11. Starting after two terms gives 11,15,19 with sum 45.

**Implementation:** `src/series.py: progression_sum`.

## वर्गचिति एवं घनचिति

[Original Sanskrit, translation and lexical notes — AB 2.22](GENERAL_MATHEMATICS.md#general-ab-2-22)

For n consecutive integers beginning at one, the three factors are n, n+1 and 2n+1. Subtracting the expression for n−1 leaves n². Similarly the difference between successive squared triangular sums is n³. These are arithmetic derivations, not claims that the verse supplies a particular proof.

**Formula:** Σk² = n(n+1)(2n+1)/6; Σk³ = [n(n+1)/2]².

**Worked example:** n=5: squares 55, cubes 225.

**Implementation:** `src/series.py: square_sum, cube_sum`.

## संवर्ग — pairwise products

[Original Sanskrit, translation and lexical notes — AB 2.23](GENERAL_MATHEMATICS.md#general-ab-2-23)

Expansion of the square of a sum includes each product of distinct terms twice. The subtraction removes each individual square; halving counts each pair once.

**Formula:** Σ(i<j) aᵢaⱼ = ((Σa)²−Σa²)/2.

**Worked example:** 2,3,4: (81−29)/2=26 = 6+8+12.

**Implementation:** `src/series.py: pair_product_sum`.

![Technical construction](../assets/images/progression.svg)



## Cycle 08 research

[Inverse गच्छ recovery and गुणोत्तर validation](lilavati/LILAVATI_CYCLE_08.md).
