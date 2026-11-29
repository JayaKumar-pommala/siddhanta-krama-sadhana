# SC-32-R2-V1 — पूर्णसंयुक्तचक्र: wheel-compatible rank compression

## Frozen objective and version policy
Return the exact Nth prime for any positive supported N, no full prime-prefix enumeration or precomputed rank-to-prime table. Continue SC-32-R2-Vn; no new individual chakra. Preserve R2 and earlier APIs. The mathematics is a contemporary derived chart application of established combinatorial prime counting and bounded segmented exclusion, not an authenticated historical Sanskrit formula. Modern Lehmer reference remains separate and is never called by SC. No closed-form index relationship is claimed.

## आवर्त + सममिति: wheel closure
With W in {30,210,2310}, let S(v) count surviving integers >1 after excluding all multiples of wheel primes; the wheel primes themselves are excluded from S and added back explicitly at output. For each surviving divisor prime p, the unchanged recurrence subtracts S(floor(v/p))−S(p−1) for v>=p². For high state i, H(i)=S(floor(x/i)), only gcd(i,W)=1 is needed because the next dependency i*p also has gcd(i*p,W)=1. For low states, S(v) is constant between wheel survivors, so store only v coprime to W. Map arbitrary v>=1 to the greatest survivor <=v; the index is floor(v/W)*phi(W)+prefix(v mod W)−1, implemented by a per-query direct index array. Initial low state at the k-th zero-based survivor is k (1 is excluded); high initial state is wheel count minus 1. When all necessary rows through floor(sqrt(x)) are complete, add the number of wheel primes <=x. Keeping the wheel primes separate is essential; attempting to include them in compressed low cells without preserving their rank boundaries was rejected in preliminary tests (x=49 with W=30). For x<3 return directly.

High states are updated in ascending denominator order (dependencies have larger denominator); low states in descending value order, using grouped equal subtraction values. Low counts fit uint32; high counts uint64. Wheel2310 retains 480/2310 positions, versus 1155/2310 odd positions: 58.44% fewer counting cells. Map entries and survivor coordinates add storage. V1's arrays require approximately 16*(r*phi(W)/W)+4*(r+1) bytes, versus R2's 12*ceil(r/2) bytes; wheel2310 yields ~7.32r versus 6r bytes. Peak storage stats include arrays, local marks and allocated basis, not wheel prefix, allocator overhead, Python or RSS. Fewer cells does not imply lower memory.

## Exact rank search
Preserve R2 bounded local repair and exact bracket/interpolation, using the smallest retained denominator greater than one instead of H(3) for the extra anchor. All wheel primes are explicitly included in the reconstructed small-divisor basis, plus retained low primes. If necessary, extend only that basis past the last root by exact trial division. Rank difference determines a bounded local interval; exact marking and counting there may resolve the target, otherwise continue rank probes. Every query starts independently. Maximum local span and existing domain limit x<=10^11 unchanged. At tiny ranks the interval may include some or all preceding primes incidentally, but the algorithm does not require full-prefix enumeration. No changes to SC32 primality screening.

## Benchmark protocol
Two seeds 3202352 (exploration) and 3202353 (fresh holdout), 91 arbitrary rank occurrences each, including upper rank stratum 500M–4,118,054,813. Five alternating rounds, matched inputs on same machine. Median total query time per stratum; SC construction, mapping, local repair and Python dispatch included. Independent native Lehmer reference uses warm precomputed small counting and phi tables, its initialization excluded (recorded in JSON). No persistent SC result caching. All outputs agreed with reference; independent endpoint checks pi(p)=N and pi(p−1)=N−1 after timing. The auto wheel thresholds (30 below 1000; 210 below 100000; 2310 otherwise) are inherited unchanged from R2, not tuned on holdout. No optimized primecount/Gourdon library benchmark; reference is the existing native implementation, not the fastest possible modern library.

### Fresh holdout — milliseconds (group median)
| Rank range | Queries | R2 | V1 auto | Native Lehmer | R2/V1 |
|---|---:|---:|---:|---:|---:|
| small | 30 | 0.156 | 0.119 | 0.038 | 1.31x |
| medium | 30 | 1.065 | 0.819 | 0.915 | 1.30x |
| large | 16 | 18.671 | 11.291 | 24.609 | 1.65x |
| very_large | 8 | 55.006 | 28.723 | 160.567 | 1.92x |
| extended | 4 | 136.176 | 57.061 | 476.989 | 2.39x |
| upper | 3 | 352.442 | 151.976 | 1986.277 | 2.32x |
| Sum of medians | 91 | 563.517 | 249.989 | 2649.395 | 2.25x |

V1 is 2.25x faster than R2 and 10.60x faster than this tested Lehmer reference on this weighted workload; upper indices dominate total time. Small group still favors Lehmer. Holdout full probes 172 → 175; counting updates 279,507,707 → 117,466,933 (57.97% reduction); local mark writes 5,605,340 → 7,030,249. The gain comes from cheaper charts, not fewer rank probes. Peak allocated chart/temporary storage 2,170,193 → 2,529,235 bytes. No asymptotic or universal modern superiority claim.

### Exploration — milliseconds (group median)
| Rank range | Queries | R2 | V1 auto | W30 | W210 | W2310 | Native Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.127 | 0.121 | 0.116 | 0.128 | 0.286 | 0.041 |
| medium | 30 | 1.505 | 1.092 | 1.221 | 1.035 | 1.155 | 1.424 |
| large | 16 | 16.285 | 11.496 | 11.865 | 11.844 | 11.285 | 23.280 |
| very_large | 8 | 62.473 | 29.542 | 37.867 | 32.525 | 29.617 | 163.794 |
| extended | 4 | 128.739 | 53.137 | 71.268 | 58.269 | 54.444 | 433.436 |
| upper | 3 | 466.528 | 196.087 | 234.637 | 199.449 | 183.028 | 2771.653 |

## Reproduction and limits
`make -C native all rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v1.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v1.py --holdout`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`. All previous versions are preserved. Source: [Rank2V1](../../../../../src/siddhanta_cakra/rank2_v1.py), [native chart](../../../../../native/derived/sc32_rank2_v1.inc), [tests](../../../../../tests/test_sc32_rank2_v1.py). [Exploration](benchmark.json), [Holdout](holdout.json), [Validation](validation.json). Next V2: reuse wheel position maps across rank probes within one query, investigate full count-state reuse (not yet implemented), and compress map storage without sacrificing speed. No GitHub commit.

## Final validation
339 integrated tests and 45 documentation checks passed; 4,236 independently checked bounded ranks, 1,563 bounded counts, 182 benchmark occurrences and 364 independent endpoint checks. Maximum supported rank 4,118,054,813 returns 99,999,999,977, verified against native Lehmer; next rank rejected. All 82 earlier src Python modules preserved byte-for-byte. No observed rank discrepancies. Preliminary 3,300 R2 count comparisons are separate from independent checks.
