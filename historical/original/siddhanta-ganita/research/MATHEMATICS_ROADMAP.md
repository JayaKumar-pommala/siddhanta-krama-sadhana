# Siddhanta Ganita — mathematics-first research roadmap

## Frozen objective

Research, reconstruct, document and implement mathematical definitions, operations, constructions, reasoning and numerical algorithms from original Sanskrit literature, organized by mathematical subject rather than by a single treatise. Astronomy is an application of mathematics; completing an astronomical prediction engine is not a core project acceptance criterion. Preserve all previous source quotations, source profiles, algorithms and images. Existing astronomical kernels remain available under `src/astronomy_math.py`, without driving the roadmap or forcing changes to unrelated mathematics.

Original Sanskrit root texts are primary evidence. Sanskrit commentary composed before 1500 CE is eligible supplementary evidence; 1500–1600 CE and uncertain dates remain on hold; after 1600 CE reference only. Composition date is distinct from copy, edition and publication dates. Modern terminology, mathematics and astronomical models are only reference, comparison or independent validation. Source operations are implemented as arithmetic; any additional algorithmic choice is explicitly labelled derived or engineering. Distinct witnesses are not harmonized silently. No new handwritten manuscript collation is claimed here.

## Mathematical milestones (authoritative current project roadmap)

| ID | Domain | Current standing | Next specific research gate |
|---|---|---|---|
| M01 | संख्या | Decimal place rule and existing alphabetic numeral kernel implemented | Compare named places and word numerals across sources; complete evidence registry |
| M02 | अङ्कगणित | Selected arithmetic kernels plus additional Lilavati procedures | Broaden GSS exact readings and arithmetic operations |
| M03 | भिन्नगणित | Selected BSS common-denominator, product, quotient rules implemented | Mixed numbers, cancellation, compound fractions, fraction roots across sources |
| M04 | वर्गमूल / घनमूल | AB digit extraction implemented; nonperfect powers retain remainder | Additional early commentary and alternate algorithms, decimal/fraction extensions |
| M05 | क्षेत्रगणित | Rope and plane geometry plus full chord and inverse diameter | Further area transformations and quadrilateral rules |
| M06 | घनगणित | Globe measures and brick count implemented | Independent solid geometry and alternate textual rules |
| M07 | वृत्तगणित | Native circle baseline and two Lilavati ratio profiles | Collate circle constructions and preserve ratio variants |
| M08 | ज्यागणित | Prior baseline implemented | Cross-source tables and separate algorithms; no forced agreement |
| M09 | बीजगणित | Prior algebra plus restricted exact करणी operations | General equations, multi-root procedures, eligible commentary |
| M10 | कुट्टक | Lilavati quotient ladder and feasibility kernel implemented | AB/BSS independent algorithms and source example collation |
| M11 | चक्रवाल | Bijaganita cyclic kernel and bhavana implemented | Textual ±2/±4 shortcuts; additional examples and independent witness collation |
| M12 | श्रेढीगणित | Arithmetic and geometric series, inverse progression implemented | Additional independent source procedures and examples |
| M13 | क्रमचय | Distinct/repeated arrangements and restricted digit-sum counts implemented | GSS scan verification; broader choice and arrangement rules |
| M14 | छन्दोगणित | Prastara, rank, recovery, counts and span implemented | Halayudha eligible commentary verification, full matra procedures |
| M15 | Approximation/interpolation | Prior ज्या interpolation and new rational doubled-square approximation | खण्डखाद्यक, other independent algorithms and their precision policies |
| M16 | गोलगणित | Prior selected kernels preserved | General spherical geometry first, astronomy-specific routines as applications |
| M17 | कालगणना | Prior native time kernels preserved | Cross-source numerical cycle systems, only where mathematical |
| M18 | उपपत्ति | Prior reasoning plus cycle invariants and counting cross-checks | Separate source-stated proof from derived reasoning |
| M19 | Manuscript and commentary | Prior collation retained; five additional root-source traditions registered | GSS OCR scan, Sanskrit proofreading, early commentary and handwritten folios |

All 19 remain research workstreams; the word implemented means the named bounded kernel, not completion of an entire historical mathematical domain.

## Source acquisition matrix

| Source | Status / initial mathematical target |
|---|---|
| आर्यभटीयम् | Existing trigonometry; new selected गणितपाद loci for decimal places, roots, series, proportional and factor problems |
| ब्राह्मस्फुटसिद्धान्तः | New selected 12.2–4, 12.21, 18.30–36, 18.43: fractions, area, धन–ऋण–ख, equation rules |
| बौधायनशुल्बसूत्रम् | New selected 0.9, 0.12, 1.1, 1.12 (online numbering); cord geometry |
| आपस्तम्बशुल्बसूत्रम् | New 1.6 comparison witness, further geometry pending |
| सूर्यसिद्धान्तः | Existing corpus and applications retained; not a chapter-completion target |
| गणितसारसङ्ग्रहः | Sanskrit edition located; OCR corrupted in inspected sections, exact readings need image check; [Sanskrit access](https://sa.wikisource.org/wiki/गणितसारसङ्ग्रहः) |
| लीलावती | 18 selected loci collected; kernels implemented; [Sanskrit access](https://sa.wikisource.org/wiki/लीलावती) |
| बीजगणितम् | Seven selected grouped loci; करणी and चक्रवाल implemented |
| खण्डखाद्यकम् | Acquisition and study pending; interpolation |
| कात्यायन / मानव शुल्बसूत्र | Acquisition and study pending; independent constructions |
| वेदाङ्गज्योतिषम् | Acquisition and study pending; time-cycle number methods |
| सिद्धान्तशिरोमणिः, गणितकौमुदी, तन्त्रसंग्रहः | Acquisition and study pending; geometry, series, algorithms and reasoning |
| छन्दःशास्त्रम् | Eight sūtras collected; nine वृत्तरत्नाकर verses provide procedural detail |
| युक्तिभाषा | Malayalam, not primary Sanskrit evidence; hold for explicit language/chronology decision |

## First implementation batch

[New Sanskrit verse/sūtra corpus](GENERAL_MATHEMATICS.md) · [Arithmetic](ARITHMETIC.md) · [Fractions](FRACTIONS.md) · [Root extraction](ROOT_EXTRACTION.md) · [Series](SERIES.md) · [Plane geometry](PLANE_GEOMETRY.md) · [Algebra](ALGEBRA.md) · [API and contract](../docs/GENERAL_MATH_API.md).

## Advanced implementation batch

[Source passages and seven subject chapters](ADVANCED_MATHEMATICS.md) · [API](../docs/ADVANCED_MATH_API.md). All 45 new loci have working translations or explicitly provisional OCR renderings, not critical editions.

## Acceptance gates

1. Exact source identity and independent witness readings; never infer text from catalogue metadata.
2. Original Sanskrit, working translation, lexical and procedural notes, uncertainty ledger.
3. Extracted operation, domain, assumptions and separate mathematical derivation; reproduce native examples where present.
4. Documented implementation with explicit representation and rounding choices; test invariants, edge conditions and example arithmetic.
5. Separate early commentary and handwritten manuscript verification; do not count a passing computational test as historical completion.

## Application layer

[Existing astronomical mathematics](ASTRONOMICAL_MATHEMATICS.md) and its [API](../docs/ASTRONOMICAL_API.md) are preserved. The old `data/milestone_status.csv` is the astronomical kernel ledger, not the project-level priority list. The new mathematics roadmap governs future work. No planetary or eclipse engine development was undertaken in this pass.

## Further लीलावती research batch

[20 additional passage groups and the full subject survey](LILAVATI_STUDY.md). Expanded M02, M03, M05, M06, M08, M09, M12, M15 and M18. All are selected kernels, not complete disciplines; manuscript verification is unchanged. Direct approximate chord retained as a separate profile. Priority next: remaining लीलावती section rules (especially exchange, मिश्र, वर्गकर्म, polygon constants, inverse arc), then independent गणितसारसङ्ग्रह and गणितकौमुदी source work.

## लीलावती workstream ledger

[Research and completion ledger](lilavati/LILAVATI_LEDGER.md) — 272 numbered reference slots, existing passage-group crosswalk, subject backlog, examples, and evidence-gated milestones. The machine-readable ledger is the source of truth.


## Cycle 08 research

[Līlāvatī cycle 08: five new functions; manuscript and linguistic milestones still open](lilavati/LILAVATI_CYCLE_08.md).


## Cycle 09 — Derived संख्या–गुणकार research

[Full benchmark and exact proofs](PRIME_NUMBER_RESEARCH.md). Bounded experiment complete; standalone/large-range scaling and historical evidence remain open.
