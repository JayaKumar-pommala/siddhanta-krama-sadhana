# SC-13 — आवर्त–संयुक्तचक्र (Rotational and fused mathematical charts)

**Scope:** investigate interactions of existing Siddhanta Cakra operations only. No new modern primality algorithm, discriminant family, SG theorem, certificate condition or native C kernel has been added. The existing SC11 `verify_hybrid` remains the independent authority for all successful certificates. SC11 remains the recommended complete-proof default until a repeatable speed advantage is established. SC13 is an optional compact chart and search profile.

## 1. Evidence and terminology

Actual SC12 repository, `combined.py`, `sc12_search.py`, `operations.py`, `hybrid.py`, `native_search.py`, all archived chart records and SC11 input sets were reopened. The [existing source register](../SOURCE_REGISTER.md) and historical direction/Śatapada audits are retained unchanged. The directional and rotational operations below are independently derived numerical identities. No claim is made that Jyotiṣa texts prescribe these particular modular rotations, elliptic orders, factor masks or prime-proving procedures. No historical collation gate is promoted.

## 2. Rotation and exact label restoration

Let c=N+1; the two orders are M−=c−t, M+=c+t. For modulus p, place the coordinate (a,b)=(c mod p,t mod p). The two diagonals are a=b (minus) and a+b=0 mod p (plus). Quarter turn R(a,b)=(-b,a) mod p swaps the two diagonal predicates. R² negates both coordinates and preserves them, R³ swaps them again, R⁴ restores the original coordinate. This is true over every modulus p≥2, including composite p. The origin is the modular origin, not the physical centre of a displayed square. When rotating a physical 9×9 or 10×10 tile, use (r,c)→(c,s−1−r) and retain its tile address; inverse rotation recovers the original coordinates exactly. A physical tile rotation is not itself a modular divisibility operation.

![Rotational label preservation](assets/rotation.svg)

Reflecting only t to −t exchanges the two orders. Because the norm depends on t², the same valid discriminant relation applies to the reflected order. Store one canonical row t≥0 per pair, keeping original order signs, D associations and unpaired orders. For t=0 store only one order. A D association may be absent or invalid; it cannot establish an exclusion unless its norm validates. SC04 and SC05 can address this sparse index through reversible views without constructing two complete tiled maps. `tile_entries` counts source entries ingested, not cells actually drawn. The view utility `rotate_tile` is tested separately; full physical-board rotation is not required in the arithmetic loop.

## 3. संयुक्तवेध + दृष्टि + दिशा: active-support fusion

For the reusable squarefree product P of all configured small primes, form H_i=c²−t_i² for a complete opposite pair, or the single existing order for an unpaired orbit. Compute G=gcd(P, product_i H_i). Every possible small-prime hit in the chart belongs to G, and no prime in P outside G can divide any order. This is the existing shared-product principle applied once at the entire chart level. Only primes dividing G need further masks. Extract them by the existing SC11 support-tree descent (given the root GCD); there is no new factoring theorem.

For a valid negative discriminant D, the exclusion identity Dv²≡(N−1)² mod p applies to either sign. Share its mask with other discriminants in the same signed square class, D=−s f², adding back p|f and the established exceptions p=2 and p|(N−1). Prime p|s is retained. Intersect the masks belonging to every valid norm on the canonical orbit. Empty valid association set leaves the support unrestricted. Use bitsets over the active prime subset only, and calculate rotated diagonal hits for active p≤31. Remaining active support is handled by a grouped GCD and exact separation. Optional `active_direct` uses direct diagonals for all active primes. All outputs strip all powers of each supported prime and preserve every original D association. A cheaper `paired` profile uses the same orbit and root support but bypasses explicit masks/diagonals; `shared` retains the original per-order tree. These are alternative preparation modes, not simultaneous independent additions.

On 598 archived rows (408 distinct orders), 204 canonical opposite rows were sufficient. At cutoff 100000 there are 9592 small primes, but the sum of per-parent active support sizes is only 582 across 18 parents (mean 32.33). The compact active mode performed 18 root support calculations, 299 valid mask-intersection applications and 174 square-class masks. It retains all 598 associations, and residuals match all 408 reference residuals. Rotation turns are applied on direct active prime hits with the original labels restored; no hypothetical planetary movement or historical chart interpretation enters proof conditions.

## 4. भावना + वर्गप्रकृति + आवर्त: rotate across square classes

For positive small d=s f² with s squarefree, a verified root r²≡−s mod N gives (fr)²≡−d mod N. In the existing CM order generator d=−D/4 when D is divisible by 4, otherwise d=−D. There are 42 D values, 39 distinct requested d values and 27 squarefree classes. For prime modulus and unit f, the two root signs cover exactly the same possibilities as the existing generator; both signs are considered by that generator. Nonunit f uses the original search kernel. Any returned modular root is explicitly checked. For composite moduli, this is only a search rule; different roots or unsuccessful searches do not imply primality or compositeness.

A second optional composition uses three already verified roots of negative square classes. When abc=s f², r_a r_b r_c / f (mod N) is a root of −s, provided f is invertible. Static candidate relations are constructed lazily using exact small integer common divisors, and only previously verified roots are used. This is a derived composition of existing SC arithmetic, not a new primality algorithm. The default square-class mode does not require the triple composition table. In the 18-parent root-generation test, the number of original kernel calls is reduced from 702 to 486 (27 per parent), then to 458 with triple composition. All generated order sets match the original.

## 5. व्यूह + पद्म + श्रेष्ठपथ + आवर्त

- The eager lookahead mode batches the same existing neighbor factorizations of children q−1 and q+1 using shared remainders; root support descent is reused. Cached terminal scores are indexed by child q, not by repeated (q,order,D) rows. Same proof conditions, same factor-preparation budget.
- `lazy_rank=True` visits rows in base radial rank, yields terminal candidates as they become known, and defers nonterminal candidates. This yields exactly the same rank ordering as eager sorting by terminal flag and base rank if exhausted; early successful proofs avoid unused lookahead. No claim that the heuristic terminal flag itself proves q.
- `first_ring=9,13,21` attempts the specified first discriminant region, and early termination is permitted only for a verified bounded child and valid elliptic witness. Otherwise the rest of the chart is opened and all associations merged. The initial ring can change search order within fixed budgets. No guaranteed improvement or completeness. Full-ring control and unchanged SC11 remain available.

## 6. Actual preparation benchmark

Five runs per method, alternating method order; all compare the exact same 598 archived entries and independently check associations and residuals. Shared 100000 prime-product setup 10.693 ms is excluded from all timings (measured separately). SC12 cold clears its mask/product caches each run; SC12 warm builds its masks before the timer. SC13 constructs its per-parent active masks within the timer, with no global exclusion table. Times include result checks. Static triple relation setup, when requested, 0.923 ms separately measured.

| Preparation | Median ms | Scope |
|---|---:|---|
| SC03 shared remainder tree | 30.222 | Lightweight exact control |
| SC12 all-compatible, cold | 780.730 | Includes large mask construction |
| SC12 all-compatible, warm | 70.991 | Masks prepared before timing |
| SC13 canonical paired | 28.580 | Exact residuals, no explicit exclusions |
| SC13 active fused | 50.097 | Paired + active exclusion + rotated diagonals |
| SC13 active direct | 48.800 | Diagonals over all active primes |

Active fused reduces cold preparation by approximately 93.6% (15.6×), warm preparation by 29.4% (1.42×), but is slower than SC03 or paired. This is a chart-preparation win, not an independent prime-proof speedup. Stored active masks are sparse; no full peak-memory benchmark is claimed.

Five-run separate CM proposal generation on the same 18 parents (42 D each), exact order-set equality checked:

| Root route | Kernel calls | Median ms |
|---|---:|---:|
| Original | 702 | 40.452 |
| Shared square classes | 486 | 36.138 |
| Three-root composition | 458 | 34.529 |

Fewer root calls are meaningful even where elapsed-time noise or other operations dominate.

## 7. Complete proof benchmark

Two final full passes with opposite configuration order (`archive_cold_a`, `archive_cold_b`), identical 18 archived inputs, existing C/GMP backend, same configured limits as SC12: 100000 trial cutoff, 128 nodes, depth 40, 12 point attempts per curve, one million rho evaluations including recursive preparation and 100000 per order. SC12 mask caches cold at start of each configuration; lazy construction included in measured per-input time; within a configuration its masks are reused. SC13 no full global mask setup. All measurements include complete internal certificate verification, not separately repeated external verification. These are local two-run medians, not universal rankings. All 18 proofs in each run independently checked. `active` retains all compatible arithmetic operations, radial ranking, mixed proofs and lookahead. `paired` does not apply explicit exclusion or direct diagonal stages.

| Configuration | Run A s | Run B s | Median s | Elliptic nodes |
|---|---:|---:|---:|---:|
| SC11 | 1.6658 | 1.5575 | 1.611624 | 64 |
| SC12 all (cold) | 2.5863 | 2.7261 | 2.656187 | 57 |
| SC13 active fused | 1.7395 | 1.7172 | 1.728384 | 57 |
| SC13 paired | 1.6828 | 1.6299 | 1.656338 | 57 |
| SC13 active lazy rank | 1.6906 | 1.7166 | 1.703596 | 57 |
| SC13 paired lazy rank | 1.7785 | 1.6847 | 1.731560 | 57 |
| SC13 active + root composition | 1.7236 | 1.8244 | 1.773988 | 57 |
| SC13 shared tree + root classes | 1.6174 | 1.7149 | 1.666154 | 64 |

Thus the active fused chart is ~1.54× faster than cold SC12 on full proofs, while retaining its 57 elliptic nodes. The lighter SC11 remains faster on the final median and on the prior holdout. The paired profile is close but does not establish a repeated victory. Do not compare cold SC12 to earlier SC12 search-only times without including its mask setup. Earlier exploratory `archive`, `archive_final`, `archive_lazy` measurements in benchmark.json are retained as historical stages of the implementation, not used as final release timings. Triple composition reduced kernel calls on the same 57-node paths (2223 original in the no-root control, 1539 shared, 1439 composed), but did not improve complete end-to-end time consistently. Lazy ranking reduced lookahead checks 388→248 (262→180 unique evaluated children) while preserving paths and 57 elliptic nodes. First-ring trials proved all 18 but had only 2–3 early terminations across 57 node ring attempts, with more support preparations; no runtime advantage established. All 19th-century or modern mathematical terminology remains separate from original Sanskrit rules.

Final previously held-out (six prior SC11 holdouts; not newly generated) and larger results, one pass:

| Method | Holdout (5/6 proved) s | 101-digit proof s | 200-digit inconclusive s |
|---|---:|---:|---:|
| SC11 | 0.8779 | 0.2905 | 1.9834 |
| SC12 cold | 1.6336 | 1.0636 | 1.8476 |
| SC13 active | 1.2507 | 0.3161 | 1.7941 |
| SC13 paired | 1.6970 | 0.3055 | 1.6298 |
| SC13 lazy active | 1.0916 | 0.3380 | 1.7676 |
| SC13 composed active | 1.0103 | 0.4808 | 2.2774 |
| SC13 shared rotated | 1.0735 | 0.3790 | 1.9906 |

All seven methods proved the 101-digit sample and had the same 5/6 holdout coverage; no 200-digit proof completed under its restricted limit (10000 trial cutoff, 24 nodes, zero rho). Faster failure is not a proof gain.

## 8. Reproduction and validation

`make -C native`; `python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`. New tests: [SC13 tests](../../../../tests/test_sc13_rotation.py) cover rotation/inverse and swapped-label identities for moduli 2–31 (including composite), physical 9/10 tile round-trips, exact composition identities, unpaired/invalid norms, full archived residuals and small actual orders, existing factor support equality and 12,600 actual CM order comparisons; full proof modes and bounded dispatch. 246/246 suite passed; 45/45 documentation arithmetic checks. No new native source or verifier. Existing source files preserved. No external proof engine benchmark, no live GitHub write and no recurring schedule. No historical gate promotion.

`PYTHONPATH=. python tools/benchmark_sc13_preparation.py`; `PYTHONPATH=. python tools/benchmark_sc13.py archive_cold_a sc11 sc12 active paired lazy_active lazy_paired composed_active shared_rotated`; reverse order in `archive_cold_b`; run `holdout` and `large` for the corresponding existing sample. Benchmark files are updated by these scripts; archive existing evidence before rerunning.

[Rotation and fused operations](../../../../src/siddhanta_cakra/rotation.py) · [Search variant](../../../../src/siddhanta_cakra/sc13_search.py) · [Benchmark runner](../../../../tools/benchmark_sc13.py) · [Preparation runner](../../../../tools/benchmark_sc13_preparation.py) · [Preparation raw data](preparation.json) · [All proof benchmarks and certificates](benchmark.json).

## 9. Next SC-specific question

The chart has been compressed and its cold cost greatly reduced, but SC11 still wins the final prime-only proof workload. Next investigate how to select the smallest necessary active subset using previously obtained support and child relationships, so that even the compact chart does not evaluate all its regions. Do not expand or add a modern theorem merely to claim speed. Retain full active mode and all comparisons. Rotating views preserve information; rotation alone does not magically create additional divisibility evidence.
