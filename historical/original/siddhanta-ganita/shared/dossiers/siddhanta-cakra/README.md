# सिद्धान्त चक्र — Siddhanta Cakra SC-01–SC-10

**Consolidated release on SG-23 foundation.** Separate cycle naming. The original SG23 Python modules, C/GMP source and historical ledger remain unchanged. Ten workstreams, ten local verification processes, ten passed new tests, 225/225 full suite and 45/45 documentation checks. This is a bounded research release, not historical chart collation completion or a complete ECPP engine.

[Master ledger](MASTER_LEDGER.md) · [Source register](SOURCE_REGISTER.md) · [Worker group](worker_group.json) · [Worker execution](data/worker_run.json) · [Benchmarks and certificates](data/benchmark.json).

## Main finding

Shared remainder-tree preparation is the strongest useful default. Deduplicate candidate orders while retaining all curve associations, reduce the primorial through a tree and strip every supported prime power. SC02 intersections did not tighten the archived supports further. SC04/05 are lossless display and indexing, SC06/07/08 manage recursive search but do not create primality conditions. See each cycle report for separate evidence.

| Preparation strategy | Median ms (3 runs; 408 distinct orders) |
|---|---:|
| straight | 82.718 |
| paired | 66.298 |
| shared_remainder | 24.643 |
| intersection_mask | 24.451 |

All outputs match archived residuals. The initial intersection masks require 2.539 s; cached query excludes setup. Primorial and common blocks are prepared outside this top-level query benchmark. The end-to-end proof runs include these costs.

| Complete proof route (18 archived inputs) | Proved | Seconds |
|---|---:|---:|
| sg23 | 18/18 | 5.182 |
| sc09 | 18/18 | 2.191 |
| sc08_radial | 18/18 | 2.211 |
| paired_control | 18/18 | 2.310 |
| sg23_repeat | 18/18 | 5.147 |
| sc09_repeat | 18/18 | 2.188 |

Matching settings: same projective GMP backend, 42 discriminants, prime cutoff 100,000, 128 nodes, depth 40, 12 point attempts per curve, 1 million rho evaluations per parent search including recursion, 100,000 per order. Each input measured once per configuration; second pass for main routes. External certificate check excluded from timing but all successful certificates checked. Actual rho evaluations differ: not equal actual work. No speedup from radial ranking proved. Default SC09 uses shared remainder tree and smallest-child ranking; intersection masks are experimental.

## Larger inputs

101-digit example 10^100+267: SG23 1.003 s, SC09 0.505 s; both proved. 200-digit bounded experiment with 24 nodes, cutoff 10,000, no rho: both inconclusive, SC09 slower (4.246 s vs 2.317 s). More exploration, not a proof. Published FLINT example 17 ms ECPP, 29 ms APRCL is a different-machine reference; no controlled production comparison available here.

## Use

From repository root, `make -C native` (GMP dev headers). Run `python -m unittest discover -s tests -q`, `python tools/check_documentation_examples.py`, `PYTHONPATH=. python tools/run_sc_workers.py`, `PYTHONPATH=. python tools/benchmark_siddhanta_cakra.py`, `PYTHONPATH=. python tools/benchmark_sc_followup.py`. The followup appends repeat, paired-control and 200-digit measurements. These benchmark commands take actual runtime and write JSON. For large general candidates use `from src.siddhanta_cakra import chart_certificate`; supply `backend=ProjectiveBackend()` from `src.prime_expanded_elliptic`. For n below the deterministic bound, use `is_prime_bounded` separately. `None` from chart_certificate means no proof returned, not composite. No automatic scheduled execution.

[Operations](../../../src/siddhanta_cakra/operations.py) · [Proof search](../../../src/siddhanta_cakra/search.py) · [Tests](../../../tests/test_siddhanta_cakra.py).

## Cycle dossiers

- [SC-01 — दिशा — Directional relationships](cycle-01/README.md)
- [SC-02 — वेध — Combined exclusion](cycle-02/README.md)
- [SC-03 — दृष्टि — Shared multidirectional arithmetic](cycle-03/README.md)
- [SC-04 — सर्वतोभद्र — Multidimensional constraint mapping](cycle-04/README.md)
- [SC-05 — शतपद — Coordinate-based search index](cycle-05/README.md)
- [SC-06 — आवर्त — Recursive transformations](cycle-06/README.md)
- [SC-07 — व्यूह — Alternative proof paths](cycle-07/README.md)
- [SC-08 — पद्म — Radial and hierarchical grouping](cycle-08/README.md)
- [SC-09 — संयुक्तचक्र — Combined chart proof engine](cycle-09/README.md)
- [SC-10 — तुलना — Benchmark against other implementations](cycle-10/README.md)

![Exact directional residue chart](assets/directional-grid.svg)

## SC-11 — श्रेष्ठपथ hybrid release

[Research dossier](cycle-11/README.md) · [Benchmarks and complete certificates](cycle-11/benchmark.json) · [Hybrid implementation](../../../src/siddhanta_cakra/hybrid.py). Optional GMP modular-root search plus mixed proof types and verified child trees. 18/18 archived proofs, 5/6 fresh probable-prime candidates, 233/233 integrated tests. Same-input SC09 repeat 2.195 s versus SC11 native 1.373 s. External production superiority not established. Previous SC-01–10 metrics above are historical.


## SC-12 — All-options audit

[Full SC12 dossier](cycle-12/README.md). All compatible direction, exclusion, shared tree, dual-grid index, recursive alternatives, radial ranking and lookahead options now run together in a separate variant. Nineteen controls proved all 18 archive candidates. Full mode slower than SC11, which stays default. See updated ledger and raw measurements.

## SC-13 — Rotational fused chart

[SC13 dossier](cycle-13/README.md) · [Raw preparation comparison](cycle-13/preparation.json) · [Complete proof benchmarks](cycle-13/benchmark.json). Compact signed trace orbits, active-prime masks, square-class root reuse, optional composition, lazy rank and staged rings. No new primality theorem or compiled kernel. Full active profile is faster than cold SC12 but does not consistently beat SC11; SC11 remains preferred. 246 tests passed.

## SC-14 — Dynamic chart

[SC14 dossier](cycle-14/README.md) · [Proof benchmarks](cycle-14/benchmark.json) · [Preparation benchmark](cycle-14/preparation.json). Hit-driven, opposite-root orientation, incremental and feedback regions. 250 tests passed. Modest archive speed improvement in light mode; richer feedback reduces work, mixed holdout timing.

## SC-15 — Transformational chart

[SC15 dossier](cycle-15/README.md) · [Proof benchmarks](cycle-15/benchmark.json) · [Preparation benchmark](cycle-15/preparation.json). Invertible odd-modulus diagonal basis, exact signed square-class composition shared between norm and class-polynomial roots, transposed neighbor preparation. 256 tests passed. Full preparation 11.1% less time; no consistent complete-proof advantage.

## SC-16 — Relationship propagation

[SC16 dossier](cycle-16/README.md) · [Proof benchmark](cycle-16/benchmark.json) · [Preparation benchmark](cycle-16/preparation.json). Norm-family propagation and optional point reuse. 260 tests passed; existing SC11 default unchanged.

## SC-17 — Reverse chart

[SC17 dossier](cycle-17/README.md) · [Proof benchmark](cycle-17/benchmark.json). Selective reverse intersection, 264 tests; no new primality algorithm or default change.

## SC-18

[सन्धिचक्र — direct determination](cycle-18/README.md): rotate and intersect divisor support, select adaptive signed quadratic direction, eliminate squares. Fast direct classification, independent passed-only validation outside benchmark, no new modern prime algorithm. [Primary data](cycle-18/benchmark.json) · [Followup](cycle-18/followup.json).

## SC-19 — महाचक्र

[Current direct determination experiment](cycle-19/README.md): compact split wheels and rotational predecessor propagation; 277 tests, zero observed errors on final labelled sample.

[SC-20 — सूक्ष्मचक्र: Micro-chart](cycle-20/README.md). Direct determination, raw machine-word interface and selected chart construction. No new primality algorithm.

[SC-21 — गतिचक्र: adaptive mathematical direction](cycle-21/README.md). Expanded exclusion and adaptive movement of existing direct-determination conditions. [First-stage data](cycle-21/benchmark.json) · [Final live-feedback benchmark](cycle-21/final_benchmark.json).

[SC-22 — त्रिकालचक्र: successive arithmetic states](cycle-22/README.md). Conditional predecessor propagation and native tail squarings. [Benchmark](cycle-22/benchmark.json).

[SC-23 — लयचक्र](cycle-23/README.md). [Benchmark](cycle-23/benchmark.json) and [validation](cycle-23/validation.json).

[SC-24 — समन्वयचक्र](cycle-24/README.md). [Clean benchmark](cycle-24/benchmark.json) · [Initial run](cycle-24/first_benchmark.json) · [Validation](cycle-24/validation.json).

[SC-25 — एकीकृतचक्र](cycle-25/README.md). [Query benchmark](cycle-25/benchmark.json) · [Setup benchmark](cycle-25/setup.json).

[SC-26 — बहुचक्र](cycle-26/README.md). [First experiment](cycle-26/first_benchmark.json) · [Final benchmark](cycle-26/benchmark.json) · [Validation](cycle-26/validation.json).

[SC-27 — संक्षेपचक्र](cycle-27/README.md). [All profiles](cycle-27/benchmark.json) · [Repeated benchmark](cycle-27/clean_benchmark.json) · [Validation](cycle-27/validation.json).

[SC-28 — मूलचक्र](cycle-28/README.md). [Primary benchmark](cycle-28/benchmark.json) · [Joint benchmark](cycle-28/joint_benchmark.json) · [Validation](cycle-28/validation.json).

[SC-29 — व्यापकचक्र](cycle-29/README.md). [Final benchmark](cycle-29/benchmark.json) · [First benchmark](cycle-29/first_benchmark.json) · [Validation](cycle-29/validation.json).

## SC-30

[Invariant-state determination and modern reference comparison](cycle-30/README.md). No additional witness exponentiation in observed/positions profiles; optional remaining-witness profile increases exact coverage.

## SC-31

[Complementary-factor symmetry](cycle-31/README.md). [Benchmark](cycle-31/benchmark.json), [rhythm benchmark](cycle-31/rhythm_benchmark.json), [validation](cycle-31/validation.json).

[SC-32 — पूर्णसंयुक्तचक्र](cycle-32/README.md) · [benchmark](cycle-32/benchmark.json) · [validation](cycle-32/validation.json).

[SC-32-R — arbitrary exact prime rank](cycle-32/rank/README.md).

[SC-32-R2 — Optimized arbitrary rank](cycle-32/rank2/README.md). [Holdout](cycle-32/rank2/holdout.json).

[SC-32-R2-V1 — wheel-compatible rank compression](cycle-32/rank2-v1/README.md). [Exploration](cycle-32/rank2-v1/benchmark.json) · [Holdout](cycle-32/rank2-v1/holdout.json).

[SC-32-R2-V2 — invariant coordinate reuse](cycle-32/rank2-v2/README.md). [Holdout](cycle-32/rank2-v2/holdout.json).

[SC-32-R2-V3 — grouped corrections and low-row reuse](cycle-32/rank2-v3/README.md).

[SC-32-R2-V4 — high-chart rank anchors](cycle-32/rank2-v4/README.md).

[SC-32-R2-V5 — single-chart exact rank determination](cycle-32/rank2-v5/README.md).

[SC-32-R2-V6 — Live-column retirement and exact word arithmetic](cycle-32/rank2-v6/README.md).

[SC-32-R2-V7 — Late-row contraction](cycle-32/rank2-v7/README.md).

[SC-32-R2-V8 — Compact folded early-row wheels](cycle-32/rank2-v8/README.md).

[SC-32-R2-V10](cycle-32/rank2-v10/README.md): shared exclusion and paired rows.

[SC-32-R2-V13 — symmetric late-row contraction](cycle-32/rank2-v13/README.md).

[SC-32-R2-V14](cycle-32/rank2-v14/README.md) — fixed small symmetry, shared seed quotients, experimental sparse retirement; stable hybrid recommended.


- [SC-32-R2-V15: Reverse dependency high-state closure](cycle-32/rank2-v15/README.md) — experimental.
