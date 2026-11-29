# Worker A — मूलगुणक and त्रैराशिक (LIL-064–078)

**Status:** evidence proposals for reconciliation, not a master-ledger replacement. Sanskrit root-text reference: [Āpaṭe/Śarma continuous electronic index](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 285–346. The Devanagari keywords/incipits below are working normalized lexical identifications, not diplomatic transcriptions of the full verse. Independent Sanskrit proofreading, full पदच्छेद and अन्वय, and manuscript transcription remain open. The 1938 [Sanskrit Wikisource edition](https://sa.wikisource.org/wiki/लीलावती) has local numbering and electronic typos; it is not silently harmonized. [परमेश्वर Sanskrit commentary, 2017 critical edition](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp.55–59 (PDF indices 64–68), visually checked. Later editorial matter and modern terminology are not used as textual authority. All formulas below are editorial representations of the native instructions.

<a id="lil-064"></a>
## LIL-064 — पाटी and बीज
**Terms:** पाटी — arithmetic procedure; बीज — algebra; गूढ — hidden; विमला मतिः — clear understanding. **Meaning:** The author contrasts the apparent obscurity of algebra with the clarity available to the discerning student; arithmetic, proportion, algebra and clear understanding are complementary. The verse-group closes the square constructions. It is not itself a new numerical algorithm; no invented formula or computational example is assigned. Full grammatical analysis remains pending.

<a id="lil-065"></a>
## LIL-065 — गुणघ्नमूल
**Terms:** मूल — root; गुणार्ध — half the coefficient; कृति — square; दृश्य — given result. **Procedure:** to the observed result add the square of half the root multiplier. Extract the root, then add half the multiplier for a root-deficient quantity or subtract it for a root-augmented quantity; square the resulting root. For a signed coefficient c, x+c√x=v; u=√x; (u+c/2)²=v+c²/4. Thus u=−c/2±√(v+c²/4). The displayed native branch is the positive square-root branch followed by the sign adjustment. The existing rational solver explicitly examines both admissible nonnegative branches as an editorial software policy. Negative radicands and irrational results are distinguished; no unrestricted radical solver claimed. Commentary printed p.55 explains the half-multiplier square reasoning, with apparatus variants footnotes 265–268. Existing `root_quantity_solutions` retained.

<a id="lil-066"></a>
## LIL-066 — यदा लवैश्च
**Terms:** लव, भाग — fractional portion; एकेन भागोनयुतेन — one diminished or increased by the portion. **Meaning:** where the original quantity is also changed by a portion of itself, divide the given result and root coefficient by one diminished/increased by that portion; then apply the preceding rule. Write s*x+c√x=v, with s=1±f. Divide both terms by s (s≠0). Commentary p.56 explains why both visible result and root multiplier are adjusted; footnotes 272–278 report local variants. This is not the proportional trial rule of LIL-051. Implemented as `scaled_root_quantity` using the existing native root procedure. See [root completion diagram](assets/root-completion.svg).

<a id="lil-067"></a>
## LIL-067 — मरालकुल
**Terms:** मराल — swan; मूलदल — half the root; युग्म — pair. Seven halves of the flock's square root are on the bank, two remain in water. Solve x−(7/2)√x=2. Half coefficient 7/4; 2+49/16=81/16; root 9/4; add 7/4 ->4; square ->16. Check 14+2=16. The commentary p.57 identifies the example by incipit; exact transcription of its complete passage pending.

<a id="lil-068"></a>
## LIL-068 — स्वपदैर्नवभिः
**Meaning:** the quantity augmented by nine of its square roots is 1240. Half coefficient 9/2; 1240+81/4=5041/4; root 71/2; subtract 9/2 ->31; square ->961. Check 961+279=1240. Previously selected example; this continuous crosswalk does not imply newly discovered text.

<a id="lil-069"></a>
## LIL-069 — हंसकुल
Ten times the root of the flock, one eighth of the flock and six remaining swans together account for the flock. Thus (7/8)x−10√x=6. The text's layout divides 6 and 10 by 7/8: 48/7 and 80/7. Applying the preceding rule yields x=144. Check 120+18+6=144. Exact root of normalized discriminant is 44/7; adding 40/7 yields 12. This is a direct worked example of LIL-066.

<a id="lil-070"></a>
## LIL-070 — पार्थ example
The literary problem from the epic uses half the total, four times its root, and fixed quantities 6+3+1. Thus x/2−4√x=10; normalize to x−8√x=20. Root step √36+4=10; x=100. Check 50+40+10=100. Literary framing is not evidence of a historical event or chronology. Here only the numerical construction is investigated.

<a id="lil-071"></a>
## LIL-071 — अलिकुलदलमूल
The bee problem involves the root of **half** the total, eight ninths of the total, and two bees. Do not replace √(x/2) with √x/2. Let h=x/2. Then x−8x/9−√(x/2)=2, or h/9−√h/2=1. Apply LIL-066 to h: h−(9/2)√h=9. Half coefficient 9/4; root of 9+81/16 =15/4; add 9/4 ->6; square ->36; double ->72. Check 64+6+2=72. Commentary p.57 explicitly treats the half-quantity first; useful early support for the distinction.

<a id="lil-072"></a>
## LIL-072 — अष्टादशभिः स्वमूलैः
A quantity plus eighteen of its roots and one third of itself equals 1200. (4/3)x+18√x=1200; normalize to x+(27/2)√x=900. Add (27/4)² ->15129/16; root 123/4; subtract 27/4 ->24; square ->576. Check 576+432+192=1200.

<a id="lil-073"></a>
## LIL-073 — प्रमाणम् इच्छा फलम्
The known reference quantity प्रमाण and the requested quantity इच्छा are of the same kind; the known फल is a different kind. The direct calculation multiplies the known result by the requested quantity and divides by the reference. F=F₀I/P. Reverse the procedure for inverse proportion. Require consistent units and a nonzero reference; inverse case also requires a nonzero requested quantity. Commentary printed p.58 explains these roles and explicitly notes the reversal. This is the reason the ratios below must first be expressed in comparable native units.

<a id="lil-074"></a>
## LIL-074 — कुङ्कुम example
Two and one-half pala of saffron are obtained for three sevenths of a niṣka; determine quantity for nine niṣka. (5/2)×9/(3/7)=105/2 pala=52 pala, 2 karṣa (4 karṣa/pala). The commentary p.58 works through the identification of reference/result/request. This is an exact dimensional calculation, not a historical price estimate.

<a id="lil-075"></a>
## LIL-075 — कर्पूर example
63 pala camphor cost 104 niṣka; cost of 49/4 pala is 182/9 niṣka. Use the textual unit chain LIL-002: 16 dramma/niṣka, 16 paṇa/dramma, 4 kākiṇī/paṇa, 20 varāṭaka/kākiṇī. Exact sequential extraction yields 20 niṣka, 3 dramma, 8 paṇa, 3 kākiṇī, 11 varāṭaka and 1/9 varāṭaka. New `source_unit_parts` preserves the exact final residual.

<a id="lil-076"></a>
## LIL-076 — शालितण्डुल example
Two dramma buy 9/8 khārī rice. Convert two dramma to 32 paṇa; for 70 paṇa the quantity is 315/128 khārī. Use 16 droṇa/khārī, 4 āḍhaka/droṇa, 4 prastha/āḍhaka. Exact result: 2 khārī, 7 droṇa, 1 āḍhaka and 2 prastha. Commentary p.59 confirms the monetary normalization; no conversion to modern currency/capacity asserted.

<a id="lil-077"></a>
## LIL-077 — व्यस्तत्रैराशिक
Where increased requested quantity entails reduced result and conversely, the text prescribes inverse proportion. For the stated inverse relationship F=F₀P/I. This is a specific constant-product model, not a claim that any decreasing function is inverse proportional. Existing `inverse_proportion` retained. Commentary p.59 restates the reversal.

<a id="lil-078"></a>
## LIL-078 — व्यस्त applicability
**Terms:** वयस् — age; मूल्य — value; तौल्यम् — weight comparison; वर्ण — grade; भागहार — division. The verse lists contexts where inverse proportion is employed in the given historical problems. It does not establish that actual ages, prices or material qualities are universally governed by a constant product. The associated examples are LIL-079–081 and are reserved for the next batch. Commentary p.59 identifies the same contexts. The geometric root figure and code are editorial mathematical illustrations only; no new independent handwritten witness is claimed.
