# Siddhanta Ganita — सिद्धान्त गणित

**v1 · 1.0.0** | Sanskrit-source-based native mathematics.

This repository reconstructs Sanskrit mathematical principles, operations, geometry, algorithms and reasoning across multiple original texts. The foundational 3438-radius ज्या system, time mathematics and astronomical kernels remain intact as mathematical applications. The new general mathematics modules are based on आर्यभटीयम्, ब्राह्मस्फुटसिद्धान्तः and the बौधायन and आपस्तम्ब शुल्बसूत्र traditions. The [mathematics-first roadmap](research/MATHEMATICS_ROADMAP.md) supersedes the astronomy-first priority order.

![Bow geometry](assets/images/dhanus-jya-shara.png)


## Consolidated repository — current entry points

**Accessible v1 snapshot:** all eight manual-cycle dossiers, original Sanskrit anthology, full formula register, integrated Python source, tests and illustrations. The current local suite passes 203 test methods with the optional C/GMP backend built (198 without it; five optional tests skipped). Historical ledger status remains separate from software completion.

| Repository directory | Contents |
|---|---|
| [research/](research/RESEARCH_INDEX.md) | Original Sanskrit, translations, meanings, proofs, examples, cross-text studies, manuscript and commentary reports |
| [docs/](docs/FORMULAS.md) | Complete available formula register, [cycle formulas](docs/LILAVATI_CYCLE_FORMULAS.md), [public implementation register](docs/IMPLEMENTATION_REGISTER.md) |
| [src/](src/) | Executable documented native Python modules, including cycles 01–08 |
| [assets/images/](assets/images/) | Technical illustrations linked from their respective dossiers; [figure index](docs/FIGURE_INDEX.md) |
| [tests/](tests/) | Unified local regression suite |
| [data/](data/) | Inventories, numerical tables, source profiles and validation records |
| [shared/dossiers/](shared/dossiers/README.md) | Preserved baseline, all accessible original worker reports, JSON gate proposals, code and figures |

**Research tracking:** [all 272 Līlāvatī reference slots and linked cycle evidence](research/lilavati/RESEARCH_CYCLE_INDEX.md) · [baseline ledger](research/lilavati/LILAVATI_LEDGER.md) · [retained worker group](shared/dossiers/WORKER_GROUP.md) · [validation and limitations](docs/VALIDATION.md).

The historical body of this README describes earlier releases; their counts are retained as historical metrics. The source dossier and linked reports remain primary research records. No COORD-012 underlying file was available, so the historical ledger has not been silently replaced or promoted.

**Latest research:** [Cycle 17 — segmented generation and recursive primality proofs](research/PRIME_PROOFS.md). Modern classification and certificates remain separate from historical Sanskrit rules. [Validation](docs/VALIDATION.md#cycle-17--segmented-sieve-and-recursive-proofs).

## Documentation

| Document | Contents |
|---|---|
| [In-depth research index](research/RESEARCH_INDEX.md) | Topic chapters, glossary, proofs, native algorithms, worked examples and the original 32 illustrations |
| [Complete Sanskrit verse anthology](research/SANSKRIT_VERSES.md) | **194 root loci/passages (181 verse/group loci and 13 sūtras)**, Devanagari, independent English translation, detailed meaning, selected पदच्छेद, phrase glosses, working अन्वय or procedure, examples, formulas, commentary extracts and variants |
| [Expanded astronomical mathematics](research/ASTRONOMICAL_MATHEMATICS.md) | Eight native domain kernels, worked examples and remaining gates |
| [Complete Sanskrit research dossier](research/SANSKRIT_TRIGONOMETRY.md) | All relevant verses, witness registry, decoding, mathematical derivations, all tables and research boundaries |
| [Manuscript collation supplement](research/collation/MANUSCRIPT_COLLATION.md) | Open Sanskrit witness registry, printed-page checks, manuscript access gaps and numerical variants |
| [Expanded mathematical research scope](research/collation/EXPANDED_RESEARCH_SCOPE.md) | Historical witnesses, spherical geometry, astronomical applications and evidence rules |
| [Formula register](docs/FORMULAS.md) | Consolidated equations for angle, time, geometry, recurrence, interpolation, inverse and declination |
| [Python API](docs/API.md) | Functions, contracts, units, inputs, outputs and integration examples |
| [Changelog](CHANGELOG.md) | Initial public release and pre-release corrections |

## Mathematics-first extension

| Area | Native research and examples |
|---|---|
| Arithmetic and numbers | [अङ्कगणित](research/ARITHMETIC.md) |
| Fractions | [भिन्नगणित](research/FRACTIONS.md) |
| Roots | [वर्गमूल / घनमूल](research/ROOT_EXTRACTION.md) |
| Series | [श्रेढीगणित](research/SERIES.md) |
| Plane geometry | [क्षेत्रगणित](research/PLANE_GEOMETRY.md) |
| Algebra | [बीजगणित](research/ALGEBRA.md) |

[27 new Sanskrit verse/sūtra loci](research/GENERAL_MATHEMATICS.md) · [General mathematics API](docs/GENERAL_MATH_API.md) · [19-domain roadmap](research/MATHEMATICS_ROADMAP.md).

![Rope geometry](assets/images/rope-geometry.svg)

## Advanced mathematics

[45 additional Sanskrit loci](research/ADVANCED_MATHEMATICS.md) · [Advanced API](docs/ADVANCED_MATH_API.md) · [Source registry](data/advanced_source_registry.json).

| Research | Focus |
|---|---|
| [कुट्टक](research/KUTTAKA.md) | Mutual division and quotient ascent |
| [चक्रवाल](research/CHAKRAVALA.md) | Cyclic states for 61 |
| [करणी](research/KARANI.md) | Two-root square construction |
| [अङ्कपाश](research/COMBINATORICS.md) | Digit arrangements |
| [छन्दोगणित](research/PROSODY_MATHEMATICS.md) | One-based pattern enumeration |
| [लीलावती](research/LILAVATI_ADDITIONAL_MATH.md) | Geometric series |
| [गणितसारसङ्ग्रह](research/GANITASARASANGRAHA.md) | Selection counts; provisional GSS witness |

![Cyclic state example](assets/images/chakravala-61.svg)

59 tests passed at the earlier advanced-mathematics milestone; source proofreading, GSS OCR correction and manuscript/early commentary collation remain open. The existing astronomy applications are unchanged.

## Quick start

Python 3.9+; no third-party runtime dependencies. Run from the extracted repo root (installation optional).

```sh
python -m src jya 24 --degrees
python -m src inverse 1397
python -m src declination 90 --degrees
python -m src seconds 3438 --day-seconds 86400
python -m unittest discover -s tests -v
python -m validation.compare
python tools/check_documentation_examples.py
```

Expected first four exact results: 1397 scaled ordinate, 1440 kala, 1440 kala, 13752 seconds. For optional installation use `python -m pip install .` (build tooling may need to be installed). Core computations use Fraction, with Decimal for separate square-root geometry. No modern sine or ephemeris in the production path.

## Core formulas

| Quantity | Formula |
|---|---|
| भगण | 21600 कला |
| नाक्षत्र अहोरात्र | 21600 प्राण |
| त्रिज्या | 3438 ≈ 21600/(2π) |
| Step | 225 कला; 24 steps per quadrant |
| Half-chord / sagitta | J²=V(2R−V); K²+J²=R² |
| Forward ज्या | J[n]+r(J[n+1]−J[n])/225 |
| Inverse | 225n+225(y−J[n])/(J[n+1]−J[n]) |
| Complementary / versed | K(A)=J(5400−A); V(A)=R−K(A) |
| Declination | inverse_jya(1397 J(λ)/3438) |
| Uniform sidereal rotation | 1 प्राण corresponds to 1 कला |
| Time degrees | P/60 |
| Seconds | P × day_seconds / 21600 |

The [full formula register](docs/FORMULAS.md) gives every formula and its textual or derived status. Modern radians, modern sine and other modern concepts are for separate reference or independent validation only; they do not define or interpret the native framework.

![Radius 3438](assets/images/trijya-3438.png)

## Complete ज्या table and numerical ledger

![24 half-chords](assets/images/jya-24-table.png)

| n | कला | Angle | ज्या | AB word | Δ | Δ² loss | कोटिज्या | उत्क्रमज्या | Reference | Error |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0°00′ | 0 | — | — | — | 3438 | 0 | 0.000 | +0.000 |
| 1 | 225 | 3°45′ | 225 | मखि | 225 | — | 3431 | 7 | 224.856 | +0.144 |
| 2 | 450 | 7°30′ | 449 | भखि | 224 | 1 | 3409 | 29 | 448.749 | +0.251 |
| 3 | 675 | 11°15′ | 671 | फखि | 222 | 2 | 3372 | 66 | 670.721 | +0.279 |
| 4 | 900 | 15°00′ | 890 | धखि | 219 | 3 | 3321 | 117 | 889.820 | +0.180 |
| 5 | 1125 | 18°45′ | 1105 | णखि | 215 | 4 | 3256 | 182 | 1105.109 | -0.109 |
| 6 | 1350 | 22°30′ | 1315 | ञखि | 210 | 5 | 3177 | 261 | 1315.666 | -0.666 |
| 7 | 1575 | 26°15′ | 1520 | ङखि | 205 | 5 | 3084 | 354 | 1520.589 | -0.589 |
| 8 | 1800 | 30°00′ | 1719 | हस्झ | 199 | 6 | 2978 | 460 | 1719.000 | +0.000 |
| 9 | 2025 | 33°45′ | 1910 | स्ककि | 191 | 8 | 2859 | 579 | 1910.050 | -0.050 |
| 10 | 2250 | 37°30′ | 2093 | किष्ग | 183 | 8 | 2728 | 710 | 2092.922 | +0.078 |
| 11 | 2475 | 41°15′ | 2267 | श्घकि | 174 | 9 | 2585 | 853 | 2266.831 | +0.169 |
| 12 | 2700 | 45°00′ | 2431 | किघ्व | 164 | 10 | 2431 | 1007 | 2431.033 | -0.033 |
| 13 | 2925 | 48°45′ | 2585 | घ्लकि | 154 | 10 | 2267 | 1171 | 2584.825 | +0.175 |
| 14 | 3150 | 52°30′ | 2728 | किग्र | 143 | 11 | 2093 | 1345 | 2727.549 | +0.451 |
| 15 | 3375 | 56°15′ | 2859 | हक्य | 131 | 12 | 1910 | 1528 | 2858.593 | +0.407 |
| 16 | 3600 | 60°00′ | 2978 | धकि | 119 | 12 | 1719 | 1719 | 2977.395 | +0.605 |
| 17 | 3825 | 63°45′ | 3084 | किच | 106 | 13 | 1520 | 1918 | 3083.448 | +0.552 |
| 18 | 4050 | 67°30′ | 3177 | स्ग | 93 | 13 | 1315 | 2123 | 3176.298 | +0.702 |
| 19 | 4275 | 71°15′ | 3256 | झश | 79 | 14 | 1105 | 2333 | 3255.546 | +0.454 |
| 20 | 4500 | 75°00′ | 3321 | ङ्व | 65 | 14 | 890 | 2548 | 3320.853 | +0.147 |
| 21 | 4725 | 78°45′ | 3372 | क्ल | 51 | 14 | 671 | 2767 | 3371.940 | +0.060 |
| 22 | 4950 | 82°30′ | 3409 | प्त | 37 | 14 | 449 | 2989 | 3408.587 | +0.413 |
| 23 | 5175 | 86°15′ | 3431 | फ | 22 | 15 | 225 | 3213 | 3430.639 | +0.361 |
| 24 | 5400 | 90°00′ | 3438 | छ | 7 | 15 | 0 | 3438 | 3438.000 | +0.000 |

The same ledger is available as [CSV](data/jya_ledger.csv). See [all geometric and recurrence nodes](data/reconstruction.csv), [annotation discrepancies](data/numeric_discrepancies.csv), [witness registry](data/witness_registry.json), and [validation report](data/validation_report.json).

## Time and angular rotation

![Prana and Kala](assets/images/prana-kala.png)

The time conversion uses an explicit day-length model. Swiss, Dṛk and modern mathematics are independent validation only.

## Validation

The local test suite checks both SS and AB profiles across all 5,401 integer positions per quadrant, including inverse, symmetry, versed sine, exact fractions, numerical decoding, input validation, declination and research geometry. Independent modern comparison reproduces maximum node error 0.702167, sampled interpolant error 1.689376 and recurrence endpoint 3375.407295. The recurrence does **not** replace the textual endpoint 3438.

## Repository layout

```text
src/  documented native Python modules and CLI
tests/             native unittest suite
validation/        independent modern numerical comparison
data/              CSV and JSON numerical/source ledgers
docs/              complete formula and API registers
research/          Sanskrit dossier
assets/images/     four original PNGs and 14 reproducible SVGs
tools/             diagram generator and documentation arithmetic checks
.github/workflows/ continuous integration configuration
```

## Evidence and publication status

Original Sanskrit root texts are primary evidence. Sanskrit commentaries composed before 1500 CE are eligible supplementary evidence; those composed after 1600 CE are reference only. The interval 1500–1600 CE (including both boundary years) and uncertain composition dates remain unclassified and are not used to establish rules pending clarification. Composition date, manuscript copy date and publication date are distinct. Modern mathematical expressions, code and comparisons are explicitly labelled as derived, engineering or validation evidence. Alternative witnesses are not silently reconciled. Diagrams are mathematical illustrations, not manuscript facsimiles. Manuscript-level collation, live GitHub rendering and CI execution on GitHub remain unverified. A repository license has not been selected; no new license grant is implied by this package. Respect the terms of third-party electronic texts.

### Expanded commentary collation

See the [chronological registry](research/collation/commentary_chronology.csv), [34-locus coverage](research/collation/passage_coverage.csv), [apparatus variants](research/collation/apparatus_variants.csv) and [expanded collation report](research/collation/MANUSCRIPT_COLLATION.md). The 119 value is corroborated by early Sanskrit commentary; 117 remains an unresolved printed discrepancy. Direct folio collation remains open.

### Further early-commentary audit

See [the latest printed-witness audit](research/collation/PRE1500_PRINTED_WITNESS_AUDIT.md). Selected Sanskrit pages of परमेश्वर’s भटदीपिका were visually verified, including the 119 reading and recurrence. All eight AB loci now have at least partial printed early-commentary evidence. SS early-commentary acquisition and direct folio collation remain outstanding.

### Expanded Siddhanta Ganita research scope

The original 34 trigonometric and time-related loci remain the fixed v1 baseline, not the limit of the research. The expanded program covers गोलगणित, कालगणना, क्रान्ति, अक्षांश, छायागणित, उदयास्त, ग्रहणगणित, ग्रहगणित, यन्त्र and छेद्यक alongside the existing geometry and trigonometry. The 1395 CE चण्डेश्वर and 1402 CE मदनपाल manuscript copies (catalogue dates) are included as priority research witnesses; no direct readings are claimed. See [scope and evidence policy](research/collation/EXPANDED_RESEARCH_SCOPE.md) and [topic inventory](research/collation/expanded_research_inventory.csv). Baseline coverage is unchanged; 18 manuscript records and 25 commentary candidates are registered. Native Python and numerical tables are unchanged.


## Expanded mathematical astronomy milestones

The original trigonometric baseline is preserved. The [consolidated Sanskrit anthology](research/SANSKRIT_VERSES.md) originally contained 102 distinct root-text loci (34 baseline and 68 expanded/contextual) with individual translations, explanations and native formulas or application notes. The [expanded Sanskrit mathematical astronomy supplement](research/ASTRONOMICAL_MATHEMATICS.md) covers eight additional domains with bounded executable kernels in `src/astronomy_math.py`. See [API supplement](docs/ASTRONOMICAL_API.md) and [milestone ledger](data/milestone_status.csv).

Modern terminology, units, formulas and astronomical models are for comparison or independent validation only. Original Sanskrit definitions and procedures govern the native framework. Pre-1500 commentaries are eligible supplementary evidence; later than 1600 are reference only; intervening/uncertain dates remain held.

The [machine-readable verse inventory](data/verse_inventory.csv) and [corpus summary](data/corpus_summary.json) track new electronic quotations separately from the original 34-locus historical collation ledger. The 68 expanded loci include 48 previously quoted and 20 newly retrieved context verses; six incomplete loci have their remaining halves included. The alternative electronic ending for SS 13.23 is explicitly recorded. The four existing mathematical diagrams remain embedded.

The new milestone work does not close the full early-commentary or manuscript-collation gates. The 1957 परमेश्वर edition has been located publicly; its OCR is readable only in fragments, and the scanned images could not be retrieved. No new handwritten folio is claimed.

[Milestone validation report](data/milestone_validation.json).

[Consolidated documentation validation report](data/documentation_validation.json).

## Expanded verse-by-verse research

The [research index](research/RESEARCH_INDEX.md) links the 11 mathematical subject chapters, [terminology](research/SANSKRIT_TERMINOLOGY.md), [proofs](research/MATHEMATICAL_PROOFS.md), [native algorithms](research/NATIVE_ALGORITHMS.md) and [worked examples](research/NUMERICAL_EXAMPLES.md). The original 102-locus baseline has selected technical compound segmentation, word/phrase meanings, working prose or procedural explanations, locus-specific reasoning, evidence notes and figure links. These are draft editorial study aids, not independent manuscript readings or a critical grammatical edition. The original native Python algorithms remain unchanged.

[Advanced mathematics validation report](data/advanced_math_validation.json).

## Further लीलावती study

[Subject survey and 20 new passage groups](research/LILAVATI_STUDY.md) · [API](docs/LILAVATI_API.md) · [exact native chord comparison](data/lilavati_chord_comparison.csv). 18 new functions and 6 reproducible SVGs; 59 tests passed in the local run.

![Direct approximate chord](assets/images/lilavati-chord.svg)

## लीलावती research ledger

[Research and completion ledger](research/lilavati/LILAVATI_LEDGER.md) — 272 numbered reference slots, existing passage-group crosswalk, subject backlog, examples, and evidence-gated milestones. The machine-readable ledger is the source of truth.


## लीलावती — opening-locus ledger update

[Research ledger](research/lilavati/LILAVATI_LEDGER.md) · [Opening 54 loci: Sanskrit, translation and mathematical explanation](research/lilavati/OPENING_LOCUS_AUDIT.md) · [Manuscript and commentary acquisition](research/lilavati/SOURCE_ACQUISITION_AUDIT.md). The new audit includes native arithmetic implementations and a directly viewed manuscript figure at locus 175. No full locus or milestone has been closed; all previous research is retained.


## Cycle 09 — Derived prime-number research

[Full mathematical dossier](research/PRIME_NUMBER_RESEARCH.md) · [Benchmarks](data/prime_research_benchmark.json). All 999,999 inputs verified; 132 integrated tests passed. The prepared prime-product prefix routine recovered a proper divisor for all composites.


## Cycle 10 — Prime-free candidate product tree

[Research dossier and proof](research/PRIME_FACTOR_CONSTRUCTIONS.md) · [Code](src/prime_factor_constructions.py) · [Benchmark](data/prime_constructions_benchmark.json). Latest local suite: 138 tests. Exact bulk factor recovery through 1 crore verified; this is derived mathematics, not a new original Sanskrit rule.


## Cycle 11 — 2–3–5 and square-block products

[Research, proof and benchmarks](research/PRIME_SQUARE_BLOCKS.md) · [Implementation](src/prime_square_screen.py). For x=30k+15, q=x², the product of the eight coprime-to-30 residues of a full interval is `(q−196)(q−64)(q−16)(q−4)`. Exact block tree tested through 1 crore; 143 integrated tests passed. Derived mathematics, no historical gate promotions.


## Cycle 12 — Combined square-block products

[Dossier](research/PRIME_GROUP_PRODUCTS.md) · [Code](src/prime_group_products.py) · [Crore benchmark](data/prime_group_products_10000000.json). 148 integrated tests. Eight-block tree: 9,335,420 proper factors recovered, zero classification errors.


## Cycle 13 — Compact modular group products

[Full proof and benchmarks](research/PRIME_MODULAR_PRODUCTS.md) · [Implementation](src/prime_modular_products.py). The exact streaming method eliminates full product-tree construction for standalone numbers, while the Cycle 12 shared tree remains faster for bulk consecutive queries. 154 integrated tests passed. The original ledger is unchanged.


## Cycle 14 — Shared polynomial evaluation

[Research, proof and measured results](research/PRIME_MULTIPOINT_PRODUCTS.md) · [Implementation](src/prime_multipoint_products.py). For hard standalone numbers, one modular polynomial and a monic remainder tree replace separate products at each centre. The adaptive wrapper retains square, small-divisor and streaming screens. The exact million-range checks passed; nine standalone inputs tested, including a prime near 10^16. 162 integrated tests passed. Cached Cycle 12 remains the bulk default. Derived computational extension; no historical gate promotion.


## Cycle 16 — Prime identification first

[Modern classification profile and benchmarks](research/PRIME_CLASSIFICATION.md) · [Implementation](src/prime_classification.py). Exact bounded Miller–Rabin below 3317044064679887385961981, exact range sieve, Pocklington certificates and Mersenne-specific Lucas–Lehmer. Older Sanskrit-derived factorization profiles preserved. Unresolved general large inputs are explicitly inconclusive. 177 tests passed.


## Cycle 19 — Optional compiled prime profiles

[Modern inventory and fair C/GMP comparison](research/PRIME_NATIVE_GMP_COMPARISON.md) · [Build and usage](native/README.md). `native/derived/` preserves Cycle 14 shared polynomial classification; `native/modern/` contains bounded Miller–Rabin. No automatic dependency or fallback. With the optional compiled backend built, 189 tests pass. The C derived profile is bounded to unsigned 64-bit; modern MR uses the published larger bound.


**Cycle 20:** [Two-sided order certificates](research/PRIME_DUAL_CERTIFICATES.md) combine certified factors of N−1 and N+1; 6/18 archived candidates proven versus 4/18 before. Optional modern/derived proof route, not a replacement for bounded C/GMP MR.


[Cycle 21 — norm-one trace and equal-budget proof research](research/PRIME_TRACE_CERTIFICATES.md).

[Cycle 22 — Restricted modern elliptic-curve certificates](research/PRIME_ELLIPTIC_CERTIFICATES.md): 17/18 archived candidates certified, including all six 80-digit samples.


**Cycle 23:** [expanded CM primality proof search, projective GMP and independent certificate audit](research/PRIME_EXPANDED_ELLIPTIC.md). All 18 archived candidates proved; 215 tests passed with optional C backend.


## Separate Siddhanta Cakra series

[SC-01–SC-10 consolidated chart research](shared/dossiers/siddhanta-cakra/README.md) · [Master ledger](shared/dossiers/siddhanta-cakra/MASTER_LEDGER.md). This is an independent numbered research series on top of unchanged SG-23, not SG-24.

## Siddhanta Cakra SC-11 — hybrid proof search

[SC-11 research dossier](shared/dossiers/siddhanta-cakra/cycle-11/README.md) · [SC master ledger](shared/dossiers/siddhanta-cakra/MASTER_LEDGER.md). Separate from SG-23. Mixed modern proof types, chart-directed search, optional C/GMP search accelerator, 233 unit tests. No claim of beating production ECPP.


## Siddhanta Cakra SC-12

[All-options chart audit](shared/dossiers/siddhanta-cakra/cycle-12/README.md): all compatible SC01–11 operations exercised in actual search, ablated individually, 238 local tests passed with GMP. SC11 remains the default.

## Siddhanta Cakra SC-13

[Rotational fused chart research](shared/dossiers/siddhanta-cakra/cycle-13/README.md): 246 tests passed. Compact active-support and square-class sharing reduce SC12 chart cost; lazy ranking and ring experiments remain optional. SG-23 and earlier SC code preserved. SC11 remains the preferred complete-proof default.

## Siddhanta Cakra SC-14

[Dynamic chart dossier](shared/dossiers/siddhanta-cakra/cycle-14/README.md). Canonical root orientation, hit-driven support, paired neighbor preparation and incremental feedback. 250 tests passed. Earlier source preserved; production comparison unresolved.

## Siddhanta Cakra SC-15

[Transformational chart dossier](shared/dossiers/siddhanta-cakra/cycle-15/README.md). Signed square-class roots shared across norm equations and class-polynomial constructions, diagonal basis and transposed neighbor preparation. 256 tests passed; unchanged prior proof verifier and SG modules.

## Siddhanta Cakra SC-16

[सम्बन्धचक्र — Relationship propagation](shared/dossiers/siddhanta-cakra/cycle-16/README.md): 42 discriminants grouped in 27 norm families; 260 tests passed. Experimental profile; SC11 default unchanged.

## SC-17 — प्रतिचक्र

[Reverse mathematical chart](shared/dossiers/siddhanta-cakra/cycle-17/README.md) — exact child-to-order interval and family intersection; optional search, no reliable end-to-end speed gain.

## SC-18 — सन्धिचक्र: direct prime determination

[Direct determination dossier](shared/dossiers/siddhanta-cakra/cycle-18/README.md). Separate fast classification API: exact divisor-coverage results or candidate/composite classifications, no recursive certificate construction. Adaptive signed quadratic directions and compact rotated residue support. Validation only after timed determination. Prior proof API unchanged.

## SC-19 — महाचक्र

[Direct determination by combined rotational charts](shared/dossiers/siddhanta-cakra/cycle-19/README.md). New optional `Maha` API (split_wheel default); no proof construction. 277 tests passed.

## SC-20 — सूक्ष्मचक्र

[Micro-level rotational chart](shared/dossiers/siddhanta-cakra/cycle-20/README.md). `Micro` accepts native uint64 buffers without decimal encoding; eight chart layouts, residue-character feedback, selected-layout construction. Exact through B², candidate beyond; `Maha` unchanged for arbitrary precision.

## SC-21 — गतिचक्र

[Adaptive direction chart](shared/dossiers/siddhanta-cakra/cycle-21/README.md). Optional `Gati` API: expanded compact exclusion, equivalent power/trace order, live workload feedback. No recursive certificates or new modern primality algorithm. Exact through configured B², candidate above. Earlier APIs remain intact.

## SC-22 — त्रिकालचक्र

[Successive-state direct determination](shared/dossiers/siddhanta-cakra/cycle-22/README.md). Optional `Trikala` API: signed half-power and exact predecessor exclusion, conditional state expansion, live feedback and shared arithmetic controls. Existing SC21 default unchanged; candidate beyond B².

## SC-23 — लयचक्र

[Rhythmic state chart](shared/dossiers/siddhanta-cakra/cycle-23/README.md). Optional `Laya` API; leading-index state reuse, triple and quintuple trace transformations. 296 tests; no consistent complete-query gain over SC22.

## SC-24 — समन्वयचक्र

[Synchronized rhythm chart](shared/dossiers/siddhanta-cakra/cycle-24/README.md). Optional `Samanvaya` API, complementary index schedule and sevenfold trace terminal condition. Earlier APIs retained.

## SC-25 — एकीकृतचक्र

[Unified direct determination](shared/dossiers/siddhanta-cakra/cycle-25/README.md). Optional `Ekikrta` API: fused/split exclusion-direction schedules, exact bounded bitmap, and existing Montgomery trace profiles. Prior defaults retained.

## SC-26 — बहुचक्र

[Simultaneous direct determination](shared/dossiers/siddhanta-cakra/cycle-26/README.md). Optional `Bahu` API: shared progression exclusion, group-wide common divisor checks and exact-key status reuse. Prior defaults retained.

## SC-27 — संक्षेपचक्र

[Minimum-operation determination](shared/dossiers/siddhanta-cakra/cycle-27/README.md). Optional `Samksepa` API, exact leading-state compression and direct modular reduction; earlier defaults unchanged.

## SC-28 — मूलचक्र

[Fundamental determination](shared/dossiers/siddhanta-cakra/cycle-28/README.md). Optional `Mula` API: exact order shortcuts for special inputs and algebraic fusion on selected residue positions. Audit-only profiles intentionally weaken screening; earlier defaults unchanged.

## SC-29 — व्यापकचक्र

[Generalized order intersection](shared/dossiers/siddhanta-cakra/cycle-29/README.md). Optional `Vyapaka` API; extends SC28 exact order bounds using verified smooth parts of both directions, CRT exclusion and shared witness states. General speed gain not established. Previous defaults unchanged.

## SC-30 — अभेदचक्र

[Invariant-state determination](shared/dossiers/siddhanta-cakra/cycle-30/README.md). Optional Abheda profiles extract known order support, intersect inverse-free, optionally test at most four positions or prepare missing witnesses. Modern comparison controls separate; earlier defaults retained.

## SC-31 — सममितिचक्र

[Complementary-factor symmetry](shared/dossiers/siddhanta-cakra/cycle-31/README.md). Optional `Sammiti` profiles combine verified order supports and paired-factor exclusion. Earlier APIs unchanged.

## SC-32 — पूर्णसंयुक्तचक्र

[Combined direct determination](shared/dossiers/siddhanta-cakra/cycle-32/README.md). Optional Purna API prunes resolved order factors and shares distinct-prime witnesses; earlier APIs retained.

## SC-32-R — Arbitrary Nth-prime determination

[Rank experiment](shared/dossiers/siddhanta-cakra/cycle-32/rank/README.md): exact quotient-compressed exclusion and rank inversion. Separate `Rank` API; existing `Purna` unchanged.

## SC-32-R2 — Optimized rank determination

[Odd quotient closure and local rank correction](shared/dossiers/siddhanta-cakra/cycle-32/rank2/README.md). Optional `Rank2` API, independent arbitrary Nth prime; earlier Rank and Purna preserved.

## SC-32-R2-V1 — पूर्णसंयुक्तचक्र

[Wheel-compatible exact rank compression](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v1/README.md). Optional `Rank2V1` API; preserves previous rank engines and SC32 direct determination.

## SC-32-R2-V2 — पूर्णसंयुक्तचक्र

[Invariant coordinate reuse](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v2/README.md). Optional `Rank2V2` compact map and local-cost profiles; previous defaults unchanged.

## SC-32-R2-V3 — पूर्णसंयुक्तचक्र

[Grouped high corrections and exact low-row reuse](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v3/README.md). Optional Rank2V3 API; earlier defaults unchanged.

## SC-32-R2-V4 — पूर्णसंयुक्तचक्र

[High-chart rank anchors](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v4/README.md). Optional `Rank2V4` API; previous defaults unchanged.

## SC-32-R2-V5 — पूर्णसंयुक्तचक्र

[Single-chart exact rank determination](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v5/README.md). Optional chart-calibrated scheduling; earlier defaults unchanged.

## SC-32-R2-V6 — पूर्णसंयुक्तचक्र

[Live-column retirement and exact word arithmetic](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v6/README.md). Optional `Rank2V6` API, extended wheel choices, exact reciprocal and modular word profiles; earlier defaults retained.

## SC-32-R2-V7

[Late-row contraction](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v7/README.md). Optional `Rank2V7` API; sparse exact late-row sums, word-sized reciprocal arithmetic, prior defaults unchanged.

## SC-32-R2-V8

[Compact folded early-row wheels](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v8/README.md). Optional `Rank2V8` API with immutable wheel masks, early-row consolidation through 19 and unchanged exact rank recurrence.

## SC-32-R2-V9

[Virtual multi-row contraction](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v9/README.md). Optional `Rank2V9` API, virtual rows, bounded prefix window and measured-cost selectors; default is conservative one-row window. Earlier APIs unchanged.

## SC-32-R2-V10

[Shared exclusion relationships](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v10/README.md). Optional Rank2V10 API, paired high rows and shared complementary quotient calculations. V9 preserved.

## SC-32-R2-V11

[Small-rank latency and dense correction streams](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v11/README.md). Stack-only exact chart for ranks through 100000; larger ranks retain V10 by default.

## SC-32-R2-V12

[Primary-only chart and modern comparisons](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v12/README.md). Optional experimental engine; V11 remains stable. Actual primecount/primesieve harness included, not executed successfully due to missing dependencies.

## SC-32-R2-V13

[Symmetric late-row contraction](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v13/README.md). Exact arbitrary Nth-prime counting; V11 retained for small ranks.

## SC-32-R2-V14

`Rank2V14.nth(n, strategy="stable")` uses fixed small symmetry through N=100,000 and V13 above; auto and sparse/quotient_cache/vector/group2 experimental. See `shared/dossiers/siddhanta-cakra/cycle-32/rank2-v14/README.md`. No domain expansion.


## SC-32-R2-V15

Reverse dependency high-state closure; four experimental profiles. `Rank2V15.nth` defaults to V14 stable. See [V15 dossier](shared/dossiers/siddhanta-cakra/cycle-32/rank2-v15/README.md).
