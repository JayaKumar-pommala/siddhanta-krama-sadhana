# Siddhanta Ganita v1 — Research index

[Repository README](../README.md) · [Consolidated verse corpus](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

The expanded research set is organized by source in the anthology and by mathematical subject in the companion chapters. Every existing root verse is retained; 102/102 have verse-specific study notes. The lexical segmentation is selected rather than an independently proofread full पदच्छेद; the अन्वय is a working arrangement or a procedural/numerical explanation where prose would be artificial. No new commentary or handwritten folio is claimed. The source-first and commentary-date policies remain frozen.

## Reading order

| File | Scope | Primary verse count |
|---|---|---:|
| [SANSKRIT_VERSES.md](SANSKRIT_VERSES.md) | 102 original verses: Sanskrit, English translations, meanings, selected segmentation, phrase glosses, working prose/procedure, reasoning and witness status | — |
| [SANSKRIT_TERMINOLOGY.md](SANSKRIT_TERMINOLOGY.md) | Native technical glossary and verse links | — |
| [MATHEMATICAL_PROOFS.md](MATHEMATICAL_PROOFS.md) | 13 reasoning sections and geometric derivations | — |
| [NATIVE_ALGORITHMS.md](NATIVE_ALGORITHMS.md) | Ten native algorithm families, inputs, outputs, boundaries and source links | — |
| [NUMERICAL_EXAMPLES.md](NUMERICAL_EXAMPLES.md) | 11 groups of worked examples and executable 45-case check | — |
| [TRIGONOMETRY.md](TRIGONOMETRY.md) | Full native table, interpolation, quadrant rules and numerical encodings | 20 |
| [CIRCULAR_GEOMETRY.md](CIRCULAR_GEOMETRY.md) | Chord, circle, half-arc construction and complementary sagittas | 4 |
| [TIME_MATHEMATICS.md](TIME_MATHEMATICS.md) | Angular/time units, stellar correspondence and cycle month/day counts | 11 |
| [SPHERICAL_MATHEMATICS.md](SPHERICAL_MATHEMATICS.md) | Declination, day circle and day/night procedures | 9 |
| [SHADOW_MATHEMATICS.md](SHADOW_MATHEMATICS.md) | Gnomon, shadow, noon construction | 4 |
| [LATITUDE_CALCULATIONS.md](LATITUDE_CALCULATIONS.md) | Equinoctial latitude and complementary ordinate | 3 |
| [RISING_AND_SETTING.md](RISING_AND_SETTING.md) | Rising periods, lagna traversal, visibility branches | 11 |
| [PLANETARY_MATHEMATICS.md](PLANETARY_MATHEMATICS.md) | Mean revolution profiles and correction magnitude | 12 |
| [ECLIPSE_MATHEMATICS.md](ECLIPSE_MATHEMATICS.md) | Linear obscuration, contact roots and अवनति alternatives | 8 |
| [ASTRONOMICAL_INSTRUMENTS.md](ASTRONOMICAL_INSTRUMENTS.md) | Sphere/ring inventory and water-vessel calibration | 14 |
| [GEOMETRICAL_PROJECTIONS.md](GEOMETRICAL_PROJECTIONS.md) | Reference circles and मत्स्य construction | 6 |
| [SANSKRIT_TRIGONOMETRY.md](SANSKRIT_TRIGONOMETRY.md) | Prior detailed foundational research dossier and witness registry | — |
| [ASTRONOMICAL_MATHEMATICS.md](ASTRONOMICAL_MATHEMATICS.md) | Prior expanded source supplement and milestone map | — |
| [collation/MANUSCRIPT_COLLATION.md](collation/MANUSCRIPT_COLLATION.md) | Historical evidence and unresolved witness acquisition | — |

The 11 topic chapters assign one primary topic to each of the 102 loci; overlapping uses are cross-referenced. Declination is included within spherical mathematics. The four cross-cutting companion registers do not create additional root verses.

## Figure directory

| Image | Explanation | Main document |
|---|---|---|
| [dhanus-jya-shara.png](../assets/images/dhanus-jya-shara.png) | Bow and half-chord | [CIRCULAR_GEOMETRY.md](CIRCULAR_GEOMETRY.md) |
| [trijya-3438.png](../assets/images/trijya-3438.png) | Radius | [CIRCULAR_GEOMETRY.md](CIRCULAR_GEOMETRY.md) |
| [jya-24-table.png](../assets/images/jya-24-table.png) | 24 table nodes | [TRIGONOMETRY.md](TRIGONOMETRY.md) |
| [prana-kala.png](../assets/images/prana-kala.png) | Time/angle correspondence | [TIME_MATHEMATICS.md](TIME_MATHEMATICS.md) |
| [sagitta-proof.svg](../assets/images/sagitta-proof.svg) | Two sagittas | [CIRCULAR_GEOMETRY.md](CIRCULAR_GEOMETRY.md) |
| [jya-interpolation.svg](../assets/images/jya-interpolation.svg) | Interpolation | [TRIGONOMETRY.md](TRIGONOMETRY.md) |
| [day-circle.svg](../assets/images/day-circle.svg) | Day circle | [SPHERICAL_MATHEMATICS.md](SPHERICAL_MATHEMATICS.md) |
| [shadow-latitude.svg](../assets/images/shadow-latitude.svg) | Gnomon and shadow | [SHADOW_MATHEMATICS.md](SHADOW_MATHEMATICS.md) |
| [local-rising-periods.svg](../assets/images/local-rising-periods.svg) | Local rising periods | [RISING_AND_SETTING.md](RISING_AND_SETTING.md) |
| [eclipse-contacts.svg](../assets/images/eclipse-contacts.svg) | Eclipse contact geometry | [ECLIPSE_MATHEMATICS.md](ECLIPSE_MATHEMATICS.md) |
| [planetary-stages.svg](../assets/images/planetary-stages.svg) | Planetary procedure map | [PLANETARY_MATHEMATICS.md](PLANETARY_MATHEMATICS.md) |
| [projection-circles.svg](../assets/images/projection-circles.svg) | Reference circles | [GEOMETRICAL_PROJECTIONS.md](GEOMETRICAL_PROJECTIONS.md) |
| [matsya-construction.svg](../assets/images/matsya-construction.svg) | Three-point circle | [GEOMETRICAL_PROJECTIONS.md](GEOMETRICAL_PROJECTIONS.md) |
| [sphere-rings.svg](../assets/images/sphere-rings.svg) | Sphere instrument | [ASTRONOMICAL_INSTRUMENTS.md](ASTRONOMICAL_INSTRUMENTS.md) |
| [water-clock.svg](../assets/images/water-clock.svg) | Water-vessel timing | [ASTRONOMICAL_INSTRUMENTS.md](ASTRONOMICAL_INSTRUMENTS.md) |

The 11 SVGs are generated by [build_research_diagrams.py](../tools/build_research_diagrams.py); four original technical PNGs are retained. All diagrams are original explanatory illustrations, not manuscript photographs. Their mathematical quantities are source-led or explicitly illustrative, with no diagram used as a historical witness. The ring and water-vessel drawings are schematic, not completed physical design specifications.

## Verification and open work

- [Verse inventory](../data/verse_inventory.csv) records the source and new editorial layer per locus.
- [Milestone ledger](../data/milestone_status.csv) separates tested kernels and full-domain work.
- [Documentation example checks](../data/research_example_checks.json) record 45 checked arithmetic cases.
- [Source and commentary ledgers](collation/MANUSCRIPT_COLLATION.md) retain actual historical coverage.
- Sanskrit proofreading, full commentary collation, direct handwritten folio transcription, and full astronomical implementations remain open. The new SS 2.24 lexical decoding question is explicitly documented; no canonical table change is made.
