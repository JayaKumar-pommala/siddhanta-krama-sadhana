# Siddhanta Ganita — सिद्धान्त गणित

**v1 · 1.0.0** | Sanskrit-source-based native mathematics.

This repository reconstructs Sanskrit mathematical principles, operations, geometry, algorithms and reasoning across multiple original texts. The foundational 3438-radius ज्या system, time mathematics and astronomical kernels remain intact as mathematical applications. The new general mathematics modules are based on आर्यभटीयम्, ब्राह्मस्फुटसिद्धान्तः and the बौधायन and आपस्तम्ब शुल्बसूत्र traditions. The [mathematics-first roadmap](research/MATHEMATICS_ROADMAP.md) supersedes the astronomy-first priority order.

![Bow geometry](assets/images/dhanus-jya-shara.png)

## Documentation

| Document | Contents |
|---|---|
| [In-depth research index](research/RESEARCH_INDEX.md) | Topic chapters, glossary, proofs, native algorithms, worked examples and all 32 illustrations |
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

59 tests pass in the latest local run; source proofreading, GSS OCR correction and manuscript/early commentary collation remain open. The existing astronomy applications are unchanged.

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
