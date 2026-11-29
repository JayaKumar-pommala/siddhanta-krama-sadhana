# Worker A — व्यस्तत्रैराशिक, पञ्चराशिकादि, मिश्रक (LIL-079–094)

Working root-text review; not a diplomatic transcription or independent linguistic proofread. Original Sanskrit terms and selected clauses are retained; the electronic source uses segmented Devanagari and occasional corrupt character sequences. Numbering is continuous Āpaṭe/Śarma as in the existing ledger. [Root text, numbered 79–94](https://sa.wikisource.org/wiki/लीलावती_2); [Paramēśvara Sanskrit commentary, printed pp.59–64 (PDF indices 68–73)](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content). Commentary section numbering differs; concordance is by incipit. All equations are editorial representations of the native operations, not modern-source authorities.

## LIL-079
**Meaning:** Two historical valuation examples under inverse proportion. The first gives 32 at age 16 and asks for age 20; the second gives 4 for a two-yoke ox and asks for six. **Terms:** वयस् age, मूल्य valuation, धूस् yoke. These historically situated examples are arithmetic, not a claim that people or animals should be valued this way or that the relationship is empirically valid. The stipulated constant product gives 16×32/20=128/5; 2×4/6=4/3. Both match the numerical layout. Use inverse_proportion in the existing module.

## LIL-080
**Meaning:** If a unit weight of gold of grade ten is obtained for a fixed price, what weight of grade fifteen is obtained for the same price? वर्ण denotes grade, not an independently calibrated modern purity scale. In the prescribed model grade×weight is fixed; 10/15=2/3. Retain source weight unit गद्याणक.

## LIL-081
**Meaning:** A heap measured in vessels of seven आढक gives 100 measures; how many with five-आढक vessels? मान measure, राशि heap. The conserved quantity is 700 आढक; 700/5=140 measures. Unlike the historical valuation problems, this is a direct conservation-of-quantity example. The source closes व्यस्तत्रैराशिक after this result.

## LIL-082
**मूलपाठ (selected normalized root verse):** पञ्चसप्तनवराशिकादिके अन्योन्यपक्षनयनं फलच्छिदाम् । संविधाय बहुराशिजे वधे स्वल्पराशिवधभाजिते फलम् ॥

**पदार्थ:** पञ्च-सप्त-नव-राशिकादिके = in five-, seven-, nine-quantity etc. procedures; पक्ष = side of layout; छिद् = denominator; वध = product; फल = result. **Procedural meaning:** transpose the relevant fruit/denominator factors, multiply the quantities on each side and divide the larger-number-of-factors product by the smaller-number-of-factors product. This does not assert that the numerical value of the numerator is always larger. The number of factors differs by one in the standard arrangement. Match comparable quantities and units before multiplication. **उपपत्ति:** a sequence of त्रैराशिक operations multiplies the starting result by each desired/reference ratio; inverse roles reverse a ratio. Paramēśvara p.59–60 explicitly explains the successive steps. The existing `compound_proportion` API is sufficient; no duplicate algorithm introduced.

## LIL-083
**Meaning:** Given five कलान्तर on 100 in one month, find the fruit on 16 in a year, and recover time or capital from the other inputs. **Terms:** मास, अब्द, मूलधन, काल, कलान्तर. 5×12×16/100=48/5. Inverse examples: (48/5)×100/(5×16)=12 months; (48/5)×100/(5×12)=16 capital. All three match the source layout. Simple proportional accrual, not a compound-interest model.

## LIL-084
**Meaning:** Given 26/5 fruit on 100 for 4/3 months, find the fruit on 125/2 for 16/5 months. Exact operation (26/5)×(16/5)/(4/3)×(125/2)/100=39/5, i.e. 7 and 4/5. Explicit fractions avoid rounding.

## LIL-085
**Meaning:** Price a single cloth of half-hasta width and 7/2-hasta length against eight cloths of width 3, length 8, costing 100. **Terms:** विस्तार width, दैर्घ्य length, पट्ट cloth. 100×(1/2)/3×(7/2)/8×1/8=175/192 निष्क. The source gives subdivisions 14 द्रम्म, 9 पण, 1 काकिणी, 6 and 2/3 वराटक. Reconstruct from the historical scale 1 निष्क=16 द्रम्म, 1 द्रम्म=16 पण, 1 पण=4 काकिणी, 1 काकिणी=20 वराटक; 175/192×16=175/12 द्रम्म. Paramēśvara p.61 explains successive changes of length, width, and number, leaving the others fixed. Assumes equal price per unit area for like cloth, not a general pricing model.

## LIL-086
**Meaning:** Compare 30 items with thickness 12, width 16, length 14 at price 100, with 14 items of thickness 8, width 12, length 10. **Terms:** पिण्ड thickness, विस्तृति width. Product 100×8/12×12/16×10/14×14/30=50/3 निष्क. Use ratios within each matching unit; the length and transverse units need not be converted when they cancel within each ratio. The price is proportional to the supplied dimensional product by the problem's assumptions.

## LIL-087
**Meaning:** Carry the first load at charge 8 द्रम्म for one गव्यूति and the second at six गव्यूति. **Terms:** शकटिन् carrier/cart owner, भाटक freight. From 086 the second/first load ratio is 1/6; the distance ratio is 6. Hence 8×1/6×6=8. This explains why the charge is unchanged. Not a universal transport-price model.

## LIL-088
**Meaning:** For भाण्डप्रतिभाण्डक (exchange of one commodity for another), invert the price role as appropriate. Paramēśvara p.62 explicitly describes this as two successive त्रैराशिक operations. First equalize monetary value in a common unit; then recover the target commodity amount by its own price per lot. `exchanged_quantity` implements this exact composition. The code rejects zero or negative lot prices and lengths, an explicit software domain guard.

## LIL-089
**Meaning:** For 1 द्रम्म, 300 mangoes; for 1 पण, 30 pomegranates; what can 10 mangoes be exchanged for? पण्य commodity, विनिमय exchange. Commentary p.62 clarifies the layout: 16 पण per द्रम्म. 10×16/300=8/15 पण; ×30=16 pomegranates. The root electronic spacing around त्रिंशत् and पण is ambiguous in isolation; the numerical layout and commentary explain the intended pairing. No silent emendation. Original result 16.

## LIL-090
**Meaning:** Split a mixed total into मूलधन and कलान्तर. Key terms: प्रमाणकाल reference period; मिश्रकाल elapsed period of mixed amount; फल reference fruit. **Procedure:** multiply reference capital P by reference period T; multiply reference fruit I by elapsed period t. Divide both by their sum and multiply by the combined amount M. Thus weights A=P×T, B=I×t, portions MA/(A+B), MB/(A+B). Alternatively compute capital by इष्टकर्म and subtract from total. **Reasoning:** fruit/capital = I×t/(P×T) in the stipulated proportional model. The two portions have that ratio and sum to M. Exact operations, no compounded-interest assumption. `split_principal_interest` implements it.

## LIL-091
**Meaning:** At five per hundred per month, separate the capital and fruit making 1000 after a year. 100×1=100; 5×12=60. Thus 1000×100/160=625 and 1000×60/160=375. The source's alternative trial of 1 yields fruit 3/5 and combined 8/5, hence 1000÷(8/5)=625. Both independent native routes agree. Printed commentary p.63 explains denominator equalization and the trial alternative.

## LIL-092
**Meaning:** To divide a total into capital portions giving equal fruits after distinct periods at possibly different reference rates, first calculate each equal-fruit capital. **Terms:** प्रमाण reference capital; स्वकाल its reference period; व्यतीतकाल elapsed period; फल fruit; प्रयुक्तखण्ड allocated portion. Working formula weight w_i=P_i T_i/(I_i t_i). Allocate M w_i/Σw_i. **Reasoning:** each portion times I_i t_i/(P_i T_i) equals the same M/Σw_i. Positive rates and elapsed periods required; a zero rate is outside this calculation, not silently handled. Commentary pp.63–64 explicitly identifies समफल capital. `equal_interest_allocation` implements this operation.

## LIL-093
**Meaning:** Split 94 निष्क among three loans at 5, 3, 4 per hundred, elapsed 7, 10, 5 months respectively, with equal fruit. Weights 100/35=20/7, 100/30=10/3, 100/20=5; sum 235/21. The share calculation gives 24,28,42; fruit 42/5 for each. The reported mixed total is capital, not the sum including interest. All four numerical answers reproduced.

![Exact inverse-weight allocation](assets/equal-interest.svg)

## LIL-094
**मूलपाठ (normalized):** प्रक्षेपका मिश्रहताः विभक्ताः प्रक्षेपयोगेन पृथक् फलानि ॥

**Meaning:** Multiply each contribution by the combined amount and divide by the sum of contributions to obtain each portion. प्रक्षेपक contribution; मिश्र combined amount; पृथक् separately. The proportional allocation rule preserves the total and relative weights. The attached example is 095 (outside this batch), audited here as a child check: contributions 51,68,85 and total 300 yield 75,100,125; gains 24,32,40. Existing allocate_proportion suffices; no new code for the same rule. Do not confuse with inverse-weight equal-fruit allocation in 092.

## Verification and scope
See [native functions](src/lilavati_proportion_and_geometry.py) and [tests](tests/test_cycle05.py). Original numerical examples and selected associated prose checked, not a complete prose inventory. New gates proposed as PARTIAL pending reconciliation with latest master; numerical results are exact and independently checked against the source layouts. Full पदच्छेद, grammatical अन्वय, direct manuscript collation and independent proofreading remain open. No modern authority used to establish the rules.
