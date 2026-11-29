# SC-12 — सम्पूर्णचक्र (All-options chart audit)

**Scope:** SC-only extensions. Reopened actual SC01–11 source, cycle dossiers, preserved directional chart evidence and SC11 benchmark. No new SG or modern primality algorithm introduced. The existing C/GMP search backend, deterministic bounds, special-form dispatch, mixed neighbor/elliptic proof routines and independent verifier are unchanged. All chart switches are search/preparation operations, not historical Sanskrit primality rules.

## Actual source audit before SC-12

| Cycle | Existing SC11 runtime use | SC12 all-enabled treatment |
|---|---|---|
| SC01 दिशा | Deduplicated order rows; diagonal and opposite grouping not invoked | Direct two-diagonal lookup for small primes through 31, explicit opposite pairing, retain unpaired orders |
| SC02 वेध | Intersection masks not invoked | Validate norm for each association; intersect permitted prime supports through 100,000 (excluding direct screened primes); restore divisors of n−1 and retain 2 and discriminant exceptions |
| SC03 दृष्टि | Shared remainder tree active | Tree over paired order products grouped by common support, then separate factors |
| SC04 सर्वतोभद्र | 9×9 coordinate mapping primarily display | Lossless 9×9 index used in actual entry retrieval and directional lookup |
| SC05 शतपद | Deduplication active, 10×10 coordinate mapping mostly display | 10×10 cross-index into 9×9 entries; all associations retained |
| SC06 आवर्त | Strict recursion and success memo active | Same global caps and memo; optional cache-read ablation |
| SC07 व्यूह | Alternative curves, child search and rho retry active | Same alternatives retained; ablation limits to first ranked alternative and skips pending retry when initial candidates exist |
| SC08 पद्म | Smallest child first by default | Bit-length radial gain and class-number-one tie preference |
| SC09 संयुक्तचक्र | Selected combination | All compatible arithmetic and search operations active |
| SC10 तुलना | Benchmark | Same-input same-backend controls and ablations |
| SC11 श्रेष्ठपथ | Cheap neighbor proofs active; lookahead optional/off | Mixed proof paths and lookahead both active |

SC04/05 do not independently provide a divisor rule. SC10 is experimental validation, not a numerical operator. Alternative backends and preparation modes cannot all be the single default at once; the combined mode uses the compatible paired/tree/support combination and compares the alternatives separately. Only the directional screening stage uses small-prime cut-off 31; the remaining support still covers the configured full trial bound.

## Mathematical combination

For each parent v and trace t, opposite orders are v+1−t and v+1+t. The two diagonal conditions t ≡ ±(v+1) mod p are evaluated together when both orders exist. Other orders are not fabricated. Valid norm associations give permitted small-prime supports; their intersection is safe because if p divides the order, D u² ≡ (v−1)² mod p. Nonresidue exclusion applies only when the exceptions are restored. For orders having equal support, form paired products, reduce the support via a shared remainder tree, and strip supported prime powers from each original order. This keeps all distinct orders and their discriminants. The coordinate maps are invertible; not reductions of the search space to 81 or 100 cells.

The combined engine uses the same independent `verify_hybrid` verifier. A passing heuristic cannot certify a prime. Exact bounded leaves and special-form tests may terminate before any chart operations are necessary. Repeated prime children are cached within one search; failure is not an independently established composite result. No historical gate promotion.

## Full end-to-end results

18 archived candidate inputs, same configured SC11 limits, same C/GMP backend. Per configuration cold mask setup measured separately (precompute all 42 D supports at the applicable trial cutoff); query times include per-parent proof preparation, construction and final verification, exclude additional external verification and serialization. Exact same SC11 neighbor logic retained. No external library comparison or new modern algorithm in this cycle. Individual configurations measured sequentially once per candidate; selected configurations repeated. Earlier paired-diagonal experiment preserved separately; final affected configurations rerun after explicit two-diagonal grouping and mask memo optimization. Unaffected controls retain their earlier runs.

| Configuration | Proved / 18 | Search seconds | Initial mask setup seconds | Elliptic proof nodes |
|---|---:|---:|---:|---:|
| `sc11` | 18 | 1.379795 | 0.000000 | 64 |
| `base` | 18 | 1.369297 | 0.000002 | 64 |
| `all` | 18 | 1.749738 | 0.586263 | 57 |
| `only_directions` | 18 | 1.587303 | 0.000003 | 64 |
| `only_opposition` | 18 | 1.395292 | 0.000001 | 64 |
| `only_exclusion` | 18 | 1.524680 | 0.498776 | 64 |
| `only_tiles` | 18 | 1.400248 | 0.000002 | 64 |
| `only_radial` | 18 | 1.477604 | 0.000001 | 64 |
| `only_lookahead` | 18 | 1.506618 | 0.000001 | 57 |
| `all_without_directions` | 18 | 1.651053 | 0.489839 | 57 |
| `all_without_opposition` | 18 | 1.733965 | 0.538723 | 57 |
| `all_without_exclusion` | 18 | 1.664361 | 0.000002 | 57 |
| `all_without_tiles` | 18 | 1.728081 | 0.483453 | 57 |
| `all_without_radial` | 18 | 1.688793 | 0.489802 | 57 |
| `all_without_lookahead` | 18 | 1.588183 | 0.490177 | 64 |
| `all_without_shared` | 18 | 1.736727 | 0.481188 | 57 |
| `all_without_cache` | 18 | 1.788262 | 0.521369 | 57 |
| `all_without_alternatives` | 18 | 1.695041 | 0.492385 | 57 |
| `all_without_neighbor` | 18 | 1.850483 | 0.509286 | 78 |

All 19 configurations proved all 18 archived inputs. This is one-at-a-time addition and leave-one-out ablation, not all 1,024 possible switch settings. Shared/alternative/cache/neighbor are already on in the default, so their removal tests evaluate them within the full combination. The `all_without_cache` profile disables cache lookup (local storage still exists), so no memory inference.

| Repeated control | Proved / 18 | Search seconds | Setup seconds |
|---|---:|---:|---:|
| `sc11` | 18 | 1.356573 | 0.000001 |
| `base` | 18 | 1.426672 | 0.000002 |
| `all` | 18 | 1.708370 | 0.509348 |
| `only_opposition` | 18 | 1.452204 | 0.000001 |
| `all_without_lookahead` | 18 | 1.575327 | 0.488262 |

## Work actually performed, all-enabled versus unchanged SC11

| Metric | SC11 | All-enabled |
|---|---:|---:|
| orders | 2172 | 1992 |
| distinct_orders | 1468 | 1336 |
| nodes | 72 | 71 |
| elliptic_nodes | 64 | 57 |
| minus_nodes | 6 | 7 |
| dual_nodes | 2 | 7 |
| point_attempts | 1040 | 1018 |
| rho_evaluations | 486448 | 486448 |
| rho_gcd_calls | 2703 | 2703 |
| tile_entries | not instrumented | 1992 |
| diagonal_lookups | not instrumented | 4268 |
| mask_intersections | not instrumented | 1992 |
| paired_orders | not instrumented | 668 |
| remainder_roots | not instrumented | 668 |
| lookahead_checks | 0 | 388 |
| cache_hits | 0 | 0 |
| backtracks | 0 | 0 |

The all-enabled mode uses 57 elliptic nodes instead of 64, and 7 minus plus 7 dual nodes instead of 6 plus 2. Lookahead alone also reaches 57 elliptic nodes, which identifies it as the mechanism for changing the path on this sample rather than claiming that masks alone reduce proof steps. 668 paired product groups, 4,268 direct diagonal lookups, 1,992 association-based mask intersection applications and 1,992 tile entries actually traversed. Mask intersection counts are applications, not counts of distinct newly computed masks. Zero cache hits in this run: cache enabled but not useful on this dataset. Zero backtracks in archive; other inputs can backtrack.

## Previously held-out and larger inputs

| Configuration | Prior holdout proofs / 6 | Search seconds (holdout) | 101-digit seconds | 200-digit seconds |
|---|---:|---:|---:|---:|
| `sc11` | 5 | 0.873129 | 0.256794 | 1.528083 |
| `base` | 5 | 0.801118 | 0.291537 | 1.461412 |
| `all` | 5 | 0.975775 | 0.335258 | 1.431919 |
| `all_without_lookahead` | 5 | 0.895149 | 0.308503 | 1.436017 |
| `only_opposition` | 5 | 0.809871 | 0.279817 | 1.416681 |

Every listed configuration proved the 101-digit number; all were inconclusive for the bounded 200-digit case. The holdout set is the six pre-existing SC11 holdouts, not newly unseen inputs. Each produced five exact proofs, same unresolved candidate. All-enabled is slower on this sample even excluding initial mask setup. Removing lookahead restores simpler proof routes and reduces runtime, yet does not beat baseline. Timings vary across invocations; small differences do not establish a ranking.

## Validation and disposition

- 238 integrated tests passed, 45 documentation checks passed. Five new test methods: all 32 combinations of the five preparation switches on small curve-order cases; invalid norms and unpaired orders; actual all-enabled proof path; archived 598 chart entries / 408 distinct order keys (same residuals); bounded input dispatch.
- Final JSON retains 472 top-level configuration/input runs, 462 successful proof outputs independently checked (many repeats; not 462 distinct primes). Ten inconclusive runs, not composite claims. Earlier experimental data additionally preserved in `benchmark_initial.json`.
- Keep SC11 default. All options are accessible via `ChartOptions.all()` and separately toggled. No speed victory over SC11 or modern algorithms. The expensive full exclusion-table construction and additional lookahead/index work exceed the saved proof operations.
- Native backend built successfully, no new native code. Original SG and SC01–11 source modules byte-for-byte preserved. Historical source collation not expanded; no live GitHub writes or schedules.

## Reproduce

From repository root: `make -C native`; `python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`. For benchmarks, `PYTHONPATH=. python tools/benchmark_sc12.py archive sc11 base all only_directions only_opposition only_exclusion only_tiles only_radial only_lookahead all_without_directions all_without_opposition all_without_exclusion all_without_tiles all_without_radial all_without_lookahead all_without_shared all_without_cache all_without_alternatives all_without_neighbor`; use `repeat`, `holdout`, `large` with selected names for the other sets. This updates benchmark.json, so preserve prior evidence.

[SC12 combined operations](../../../../src/siddhanta_cakra/combined.py) · [SC12 search](../../../../src/siddhanta_cakra/sc12_search.py) · [Tests](../../../../tests/test_sc12_combined.py) · [Benchmark code](../../../../tools/benchmark_sc12.py) · [Final data](benchmark.json) · [Initial experiment](benchmark_initial.json) · [SC source register](../SOURCE_REGISTER.md).
