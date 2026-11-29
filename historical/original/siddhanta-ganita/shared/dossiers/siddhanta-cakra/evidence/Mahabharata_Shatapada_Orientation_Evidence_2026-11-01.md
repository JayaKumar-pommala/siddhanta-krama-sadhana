# Mahābhārata Śatapada orientation correction — source and reproducibility note

Research status: 1 November 2026. This supersedes the *negative horizontal-only* inference of the original Doc 20; it does not certify the Kumbhakonam commentator's Śatapada nakṣatra-to-nakṣatra vedha procedure. No planetary date or physical star positions are calculated.

## Original textual evidence
1. **Narapatijayacaryā with Jayalakṣmī commentary**, printed pp. 73–74 (digital pp. 82–83): https://jainqq.org/explore/034565/82 and https://jainqq.org/explore/034565/83. First displayed row begins `a va ka ha ḍa mo me mu mi ma`. The chart specifies 11 crossed lines each way, resulting in 100 cells. Its Chapter 4 verses 8–10 link 28 nakṣatra groups × four pādas (112 assignments) to cells and a `tiryak` relation with the **initial letter of a person's name** (`puṃso nāmādyam akṣaram`). It does not explicitly assert a planet-to-another-nakṣatra rule.
2. **Rashtriya Sanskrit Sansthan, 2017 teaching text**, §11.3, https://sanskrit.nic.in/msp/upload/digitized_slm_pdf/Acharya/2nd_year/FJA_II_03_02_Path_11_15.pdf. Its extracted 10×10 table has the same first row, and its prose explicitly presents `a` and `me` on one horizontal line, contrasting vertical `a i u e o …`. The web PDF page screenshots timed out, so this is **source text/table extraction**, not confirmation of every element of the printed image.
3. **Kumbhakonam Southern commentary** on Bhīṣma 6.3: https://sanskritdocuments.org/mirrors/mahabharata/mbhK/mahabharata-k-06-sa.html. It identifies Jupiter at Śravaṇa and Saturn in Bhaga's nakṣatra, then explains Viśākhā as affected by `tiryagvedha` in a `śatapada cakra`. This is a **late commentary**, not the epic's own rule.
4. **BORI Critical Edition Bhīṣma chapter 6.3:** https://bombay.indology.info/mahabharata/text/UR/MBh06.txt. CE 6.3.16 has `dhruvaḥ ... apasavyaṃ`, 6.3.17 `vakrānuvakraṃ ... śravaṇe`, 6.3.25 Jupiter/Saturn `viśākhayoḥ samīpasthau`, and 6.3.27 Mercury `triṣu pūrveṣu ... budhaḥ saṃpatate 'bhīkṣṇam`.

## Mapping check
Row/column coordinates are 1-indexed and use the *working* 112-entry nakṣatra-pāda mapping; they are not celestial longitudes. The count is 100 distinct grid cells with 112 total nakṣatra-pāda placements, using four 4-pāda shared cells and 96 singleton cells.

| Nakṣatra | Pāda/syllable and cell (row,column) |
|---|---|
| Krittika | a (1,1), i (2,1), u (3,1), e (4,1) |
| Rohini | o (5,1), va (1,2), vi (2,2), vu (3,2) |
| PurvaPhalguni | mo (1,6), ṭa (2,10), ṭi (2,9), ṭu (2,8) |
| UttaraPhalguni | ṭe (2,7), ṭo (2,6), pa (3,10), pi (3,9) |
| Vishakha | ti (5,9), tu (5,8), te (5,7), to (5,6) |
| Shravana | khi (9,6), khu (8,6), khe (7,6), kho (6,6) |

**Relationships:**
- Śravaṇa ↔ Viśākhā: shares column 6, **not** a row.
- Pūrvaphalgunī ↔ Viśākhā: shares column 6, **not** a row.
- Uttaraphalgunī ↔ Viśākhā: shares column 6, **not** a row.
- Both Phalgunīs ↔ Rohiṇī: common rows in the working grid; **does not** establish Mahābhārata graha-dṛṣṭi or vedha.
- Transposing every coordinate turns shared columns into rows. It also turns the source's positive-control example `a` ↔ `me` from same-row to same-column. Applying a fixed horizontal rule to that transposed diagram is a **change of model**; rotating the rule along with the figure preserves the geometric test.

## Cross-recension caution
- In the Southern online witness, the Jupiter–Saturn Viśākhā **verse** is labeled 6.3.26. The commentary segment referring to it is marked 6.3.27, an indexing displacement in that presentation. Match by Sanskrit keywords, not verse number alone.
- Critical Edition 6.3.16 (`dhruvaḥ`) versus Southern 6.3.17 (`dhruvaṃ`) must remain grammatically separate.
- The original 43-verse CSV is a thematic classification, **not** a parallel-line Sanskrit critical apparatus.
- Teaching-material commentary's pāda example `a va ka ha` for Kṛttikā conflicts with older Jayalakṣmī's `a i u e`; verify the discrepancy before manuscript-level certification.

## Verdict
We can verify the 10×10 chart's displayed row order and the working coordinate relations. The commentator's actual *tiryagvedha* planet-to-Viśākhā operation remains **unverified**, because the available Narapati demonstration is letter-directed and horizontal in this example. Ordinary transposition does not settle the historical rule. Neither a Mahābhārata astronomical alignment nor a dated war year follows.
