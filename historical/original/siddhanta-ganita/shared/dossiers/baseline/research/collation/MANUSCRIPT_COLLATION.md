# सिद्धान्त गणित — पाण्डुलिपि-पाठसमीक्षा

**Expanded collation supplement for v1 | 2026-11-26 | OPEN, not a completed critical edition**

## Scope and evidence policy

The v1 dossier cites 34 verse loci: SS 1.10–13, 1.28, 2.14–33 and 9.5 (26); AB Gītikāpāda 2, 6, 12 and Gaṇitapāda 9–12, 17 (8). Verse numbers follow v1, and must be mapped by incipit across recensions. See [passage coverage](passage_coverage.csv). This supplement is restricted to Sanskrit root text, traditional Sanskrit commentary, and bibliographic provenance. No Western translation or interpretive scholarship is used as textual authority. Catalogue metadata from any holding institution identifies an object only.

Chronological source policy: Original Sanskrit root texts are primary evidence. Sanskrit commentaries composed before 1500 CE are eligible supplementary evidence; those composed after 1600 CE are reference only. The interval 1500–1600 CE (including both boundary years) and uncertain composition dates remain unclassified and are not used to establish rules pending clarification. Composition date, manuscript copy date and publication date are distinct.

Evidence grades: `FOLIO` = direct manuscript image read with shelfmark, folio side and line; `APPARATUS` = reading reported by an editor from named manuscripts; `PRINT` = inspected image of printed Sanskrit root/commentary; `ETEXT` = transcription only; `CATALOGUE` = metadata only. These are not interchangeable. No direct target folio was successfully read in this pass. No claim of exhaustive collation is made. The initial pass covered five AB loci. Expanded pass adds partial printed checks for AB 1.2 and 2.9, completes the second/first-half root comparison for 2.17, and adds a Bhāskara electronic commentary check at 2.12. All eight AB loci now have at least partial early commentary coverage across witnesses; the 26 SS loci do not. No SS target verse was directly checked against a manuscript. Numeric annotations must be separated from root readings and commentary.

## 1. New Sanskrit witness: सूर्यदेव यज्वा — भटप्रकाशिका

[1976 INSA critical edition, K. V. Sarma, Part III](https://www.ebharatisampat.in/pdfs/ebharati-pdf-1644218746AryabhatiyaofAryabhata-Commentary-SuryadevYajan-KVSharma-Vol-3.pdf). Printed pages 21, 30, 31, 47, 56 visually inspected. PDF zero-based indices 73, 82, 83, 99, 108 respectively. The manuscript descriptions and relationships are in the introduction pp. xvii–xxv. The five physical witnesses are A–E, all Malayalam-script palm-leaf manuscripts held in Trivandrum. They are separate copies, not five independent textual families; the editor groups A/B/C and D/E and proposes common ancestry. See [registry](manuscript_registry.csv) for shelfmarks. Their individual folios have not been independently inspected. The edition may normalize or omit minor defects. The commentary and root apparatus are distinct layers.

### 1.1 प्राण and कला — AB 1.6

Printed p. 21 explicitly quotes **प्राणेनैति कलां भम्** and explains the motion of the ज्योतिश्चक्र in the duration of one breath. It also gives the full circle count in कला. This is a traditional Sanskrit explanation of the time–angle mapping, not a modern reconstruction. The rest of the root verse was not verified in this printed-image pass.

### 1.2 Radius derivation — AB 2.10

Printed p. 47, commentary below the circumference/diameter diagram, explicitly applies proportional arithmetic to circumference 21600 and gives radius 3438. The diagram prints circumference 62832 and diameter 20000. The commentary identifies the half-diameter as **वस्वग्निवेदराम** (3438). This supplies positive traditional evidence of the derivation previously labelled only DERIVED in v1. Do not attribute the full derivation to the root verse alone.

$$D=21600\times20000/62832,\qquad R=D/2\approx3437.738731856\approx3438.$$

### 1.3 Geometrical construction — AB 2.11, 2.17

Printed p. 47 reads the continuous sandhi **त्रिभुजाच्चतुर्भुजाच्चैव**, compatible with the v1 separated wording. No numerical change. Printed p. 56 contains the second half of 2.17, the product of the two sagittas equalling the half-chord squared. The first half is not verified on that page. Therefore the geometric equation remains supported, but the entire verse has not been collated in this pass.

### 1.4 Critical new discrepancy — AB 1.12

Printed p. 30 has the encoded root verse plus footnotes labelled मूलम्. Printed p. 31 provides the decimal differences in the Sanskrit commentary. Compare the two layers independently: p. 31 prints **117** as entry 16, while v1 decodes **धकि = 119**. The printed root p. 30 reads धाहा (119 when long आ uses the same place value as अ); the apparatus reports B/D धहा (also 119). This is a separate encoding, not a replacement for v1 धकि. See expanded findings below. The root apparatus also reports D किच and E किचा in place of स्त at entry 17. The latter three are numerically equivalent (106) under the usual inherent/long-a unit multiplier; the v1 decoder supports किच, not the long-a form. Other apparatus readings require a second review before diplomatic transcription.

The decimal sequence on p. 31 was transcribed as:

`225, 224, 222, 219, 215, 210, 205, 199, 191, 183, 174, 164, 154, 143, 131, 117, 106, 93, 79, 65, 51, 37, 22, 7`

The arithmetic was checked independently using the packaged AB decoder. The original v1 sequence totals 3438; the new printed decimal sequence totals 3436. All entries except 16 match. The error starts at cumulative entry 16 (60°) and persists as −2 through the endpoint. **This is a printed commentary/decimal discrepancy; it is not yet demonstrated to be a manuscript variant or a scribal error.** The remaining question is whether the printed 117 arose in a manuscript, edition, or typesetting. A table that sums to 3436 must not be installed as the 3438 production profile. See [all 24 rows](ab_suryadeva_decimal_comparison.csv).

| Quantity | v1 | Printed सूर्यदेव decimal list |
|---|---:|---:|
| Difference 16 | 119 | 117 |
| Cumulative at 60° | 2978 | 2976 |
| Endpoint | 3438 | 3436 |

## 2. सूर्यसिद्धान्त manuscript acquisition

Three digitized Royal Asiatic Society items were located, of which Whish 60 and Whish 12 include 14-chapter root text and Whish 139 is the 13-chapter परमेश्वर commentary. The first two use Grantha; the third uses Malayalam. Their catalogue and archive links are in the registry. Whish 60 PDF redirected to an inaccessible mirror; Whish 139 archive request timed out. No manuscript reading is inferred from catalogue incipits. The holders restrict image republication: link rather than copy the scans. Nepalese witnesses identified by NAK accession and reel are further priorities. The 1395-dated चण्डेश्वर manuscript in Mumbai is valuable historically but covers chapters XI–XIII, not our original 34 baseline loci; it is included in the expanded research scope, not counted as support for chapter II. Nepalese EAP fragments and incomplete commentary have unknown target coverage.

A priority printed comparator is the Sanskrit सूर्यसिद्धान्त with परमेश्वर commentary, K. S. Shukla, Lucknow University, 1957; [catalogue](https://rmrl.in/ta/onlinecat/73650/the-surya-siddhanta-with-the-commentary-of-paramesvara). Its pages were not obtained in this pass. Preserve any 13-chapter ordering and its own numbering. Do not force its verses to coincide with the 14-chapter witness.

## 3. Remaining collation procedure

1. Acquire actual images for each selected witness; record stable shelfmark, folio recto/verso, line numbers, image URL and access date.
2. Locate each target by incipit, record source verse number separately, and separate मूलम् from व्याख्या, tables and marginal annotations.
3. Transcribe diplomatically, marking damage or uncertainty; maintain normalized Devanagari in a separate field and record each editorial intervention.
4. Decode numerical words as actually read; do not use modern sine agreement to emend the text. For every variant independently compute the effect on cumulative table, interpolation and declination.
5. Compare multiple witnesses per textual family, noting shared ancestry. Do not treat the same edition or electronic derivative as independent.
6. Require independent verification before promoting a reading to a production profile. Keep current SS/AB tables and native/validation boundaries unchanged.

## 4. Initial-pass completion status (historical baseline)

| Evidence | Status |
|---|---|
| v1 target inventory | 34 verse loci |
| New Sanskrit printed edition loci checked at least partially | 5 AB loci |
| Direct target manuscript folios read | 0 |
| New SS direct manuscript loci verified | 0 / 26 |
| Numerical comparison | 24 / 24 rows; 1 difference |
| Full manuscript collation | OPEN |

This document and its CSV files are research additions only, not a new production calculation profile. No scans are bundled, because of access and republication restrictions. The v1 release remains the computational baseline.

## 5. Expanded pre-1500 commentary audit

### Chronological registry

[Commentary chronology](commentary_chronology.csv) classifies 24 named or unresolved commentary records. `PRE1500` = eligible, not automatically attested; `PRE1500_PROVISIONAL` = early date reported but not independently fixed by a dated colophon; `HOLD` = uncertain, ambiguous identity or 1500–1600 inclusive; `REFERENCE_ONLY` = after 1600. No HOLD or REFERENCE_ONLY commentary establishes a production rule. Bibliography and catalogue data are used solely for identity/date discovery, never as Sanskrit mathematical authority. Composition dates marked reported are not manuscript copying dates. Registry completeness applies to the known candidate list, not every commentary ever composed.

### 5.1 भास्कर प्रथम — गणितपाद १२

[Sanskrit electronic edition](https://sa.wikisource.org/wiki/%E0%A4%86%E0%A4%B0%E0%A5%8D%E0%A4%AF%E0%A4%AD%E0%A4%9F%E0%A5%80%E0%A4%AF%E0%A4%AE%E0%A5%8D_%E0%A4%AD%E0%A4%BE%E0%A4%B8%E0%A5%8D%E0%A4%95%E0%A4%B0-%E0%A4%B5%E0%A4%BF%E0%A4%B0%E0%A4%9A%E0%A4%BF%E0%A4%A4-%E0%A4%AD%E0%A4%BE%E0%A4%B7%E0%A5%8D%E0%A4%AF%E0%A5%8B%E0%A4%AA%E0%A5%87%E0%A4%A4%E0%A4%AE%E0%A5%8D) (INSA Part II lineage; section on ज्याखण्ड, Gaṇita 12). The decimal sequence exactly matches v1 including ११९ at position 16; the commentary then explains reverse accumulation for उत्क्रमज्या. The 24-entry comparison is in [early commentary numerical ledger](early_commentary_numerical_comparison.csv). Electronic transcription only, not an independent handwritten folio.

Gaṇita 10: 62832 and 20000 explicitly used for proportional circumference/diameter calculation. Gaṇita 11: radius 3438 stated in the exercise. Gaṇita 17: the worked example uses complementary sagittas 2 and 8; the half-chord is 4 because 2×8=16. These are eligible commentary corroborations, not new production algorithms.

### 5.2 सूर्यदेव यज्वा — गणितपाद ११: internal numerical cross-check

[INSA Part III](https://www.ebharatisampat.in/pdfs/ebharati-pdf-1644218746AryabhatiyaofAryabhata-Commentary-SuryadevYajan-KVSharma-Vol-3.pdf), printed p. 49 (zero-based PDF index 101): the geometric exposition gives J(30°)=1719, J(60°)=2978, J(15°)=890, J(75°)=3321, J(7°30′)=449, J(82°30′)=3409, J(3°45′)=225, J(86°15′)=3431, R=3438, J(45°)=2431, and J(22°30′)=1315. These are consistent with the v1 ledger. Since J(56°15′)=2859 in the canonical sequence, the printed 2978 supports difference 119, rather than 117. Page 31's decimal 117 is therefore internally inconsistent with the printed root encoding and geometric commentary. Do not assert the cause as scribal or typographic without direct folios.

Printed p. 49 footnote 18 reports A and D reading 1006 instead of 1007 for the 12th sagitta. Holding the radius fixed, that would imply 2432 instead of 2431. This is a **reported manuscript variant in commentary**, not direct folio evidence, and is not adopted. See [apparatus ledger](apparatus_variants.csv).

Other inspected pages: p. 11 (numeral-vowel place rule, including long vowel equivalence); p. 45 (AB 2.9 first half and examples); p. 48 (AB 2.11 construction, quote of second half of AB 2.9); pp. 55–56 (both halves of AB 2.17). The p. 48 construction distinguishes full chords from halves and explains quarter division into 24 parts. The p. 30–31 and p. 47 findings above were rechecked against screenshots. No manuscript folio was read.

### 5.3 परमेश्वर — भटदीपिका, गीतिका १०

[Provisional Sanskrit transcription](https://ambuda.org/proofing/aarybhttiiym/36/revision/3088), page 36 (proofread once; second review outstanding). The commentary explicitly distinguishes समस्तज्या and अर्धज्या, and describes differences between successive arcs. At position 16 the gloss **नवरुद्राः** decodes as 119 (9 + 11×10). This supplies an additional commentary attestation of the numerical value, not proof of independent manuscript ancestry. The verse is numbered 10 in this witness, 12 in v1; do not merge the encoded forms. An alternative scanned 1874 edition was located but page retrieval timed out. Only the Sanskrit commentary itself is used, not editorial interpretation.

### 5.4 Coverage and limitations

- All 34 target loci are mapped in [passage coverage](passage_coverage.csv). Eight AB loci have at least partial early commentary evidence; seven have at least partial printed-image evidence. None of the 26 SS loci has new verified pre-1500 commentary passage evidence. These are locus coverage counts, not counts of fully collated verses or manuscript independence.
- The 1957 सूर्यसिद्धान्त with परमेश्वर remains the priority acquisition; the library catalogue confirms publication but the relevant pages are unavailable. The early commentary apparatus cannot be reconstructed from catalogue descriptions. The current v1 root text and table remain frozen.
- Direct manuscript collation: zero target folios read. The original registry plus the [access log](access_log.csv) records blockers, rather than invented readings. To close the direct stage obtain actual target folio images, transcribe diplomatic text with side/line, separately normalize, and verify against at least one other accessible witness per applicable textual family. No scan is redistributed.
- All post-1600 commentaries remain reference only; 1500–1600 inclusive is held pending policy clarification. No new Sanskrit reading or algorithm was promoted from them.

### 5.5 Release decision

Retain 119 and 3438 in v1. Document the internal 117 discrepancy and the newly identified reported 1006/1007 variant. No native source code, formula, numerical table or runtime dependency changed. The chronological classification of the present candidate list is complete; the pre-1500 passage audit and direct folio collation are not complete. This is not a critical edition.

## 6. Expanded mathematical astronomy research scope

The 34 loci above are retained as a fixed baseline. The research corpus is now broader. Both the चण्डेश्वर manuscript MS_00000293 and the मदनपाल manuscript MS_00000294 are priority expanded-scope witnesses, with catalogue evidence only. See [expanded research scope](EXPANDED_RESEARCH_SCOPE.md) for metadata, dates, scope, topic inventory and direct-folio closure criteria. The current registry contains 18 manuscripts and 25 commentary candidates; older counts in this report describe earlier passes. No new baseline locus or direct folio is verified by this scope revision.

### New acquisition locator — 2026-11-26

A public [Internet Archive copy of the 1957 परमेश्वरकृत सूर्यसिद्धान्तविवरणम् edition](https://archive.org/details/suryasiddhanta-shukla) has been located. The PDF redirect was not retrievable; the full-text OCR was accessible but severely corrupted. Pages 50–53 are identifiable as locators for त्रिप्रश्न commentary; they are not verified transcriptions. No handwritten manuscript coverage is added. The previous 34-locus coverage count remains a baseline; the [expanded source supplement](../ASTRONOMICAL_MATHEMATICS.md) adds root-text research without asserting completion of commentary or manuscript gates.


## Consolidated electronic root-text inventory

The [verse inventory](../../data/verse_inventory.csv) and [anthology](../SANSKRIT_VERSES.md) now cover 102 loci, including the original 34. This is a documentation expansion, not a new direct manuscript transcription or an increase in verified early commentary. The original [34-locus coverage ledger](passage_coverage.csv) is preserved as a historical baseline. The 1957 परमेश्वर edition and original folio access remain open.

## Documentation-depth audit — 2026-11-26

The [expanded research index](../RESEARCH_INDEX.md) links 102 root loci with editorial lexical and mathematical study notes. No direct handwritten folio or new early commentary was transcribed. A new open lexical question concerns दिङ्नागास् at SS 2.24: the [Vidhyamitra Sanskrit chapter](https://surya-siddhanta.vidhyamitra.com/2/) and [Sanskrit Wikisource chapter](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_स्पष्टाधिकारः) preserve the spelling; [siva.sh](https://www.siva.sh/surya-siddhanta/2/24) gives the same reading. The adopted numerical 710 is independently consistent with 3438−2728. The straightforward ordinary number-word decomposition does not establish 710. Acquire a readable witness or eligible commentary before choosing an explanation; no emendation, new manuscript variant or runtime change.
