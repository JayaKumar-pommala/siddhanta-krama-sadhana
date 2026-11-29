# Cycle 11 — त्रय–पञ्च screening, वर्ग and अङ्कपाश block construction

**Scope:** derived mathematical research using the actual Cycle 10 software baseline. Existing native root and mutual-division procedures are reused. The following combinations, lookup table and product-tree data structure are editorial deductions, not a claim that a Sanskrit source specifies this prime-testing algorithm. No new historical gate or manuscript reading is asserted.

[Previous cycle](PRIME_FACTOR_CONSTRUCTIONS.md) · [Native root extraction](ROOT_EXTRACTION.md) · [Mutual division](KUTTAKA.md) · [Successive products](COMBINATORICS.md) · [Product and difference, AB 2.24](GENERAL_MATHEMATICS.md) · [Implementation](../src/prime_square_screen.py) · [Tests](../tests/test_prime_square_screen.py).

## 1. 2, 3 and 5

A number greater than five that is divisible by any of 2, 3, 5 is composite. Handle 2,3,5 themselves as primes. All other candidates belong to one of eight residue classes, 1,7,11,13,17,19,23,29 modulo 30. The lookup table is derived by evaluating divisibility for all 30 residues. It is not a proof of primality for those eight classes. Example: 49 and 77 both survive this filter but are composite.

## 2. Squares and native odd increments

`(k+1)^2-k^2=2k+1` generates a prepared ascending row of squares with inverse root lookup, without calling a modern root routine or generating primes. For a single standalone query, native `square_root(n)` returns the integer root and remainder; zero remainder establishes a perfect square. For n>1 such a square has proper factor k, including powers such as 2401=49². An exact square need not have a prime square root. After the small screen, any square must have a square residue 1 or 19 modulo 30, equivalently 1 or 49 modulo 120 (mod 120 gives the stronger constraint). The converse is false: 241 is 1 modulo 120 but not a square. The residue test cannot establish a factor without the exact square check.

On a complete scan through 1,000,000, excluding the three primes themselves: small screening proves 733,331 composites; among survivors, 265 are exact squares; another 8,326 composites have a proper square-difference factor in four consecutive positions from ceiling square root, with parity filtering. The remaining 179,579 composites and 78,498 primes require the complete fallback. Counts are disjoint in this cascade. The count of composite survivors of the small screen that pass the mod120 square-residue gate is 11,849; only 265 are squares. This gate is useful for native root extraction but unnecessary for a prepared exact hash lookup in this benchmark.

The tested difference search uses AB 2.24's product/difference relation as a derived factor search: `n=a²-b²=(a-b)(a+b)`. Only proper factors are accepted. A bounded unsuccessful search is inconclusive; the tree supplies the exact fallback. The square table includes both n and the maximum possible difference within the prepared span. Four positions means four consecutive integer a values, before parity filtering, not four root evaluations. Examples: 49=7²; 77=9²−2²; 341=21²−10² (the third consecutive position from ceiling root 19). 97 is not certified prime by any preliminary screen.

One sequential validated run at 1 million, same setup: existing tree 0.653336 s; wheel lookup with same tree 0.632612 s; wheel + exact square lookup 0.635934 s; wheel + mod120 + square lookup 0.645969 s; wheel + square lookup + four-position square difference 0.759056 s. All return proper factors for 921,501 composites and prime for 78,498. Timings include independent sieve-label and factor verification; preparation is separate. The extra square checks save some tree calls but not overall runtime in this workload. [Raw screening benchmark](../data/prime_square_screen_1000000.json).

## 3. More useful combination: eight candidates expressed as four square differences

For block k>=0, let x=30k+15 and q=x². The eight surviving candidate divisors are

`x−14, x−8, x−4, x−2, x+2, x+4, x+8, x+14`.

Pair each with its opposite. Their product is exactly

`Q(k)=(q−196)(q−64)(q−16)(q−4)`.

This is the identity `(x−d)(x+d)=x²−d²`, four times. For k=0, x=15: the factors are 29,161,209,221, the same product as 1×7×11×13×17×19×23×29. Candidate 1 is neutral. The next q is available through the difference relation `(x+30)²=x²+60x+900`; initialize x=15, q=225. Therefore full block construction needs no per-candidate enumeration and no prime list. The last incomplete interval is explicitly clipped to the native square-root bound; at most eight individual residues are examined there. Storage is one product per block, grouped into a balanced tree, not eight leaves per block. Only a shared block is expanded into individual candidate values during factor recovery. It still covers all possible small divisors and is not a method to avoid the square-root search bound altogether.

### Exactness proof

For a composite n<=M, a least prime divisor p<=floor sqrt(n)<=floor sqrt(M) exists. If p is 2,3,5, the lookup returns it. Otherwise p is a factor of exactly one of the candidate blocks in its role as a candidate, so the whole product shares a divisor with n. If the gcd is 1, n is prime. If it is a proper factor, return it (may be composite). If it is n, descend left-first through groups sharing a nonunit gcd and examine the first such block in ascending candidate order. The earliest candidate sharing a nonunit factor is prime: if composite, a smaller prime factor of the shared divisor would precede it and be included. The special case where the earliest shared candidate equals n proves n prime; it is necessary because the fixed product may include small primes n<=floor sqrt(M). Optional least mode always descends, not returning a composite gcd early. All returned factors are positive and proper. No precomputed prime list is used. A trusted, complete tree and in-range n are required.

## 4. Benchmarks and controls

| Range | Mode | Time (s) | Padded leaves | Integer payload bytes | Errors |
|---|---|---:|---:|---:|---:|
| 1,000,000 | Cycle 10 candidate tree | 0.652502 | 512 | 3641 | 0 |
| 1,000,000 | Same tree, wheel lookup | 0.621630 | 512 | 3641 | 0 |
| 1,000,000 | Square-block tree | 0.595073 | 64 | 2071 | 0 |
| 10,000,000 | Cycle 10 candidate tree | 10.252156 | 1024 | 13070 | 0 |
| 10,000,000 | Same tree, wheel lookup | 9.682030 | 1024 | 13070 | 0 |
| 10,000,000 | Square-block tree | 9.684323 | 128 | 8733 | 0 |

1-million timings are medians of three passes with alternate order. 10-million timings are one pass each, not stable repeated medians. Same output semantics: any proper factor, not necessarily the least. All methods independently classify every n>=2 up to the stated bound and recover a proper factor for every composite; at 1 crore 664,579 primes and 9,335,420 composites. The sieve is a validation oracle only. Setup times are measured separately (median of five preparations). At 1 crore, candidate tree 0.000172 s, square block 0.000061 s in this run. The byte count is a proxy summing bit lengths of stored products rounded to bytes, including padding, not Python object overhead or process RSS. It does not include the auxiliary square table in the screening control. Raw [million benchmark](../data/prime_square_blocks_1000000.json) and [crore benchmark](../data/prime_square_blocks_10000000.json).

The square-block method is approximately 8.8% faster than the baseline at 1 million, and 5.5% faster at 10 million. At 10 million the wheel-lookup control is essentially identical in time, so the faster query time cannot be ascribed solely to the block formula. The block method reduces the number of padded tree leaves by a factor of eight, and stored integer payload by about 43.1% and 33.2% respectively. It is a new implementation improvement, not a universal superiority claim. In particular, preparation and full-product sizes will continue to grow with the root bound; standalone huge inputs are not benchmarked here. Neither the wheel nor the square screens alone prove primality.

## 5. Reproduce

From root: `python -m unittest discover -s tests -q`; `python -m tools.benchmark_prime_square_screen 1000000`; `python -m tools.benchmark_square_blocks 1000000 3`; `python -m tools.benchmark_square_blocks 10000000 1`. 143 integrated tests passed, including five new test methods. The new tests check exact square residues, the native odd-increment table, all 19,999 inputs through 20,000 in all screening modes and least/proper block recovery, direct equality of full products at boundary cases, and invalid ranges. The original source modules and ledger remain byte-for-byte unchanged. No live GitHub write is claimed.
