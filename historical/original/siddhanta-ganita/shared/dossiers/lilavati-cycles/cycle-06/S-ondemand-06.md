# Source worker — cycle 06

Early Sanskrit commentary supplementary witness: [Paramēśvara's Līlāvatī commentary, University of Calicut 2017 critical edition](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content). Visually inspected zero-based PDF indices 73–79 and 98–103, printed pp.64–70,89–94. Modern editorial apparatus used as transmission evidence only; no Western interpretation or late commentary used as textual authority. Commentary local numbering differs from continuous root numbering. No new handwritten folio acquired this cycle.

## Incipit concordance and apparatus

| Printed page | Local commentary reference | Continuous locus / finding |
|---|---|---|
| 65 | 62 प्रक्षेपका; 63 भजेच्छिदंशैः; 64 पण्यैर् | 94–98, proportional distribution, sum of filling capacities, price of each share |
| 66 | 65 सार्धम्; 66 नरघ्नेति | 99–101, consecutive proportional steps; commentary converts money to common unit before calculation |
| 67 | continuation 66; 67 सुवर्णवर्ण | 101–103, gem residuals, chosen/common value, weight-grade products |
| 68–69 | 68 विश्वेति; 69 स्वर्णैक्यनिघ्नादिति | 104–107, purification conservation and missing grade; supplementary rules p.42–47 |
| 70 | 70 स्वर्णैक्यनिघ्न; 71 साध्येनोन | 108–110, missing mass and opposite grade differences |
| 89–90 | 116 द्विपञ्चाशद्; 117 कर्णाश्रित | 186–188, special configuration and two diagonal calculations |
| 90–91 | 118 अभीष्टजात्यद्वय | 189–190, two-right-triangle construction |
| 91–92 | 119 क्षेत्रे यत्र; 120 लम्बस्तदाश्रितबाह्वोः; 121 लम्बौ भूघ्नौ | 191–195, perpendicular/diagonal segments and crossing height |
| 92–93 | 122 लम्बहृतो निजसन्धि | 196–198, apex by repeated proportional operations |
| 94 | 123 व्यासे भनन्द | 199–200, two circumference multipliers and inverse division |

## Additional supplementary gold rule

Printed p.68, supplementary p.42–43: an alternate two-lot calculation adjusts one grade by the proportion of the other mass times the difference of grades. Original commentary example gives 8 units at grade 10 and 4 at grade 12. From higher grade subtract (12−10)×8/12=4/3, or from lower grade add (12−10)×4/12=2/3. Both give 10 2/3. This is operationally equivalent to the root weight-grade procedure, but supplementary verse remains a distinct witness. Apparatus footnote 360 (p.69) reports manuscript A omits a stretch beginning with the alternative rule and ending after this explanation; scope is recorded as printed apparatus, not directly checked handwriting.

## Supplementary circle construction

Printed p.93, bottom, supplementary verse numbered p.56; explanation continues on p.94. The rule describes a circle touching all four corners of a specially constructed quadrilateral. It forms the three pairwise product sums of the sides, multiplies them, divides by the product of four differences (each sum of the other three minus that side), then takes a square root to obtain half the diameter. The commentary explicitly connects the constructed figure to the circle, and in the following prose discusses the limiting triangle case with a zero fourth side. Our implementation restricts the four-side routine to positive, nondegenerate sides; triangle limit remains a separate research task.

Let sides in order a,b,c,d and T=a+b+c+d. With A=ab+cd, B=ad+bc, C=ac+bd, the exact radicand is:

`R² = ABC / [(T−2a)(T−2b)(T−2c)(T−2d)]`.

Applying the supplementary rule to the LIL-186 four sides, in the configuration selected at LIL-188–190:

- A=4095, B=3640, C=3528.
- Four differences 126,98,56,72; product 49,787,136.
- R²=4225/4; R=65/2.
- Commentary's area procedure gives √49,787,136 /4 =1764. This is the area for the prescribed configuration, not every quadrilateral with the same sides.

This is an additional early Sanskrit mathematical rule not previously in the on-demand patches, not a root-text addition or modern formula used as authority. A separate commentary API computes the exact radius radicand. No historical priority claim.

## Textual issues

- Printed p.90, following explanation of the special diagonal rule, contains the sentence **एतत् प्रक्षिप्तमिति केचित् ।** (some consider this interpolated). Unlike the earlier reported passage around LIL-182/p.88, this is at the end of the local 117 discussion. Exact antecedent and manuscript distribution require collation; record as a second report, not as proof or authorization to delete LIL-188.
- Electronic LIL-100 layout shows `२_९` for a cost whose exact calculation gives 128/9. Electronic LIL-102 shows `५९६` for the product-method first gem price, although 2304/4=576 and the stated common total 5592 agrees with 576. Preserve both displayed values and calculated results; these are electronic witness issues, not verified manuscript variants. LIL-099 prose has a conflicting ratio field as noted by Worker A.
- Apparatus p.90 fn.493 reports A omits भुजं प्रति. p.91 fn.496 reports B and C add उक्तं. p.92 fn.502 reports A omits an indicated stretch in the lower-segment explanation. These are apparatus-reported variants only. Record precise page/footnote, do not assign readings to a root verse where they concern commentary prose.

## Acquisition and storage status

No new direct manuscript transcription; no invented handwritten readings. Latest master Library listing continues to expose original version 0, baseline and on-demand releases only. COORD-012 integration remains inaccessible. This batch does not alter the master ledger or original Sanskrit corpus. The existing chronology policy and source-first approach are retained.
