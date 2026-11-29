# Cycle 13 — शेष, वर्गान्तर and compact modular products

**Research status:** Derived number theory built from the actual Cycle 12 repository. Original Sanskrit arithmetic remains the authority for its separate operations; the new modular grouping, bounded streaming, batching and factor-replay algorithm is an editorial mathematical construction, not an attested Sanskrit primality test. No historical collation gates promoted.

[Cycle 12](PRIME_GROUP_PRODUCTS.md) · [Cycle 11](PRIME_SQUARE_BLOCKS.md) · [Cycle 09 modular गुण–वर्ग and source foundation](PRIME_NUMBER_RESEARCH.md) · [अङ्कपाश](COMBINATORICS.md) · [वर्गमूल](ROOT_EXTRACTION.md) · [अपवर्तन](KUTTAKA.md) · [श्रेढी](SERIES.md).

[Implementation](../src/prime_modular_products.py) · [Tests](../tests/test_prime_modular_products.py) · [Reproducible benchmark](../tools/benchmark_prime_modular_products.py) · [Raw benchmark JSON](../data/prime_modular_products_benchmark.json).

## 1. Research objective

Cycle 12 represents a complete group of m consecutive 30-number blocks, starting at k, by the product `G_m(k) = ∏(x²−d²)`, with x=30k+15m and 4m squared offsets. Building a reusable exact product tree is effective for many queries, but its full integer products grow with the prepared bound. Can we preserve the common-divisor information without forming those integers?

Yes. Let N≥2 be the tested integer. Write any integer product P as P=tN+r, 0≤r<N. Every common divisor of N and P divides r=P−tN, and every common divisor of N and r divides P=r+tN. Therefore `gcd(N,P)=gcd(N,r)`. For r=0 the common divisor is N. This is an exact consequence of division and remainder, not a probability test.

## 2. Combine वर्गान्तर with शेष

The Cycle 12 formula is preserved with its same reflected candidate pairs. Set `X=(30k+15m) mod N`, `Q=X² mod N`, and initialize `R=1`. For each squared offset D, execute:

`T=(Q−D) mod N`, then `R=(R×T) mod N`.

At every step R equals the remainder of the prefix product, by induction: the difference between the unreduced prefix and its remainder is a multiple of N, and multiplication preserves that difference as a multiple of N. The final R equals `G_m(k) mod N`. No full integer group product is formed. Every residue multiplication has operands below N, so its temporary product is below N²; metadata such as offsets and indices are not claimed to be residues. Once the product residue is zero, it remains zero.

For successive nonoverlapping groups, advance the centre by `h=30m`. Retain `X'= (X+h) mod N` and `Q'=(Q+2hX+h²) mod N`. This is the square difference identity with remainder reduction. Reduce h first if needed; the modular update avoids recomputing unreduced squares. It does not remove the need to cover candidate divisors.

### Example: N=341

The native integer root returns bound 18. After excluding multiples of 2,3,5, the candidates are 1,7,11,13,17. The product is 17,017, but only its remainder 308 is needed. Intermediate remainders: 1,7,77,319,308. (77×13=1001, remainder 319; 319×17=5423, remainder 308.) Mutual division gives gcd(341,308)=11; hence 341=11×31.

### Example: a zero remainder does not mean prime

The *complete* first 30-block product reduced modulo 77 is zero because the factors 7 and 11 occur in it. The gcd is 77, not a proper factor. The exact standalone algorithm clips at floor sqrt(77)=8, so the partial product contains 1,7 only, giving 7. For other composite inputs, a zero residue can still occur within the exact bound (e.g. N=7×11×13=1001, all three factors occur below 31). Replay the implicated group and return the first proper divisor, or use a proper common divisor directly. Never interpret gcd=N or a zero remainder as a prime result.

![Residue stream and factor recovery](../assets/images/prime-modular-stream.svg)

## 3. Standalone exact factor procedure

1. Check 2,3,5 using the existing wheel lookup; these three numbers themselves are prime.
2. Extract the native integer square root b=floor sqrt(N). A perfect square gives a proper root factor immediately (unless the caller requests the least prime factor).
3. Stream complete m-block groups, only within 1..b. The final incomplete group is explicitly clipped, never rounded upward. The neutral 1 is allowed. A batch accumulates at most `batch_groups` group residues, reducing after each multiplication.
4. If the common divisor is 1, none of the candidates in this batch shares a prime factor with N. Proceed to the next batch.
5. If the common divisor is proper, return it (it need not be prime). If it is N, or least=True, replay the indicated candidate interval in ascending order and return the first divisor. A nonunit gcd ensures at least one candidate is divisible by a prime factor of N. Since all prime factors except 2,3,5 appear as candidates in ascending coverage, and previous batches had gcd 1, the first dividing candidate is the least prime factor. This proof also holds for the clipped tail.
6. After every candidate through b has been covered with gcd 1, N is prime. A composite has at least one prime divisor ≤b. This is exact, not a probable-prime test.

With a fixed group size, storage is bounded by offset metadata O(m) integers, the native root trace (depends on input digits), and a constant number of residue/loop states; no full interval product, prime list, or full product tree. The cached offset helper retains up to 16 group sizes across calls. Worst-case coverage is still O(sqrt(N)) candidate factors, with integer arithmetic costs depending on N's size. Replay may scan O(m×batch_groups) candidates. The optional least-factor policy affects runtime and is not the benchmark default.

## 4. Modular finite-difference recurrence

Cycle 12's degree-8m group row can also be initialized and updated *modulo N*. Reduction commutes with addition and subtraction: `(A±B) mod N = ((A mod N)±(B mod N)) mod N`. The order-(8m+1) differences vanish over the integers and hence vanish modulo N. Initialize at most 8m+1 group residues, compute the difference tableau modulo N, and update its last entries downward using `(last[i]+last[i+1]) mod N`. This is valid even for composite moduli and requires no modular inverse. O(m) residue state is retained. The initial difference tableau requires O(m²) arithmetic operations, so this is not automatically a speed improvement. The tests compare the recurrence with exact Cycle 12 products, including composite moduli.

## 5. Actual benchmark

Reproduce from the repository root (Python 3.13.5 was used):

```sh
python -m tools.benchmark_prime_modular_products 1000000
python -m tools.benchmark_prime_modular_products 1000000 --standalone 0,1,2,3
python -m tools.benchmark_prime_modular_products 1000000 --standalone 4,5,6,7
python -m tools.benchmark_prime_modular_products 1000000 --rows
python -m unittest discover -s tests -q
```

The initial combined standalone run exceeded the 20-second tool call limit. The completed runs below were repeated in two batches and saved after each input. No interrupted result is used. The independent sieve is only the full-range oracle; explicit trial division with integer root is only the standalone oracle. All returned factors were verified as proper divisors. These are local Python implementation measurements, not a claim of universal superiority. No external primality algorithm is adopted as textual authority.

### Batch comparison — every integer 2..1,000,000

Single validated pass per method, same range and proper-factor output contract. Timing includes validation; cached tree construction separately measured.

| Method | Seconds | Primes | Proper factors | Errors |
|---|---:|---:|---:|---:|
| Cycle 12 cached tree (8 blocks) | 0.548669 | 78,498 | 921,501 | 0 |
| Modular stream (8 blocks, 1 group per gcd) | 2.989643 | 78,498 | 921,501 | 0 |
| Modular stream (8 blocks, 8 groups per gcd) | 3.766053 | 78,498 | 921,501 | 0 |

Cached setup: 0.000065 seconds. The stream recomputes residues for each N; the fixed product is reusable, so Cycle 12 wins batch testing here. The smaller one-group gcd interval also helps composites with early factors. No full 1-crore stream scan is claimed for Cycle 13.

### Standalone exact comparison

Median of three fresh calls for each input, includes preparation and excludes oracle validation. Offset cache cleared each call; separate tracemalloc peak measurement includes Python allocations tracked during that call (not process RSS). Factor fields are in JSON. Direct wheel control uses Cycle 09 existing implementation.

| N | Reference least factor (prime if absent) | Fresh tree ms | Direct wheel ms | Stream 8×1 ms | Stream 8×8 ms | Stream 32×8 ms |
|---:|---:|---:|---:|---:|---:|---:|
| 999,983 | prime | 0.0391 | 0.0350 | 0.0401 | 0.0233 | 0.0429 |
| 1,000,036,000,099 | 1000003 | 851.3392 | 29.6339 | 21.8355 | 18.6748 | 16.8517 |
| 9,999,999,967 | prime | 16.7893 | 4.0106 | 2.1582 | 2.0160 | 1.8537 |
| 999,999,999,989 | prime | 881.9433 | 29.3479 | 25.9826 | 22.0212 | 20.5519 |
| 1,000,006,000,009 | 1000003 | 845.9496 | 28.0516 | 0.0166 | 0.0114 | 0.0109 |
| 700,000,000,021 | 7 | 618.5309 | 0.0022 | 0.0261 | 0.0476 | 0.1467 |
| 1,009,999,996,667 | 101 | 854.2742 | 0.0049 | 0.0263 | 0.0476 | 0.1579 |
| 99,991,299,973 | 99991 | 121.9868 | 2.6906 | 2.0084 | 1.7529 | 1.8142 |

Peak traced bytes (separate allocation runs):

| N | Fresh tree | Direct wheel | Stream 8×1 | Stream 8×8 | Stream 32×8 |
|---:|---:|---:|---:|---:|---:|---:|
| 999,983 | 2,108 | 600 | 3,040 | 2,976 | 6,840 |
| 1,000,036,000,099 | 11,554,884 | 456 | 3,668 | 3,680 | 7,584 |
| 9,999,999,967 | 804,900 | 312 | 3,468 | 3,504 | 7,316 |
| 999,999,999,989 | 11,554,728 | 288 | 3,716 | 3,752 | 7,656 |
| 1,000,006,000,009 | 11,554,788 | 600 | 1,630 | 1,598 | 1,558 |
| 700,000,000,021 | 9,621,044 | 280 | 3,608 | 3,608 | 7,516 |
| 1,009,999,996,667 | 11,598,352 | 328 | 3,672 | 3,696 | 7,604 |
| 99,991,299,973 | 2,877,332 | 288 | 3,616 | 3,652 | 7,496 |

The large prime and near-square semiprime show a marked benefit versus building a fresh full product tree. The modular stream was also faster than the existing Python direct wheel for those cases in this run, but the wheel has lower traced allocation and wins for easy small-divisor cases. The square shortcut is responsible for the near-instant square case; the existing bounded square-difference method is another useful control for close factors (not timed in this table). This is not a general performance theorem.

### Group-row generation, fixed modulus 999,999,999,989

1,000 groups per run; three-run medians, same residues, output materialized in the benchmark for validation.

| Blocks | Paired modular ms | Modular differences ms |
|---:|---:|---:|
| 1 | 0.5396 | 0.7588 |
| 4 | 2.0626 | 2.6195 |
| 8 | 4.3821 | 5.1261 |
| 16 | 8.3891 | 10.6337 |

Direct pairing wins in this test. Keep modular finite differences as a verified alternative, not the default.

## 6. Decision and next direction

- Bulk consecutive tests: retain Cycle 12 shared eight-block tree.
- Standalone large input: use modular streaming when an expensive fresh tree is not justified; cheap direct divisor tests and square checks remain valuable. Tune batch size against expected factor distribution, not merely a single benchmark.
- To reduce worst-case work below the square-root coverage, investigate fast evaluation of the repeated product polynomial at an arithmetic sequence of centres. The current fixed polynomial degree still grows with group width; neither the residue reduction nor finite differences proves sublinear work. The source-first distinction remains frozen.

154 integrated test methods passed; no historical gate promotion. Earlier source files and the original master ledger remain untouched. The project is still v1.
