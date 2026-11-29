# Consolidated snapshot — validation and evidence boundary

**v1 / 1.0.0 · 2026-11-27**

This release integrates the accessible `siddhanta-ganita-v1-lilavati-audit.zip` baseline plus the seven manual research cycles. The archived worker outputs are retained in `shared/dossiers/`; the original candidate statuses in their JSON files are not modified. The historical master ledger in `research/lilavati/ledger.json` is the available baseline, not the later COORD-012 ledger.

## Reproduce the checks

From the repository root, with Python 3.9+ (no third-party runtime dependencies):

```sh
python -m unittest discover -s tests -v
python -m validation.compare
python tools/check_documentation_examples.py
```

Local execution of the integrated source gave **115/115 test methods passing**, including 110 baseline + cycle 03–07 test methods and five new manual-shadow test methods. The latter check both original examples, 1,225 rational shadow-pair cases, 1,600 two-shadow lamp configurations and invalid inputs. Earlier per-batch parameter counts are retained in their respective coordinator reports; these grids overlap and are not summed as independent research completions. The 45 documentation arithmetic checks also passed. The independent modern comparison is for validation only and does not determine native constants or formulas.

[Implementation register](IMPLEMENTATION_REGISTER.md) · [Formula register](FORMULAS.md) · [Research cycle index](../research/lilavati/RESEARCH_CYCLE_INDEX.md) · [Historical source ledger](../research/lilavati/LILAVATI_LEDGER.md) · [Machine-readable validation record](../data/consolidated_validation.json).

## Evidence status

The accessible baseline ledger reports 48 completed gates, 55 completed example records, 90 partial loci and 182 pending loci out of 272. The last scheduled coordinator report COORD-012 separately reported 1,000 of 5,440 gates and 201 tests. The underlying COORD-012 ledger and release were not available for this build: those figures are historical reported metrics, not the results of this snapshot. The current cycle proposal records are indexed but not applied to the master ledger. Software integration does not close linguistic, independent commentary or handwritten manuscript verification gates.

No existing baseline source module has been changed. Cycle 03–07 modules are copied into root `src/` without algorithm changes. The cycle 02 lamp procedure is copied with a provenance note and cycle 01 shadow-pair arithmetic is adapted from its validation-only checker to call the existing native rational root function. The original check utility remains in the archive. Existing diagram files remain unchanged. Hosted GitHub Actions, manuscript completeness and actual live GitHub upload are not verified by this local run.


## Cycle 08 increment

The accessible consolidated baseline (115 tests) and 11 new test methods passed together: **126/126**. The independent documentation arithmetic checker passed 45/45; the comparison module executed successfully. New test loops: 3,000 exact positive-increment count recoveries, 250 geometric power/sum parameter pairs, 69,904 explicitly enumerated formal four-pāda quadruples across 1–4 positions, 625 right-side squared quantities, 500 pointed-volume consistency cases, 500 brick/course configurations, original examples and invalid-input checks. These are test configurations, not closed historical gates. Four SVGs generated and parsed/rendered. The original master ledger is unchanged; historical COORD-012 source file is still not accessible.

[Detailed research](../research/lilavati/LILAVATI_CYCLE_08.md) · [Coordinator report](../shared/dossiers/lilavati-cycles/cycle-08/COORD-ondemand-08.md).


## Cycle 09

132/132 integrated test methods passed. [Full-range benchmark](../data/prime_research_benchmark.json): all six exact methods classified every integer 2–1,000,000 with zero errors; the new prefix method recovered proper factors for all 921,501 composites. [Scope and timing limitations](../research/PRIME_NUMBER_RESEARCH.md). No historical gate promoted.


## Cycle 10

138/138 unit methods, 45/45 documentation checks passed. Two factor-recovery methods verified on all 9,999,999 integers 2..1 crore, with 664,579 primes and 9,335,420 composites and no errors. The tree needs no prepared prime list, but does need a bounded candidate product. [Source and benchmark limitations](../research/PRIME_FACTOR_CONSTRUCTIONS.md) · [Raw results](../data/prime_constructions_benchmark.json). Six new public callables. Historical source ledger unchanged.


## Cycle 11 — 2–3–5 and square-block products

[Research, proof and benchmarks](../research/PRIME_SQUARE_BLOCKS.md) · [Implementation](../src/prime_square_screen.py). For x=30k+15, q=x², the product of the eight coprime-to-30 residues of a full interval is `(q−196)(q−64)(q−16)(q−4)`. Exact block tree tested through 1 crore; 143 integrated tests passed. Derived mathematics, no historical gate promotions.


## Cycle 12 — Combined square-block products

[Cycle 12 dossier](../research/PRIME_GROUP_PRODUCTS.md). 148/148 integrated tests and 45/45 documentation checks passed. Full million benchmark (six methods, three passes each) and crore comparison (two methods, one pass each) passed without classification or factor errors. Larger preparation matrix partly interrupted; completed measurements only retained. All representation rows matched direct pairing.


## Cycle 13 — Compact modular group products

[Full research and measured limits](../research/PRIME_MODULAR_PRODUCTS.md). 154/154 integrated tests and 45/45 documentation arithmetic checks passed. Every integer from 2 to 1,000,000 tested with both streaming configurations and the Cycle 12 control; zero classification errors, every proper factor independently checked. Eight standalone inputs independently trial-verified; three fresh timing runs and separate traced-memory run per method. Modular difference and paired rows agree. Full 1-crore streaming scan not performed; cached tree remains faster for the million-input bulk workload. Earlier source and historical ledger unchanged.


## Cycle 14 — Shared polynomial evaluation

[Full results and limitations](../research/PRIME_MULTIPOINT_PRODUCTS.md). 162/162 unit methods, 45/45 documentation checks passed. All four methods independently verified on 2..1,000,000, returning 78,498 primes and proper factors for all 921,501 composites; new methods completed in four disjoint checkpoints after the original combined run was interrupted. Nine standalone inputs independently trial-verified. No full crore scan or new memory measurement. No historical gate promotions.


## Cycle 15 — Combined product experiment

[Complete results](../research/PRIME_COMBINED_RESULTANT.md). 169/169 unit tests; 45/45 documentation checks. Both new methods verified every integer 2–1,000,000, with zero errors and all 921,501 proper composite factors. Standalone shared/aggregate through a prime near 10^18; direct resultant through near 10^16 only. Modern fixed-base MR64 separate classification control. Ordinary resultant slower on hard prime inputs, no full crore or memory test. Original ledger unchanged.


## Cycle 16 — Classification only

177/177 integrated methods and 45/45 documentation arithmetic checks. Three classification-only approaches match all flags through 1 crore, no factor recovery needed. The published deterministic bound and Pocklington theorem provide exactness; optional SymPy comparison above 64 bits is not an independent proof. Special-form Mersenne checks and two inconclusive general large inputs recorded. [Dossier](../research/PRIME_CLASSIFICATION.md) · [Raw results](../data/prime_classification_benchmark.json).


## Cycle 17 — Segmented sieve and recursive proofs

185/185 integrated tests, 45/45 documentation arithmetic checks. Segmented flags matched full odd flags through 100 million; high interval of 100,000 integers near 10^12 matched bounded MR exactly. Previously inconclusive 40-digit candidate now certified; 60-digit candidate inconclusive. Structured 60/100/180-digit primes generated and verified. [Full evidence](../research/PRIME_PROOFS.md) · [Raw results](../data/prime_proofs_benchmark.json).


## Cycle 19 — Same-machine C/GMP comparison

189/189 integrated tests (with optional backend built), 45/45 documentation arithmetic checks. Both compiled profiles matched every sieve flag through 1 million (999999 inputs; 78498 primes). 60 polynomial configurations and 240 interval products independently checked. [Dossier](../research/PRIME_NATIVE_GMP_COMPARISON.md) · [Benchmark JSON](../data/prime_native_backend_benchmark.json). Prior Python source and historical ledger preserved.


## Cycle 20 — Two-sided certificate validation

196/196 unit tests with optional backend built; 45 documentation arithmetic checks passed; 6 serialized dual certificates independently reverified. On all 4999 odd inputs 3..9999, 1228 primes certified and no incorrect certificates; generator uses exact bounded MR screening, so not a new classification-speed benchmark. Archive sample: 6/18 proved vs 4/18 with Cycle 17, different preparation budgets. [Dossier](../research/PRIME_DUAL_CERTIFICATES.md). Historical ledger and previous source modules preserved.

## Cycle 21 — Trace and equal-budget certificate checks

203/203 unit tests with compiled backend, 45/45 documentation checks. All six archived dual proofs reverified by both trace paths and original pair verifier; 4,999 odd inputs, 1,228 correct prime certificates, zero false certificates. Equal 300,000 global rho-evaluation cap yields 4/18 single-sided and 6/18 two-sided proofs; trial/witness work not equal. Same-GMP arithmetic controls separately benchmarked. [Dossier](../research/PRIME_TRACE_CERTIFICATES.md) · [Raw results](../data/prime_trace_certificates_benchmark.json). No historical gate promotions.

## Cycle 22 — Restricted elliptic certificates

210/210 unit tests (optional C/GMP built); 45 documentation examples. 17/18 archived inputs proved with staged CM search and all 17 serialized proofs independently checked. Different preparation budgets; not an equal-work speed benchmark. [Dossier](../research/PRIME_ELLIPTIC_CERTIFICATES.md).


## Cycle 23

215 tests passed with compiled GMP backend, 45 documentation examples passed; 18/18 archived expanded certificates independently verified. [Results and limitations](../research/PRIME_EXPANDED_ELLIPTIC.md).

## SC-14

250/250 local unit tests with GMP; 45/45 documentation checks; 12,600 native CM order-set comparisons; 598 archived entries checked, 408 residuals identical. [Detailed validation](../shared/dossiers/siddhanta-cakra/cycle-14/validation.json).

## SC-20

282/282 local unit tests with GMP; 45/45 arithmetic checks; 3,112,669 benchmark occurrences, 151,993 known prime labels; no observed SC classification discrepancies. [Detailed results](../shared/dossiers/siddhanta-cakra/cycle-20/benchmark.json).

## SC-25

303 integrated tests, 45 arithmetic checks, 3,056,131 labelled benchmark occurrences; 174,947 passed occurrences independently validated; zero observed errors. [Validation](../shared/dossiers/siddhanta-cakra/cycle-25/validation.json).
