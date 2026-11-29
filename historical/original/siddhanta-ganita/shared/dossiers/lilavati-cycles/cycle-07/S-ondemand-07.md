# Source worker — cycle 07

## Evidence actually inspected

- [Hayashi root witness, GRETIL mirror](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 484–547 and 853–918. The [Devanagari conversion](https://sa.wikisource.org/wiki/लीलावती_2) is derived from the same electronic witness; not an independent manuscript.
- [Paramēśvara Sanskrit commentary, Anil Narayanan N., University of Calicut, 2017 edition](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content). Visually inspected PDF pages with zero-based indices 79–83 and 103–107, printed pp.70–74 and 94–98. Composition predates 1500 CE; modern printed edition is the transmission carrier. Editorial apparatus is evidence of reported readings only. No later commentary is used to define any rule.

## Concordance and native commentary findings

| Printed page | Local incipit or rule | Continuous root loci | Evidence |
|---|---|---|---|
|70–71| साध्येनोन; एकाद्येकोत्तरा |110–116|Opposite grade differences; descending/ascending rows; counts applicable to metre, architectural alternatives and taste combinations. |
|72| सैकपदघ्न |117–119|Successive accumulations and cumulative-sum rule; square and cube accumulation begins.|
|73| द्विघ्नपद; व्येकपदघ्नचय |119–123|Middle term means the average of the central two terms when the number of terms is even.|
|74| गच्छहृते; गच्छहृतं धनम् |124–127|First and increment recovered through intermediate average; contextual example identifies initial two yojanas.|
|94–95| वृत्तक्षेत्रे परिधि; व्यासस्य वर्ग |201–203|Area and sphere surface distinguished from interior volume; alternative volume starts with half the cubed diameter, not cubed radius.|
|95–96| ज्याव्यासयोगान्तरघात |204–205|Full chord used; perpendicular and complementary segments explain the three operations.|
|96| polygon coefficient rule; चापोननिघ्नपरिधि |206–211|Polygon sides are full chords; scaling the arc and circumference without scaling the diameter is explained.|
|97| व्यासाब्धिघात |212–213|The inverse is explicitly rough, not exact physical arc recovery.|
|97–98| गणयित्वा |214–216|Equal-interval measurements averaged for irregular excavation.|

The source's distinction between full and half chords is particularly important. On p.96 the commentary says, **अत्र समस्तजीवा गृह्यते, नत्वर्धज्या ।** On p.97 it describes the approximate inverse as **एवं स्थूलजीवातः स्थूलधनुः साध्यम् ।** These two short excerpts directly support the native domain contract in the code. They do not turn the approximate relation into an exact geometrical identity.

## Textual and numerical audit

- LIL-122: root electronic numerical layout has 575 despite its own middle amount 39 and 15 terms. Independent multiplication gives 585. Prior source-worker report described a provisional handwritten 585 reading; no fresh visual manuscript inspection in this pass. A separate electronic source of a printed Sanskrit text also displays 585 ([Wikisource Līlāvatī](https://sa.wikisource.org/wiki/लीलावती), search for the donation example); its OCR is noisy and not accepted as diplomatic evidence. A further Sanskrit commentary acquisition lead is [Gaṇitāmṛtalaharī, electronic search result](https://plit.ac.in/wp-content/uploads/2024/05/Ganitmrtalahari-03.02.2021.pdf), printed p.75; search text displays 585, but this PDF page has not been visually checked and commentary chronology is not established here. Do not use that lead as authoritative supplementary evidence.
- LIL-211: transmitted row 42,82,120,154,184,208,226,236,240. Original text supplies rounded lengths C=754 and a=42i as well as normalized C=18 and a=i. Using normalized inputs, seventh entry ≈225.36585; rounded-length route ≈225.63308. Conversely second rounded-length entry ≈82.56676, not 82 under nearest-integer rounding. This demonstrates sensitivity to intermediate approximation; it does not establish how the historical table was rounded or prove a transcription error. Preserve all three profiles and do not harmonize. A separate printed witness is identified in [Sanskrit Sansthan scanned edition](https://www.sanskrit.nic.in/DigitalBook/L/lilawati.pdf), printed p.215, electronic page index not established in this pass; search extraction also displays 226. Treat that extraction as provisional, not new visually verified witness evidence.
- LIL-213: inverse of rounded chord data returns approximate arc indices. The first source example rounds the intermediate fraction 2835/167 to 17 before taking root of 64. Do not silently round inside the exact-arithmetic API. The other eight integer indices are independently recovered within half a unit.
- LIL-115: this particular received prose explicitly counts 24 positions as four pādas of six. Retain it as a specific prosodic model, not a universal definition of Vedic Gāyatrī.
- p.95 fn.521 reports B and C read दलम् where the edited commentary has फलम्. p.96 fn.524 reports A omits शरहीन in the chord reasoning; p.97 fn.531 reports A omits the two supplementary verses numbered प.57–58. These are reported variants in the commentary, not direct root-text manuscript readings. Their exact context requires further collation.

## Manuscript acquisition

No new handwritten folio was obtained or transcribed in this pass. A catalogue lead for an incomplete root-text manuscript, No.1063 (shelf entry 597(ii), dated Śaka 1613), is [Descriptive Catalogue, Vol.3 Part 4](https://www.jainqq.org/booktext/Descriptive_Catalogue_Of_Manuscripts_Vol_03_Part_04/018122). The entry describes folios 37–48, beginning with the normalized circumference 18 chord calculation. The late copying date does not exclude root-text witness evidence; images and exact institutional shelfmark must be acquired before use. This is a candidate, not completed manuscript collation. No dates assigned to unidentified commentaries. All chronology and reference-only policies retained.
