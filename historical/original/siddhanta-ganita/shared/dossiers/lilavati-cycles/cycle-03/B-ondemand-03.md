# Worker B — कुट्टक variants (LIL-248–257)

**Status:** candidate evidence, not merged. Source: [continuous Sanskrit index](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 1055–1092, and [University of Hyderabad typed Sanskrit root edition](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html), printed pp.257–268. Only original root instructions and numerical layouts used from the typed edition; its later commentaries are not authority. Early commentary: [परमेश्वर, 2017 critical edition](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp.106–108, visually inspected PDF indices 115–117. Terms are selected lexical notes; translations are working translations and symbolic derivations editorial. Let भाज्य=a, हार=b, signed क्षेप=c, गुण=x, लब्धि=y; ax+c=by. For the software first apply common cancellation to all three and use reduced A,B,C. Preserve the sign of the quotient; normalization to a nonnegative multiplier is a stated engineering choice. 

<a id="lil-248"></a>

## LIL-248 — pairwise अपवर्तन

**Terms:** युति — additive offset; भाज्य — dividend; भाजक — divisor; समपवर्तित — cancelled by a common factor. **Translation:** the multiplier obtained by the कुट्टक rule remains the multiplier when the additive offset and dividend are cancelled together; when the offset and divisor are cancelled, the resulting multiplier must be multiplied by the cancellation factor. **Procedure and proof:** after all-common cancellation, gcd(A,B)=1. If d divides A and C, solve (A/d)x+C/d=B y′; restore y=d y′. If e divides B and C, solve A x′+C/e=(B/e)y; restore x=e x′. These preserve the equation exactly; coprime reduced coefficients ensure the corresponding divisibility of the recovered variable. The two cancellations may be applied in sequence with explicit restoration. Commentary p.106 explains the separate reductions and the need to restore the multiplier or quotient correctly. Greatest common divisor is an implementation choice; valid smaller cancellation factors are not forbidden. `pair_cancel`.

<a id="lil-249"></a>

## LIL-249 — one problem, four procedures

**Translation:** find the multiplier of 100 so that, after adding or removing 90, division by 63 leaves no remainder. The additive case is solved directly or by three reduced layouts. Original numerical prose gives:

| Route | Reduced a,b,c | Reduced x,y | Restored x,y |
|---|---|---|---|
| Direct | 100,63,90 | 18,30 | 18,30 |
| Dividend and offset ÷10 | 10,63,9 | 18,3 | 18,30 |
| Divisor and offset ÷9 | 100,7,10 | 2,30 | 18,30 |
| Both in sequence | 10,7,1 | 2,3 | 18,30 |

All satisfy 100×18+90=63×30=1890. See [the restoration diagram](assets/kuttaka-cancellation.svg). The subtractive case follows in 250. The UoH electronic layout contains an inconsistent क्षेप annotation at the end of p.258 (10 in a preliminary line versus 90 in the full numerical layout); preserve the source discrepancy as an annotation candidate, not a root variant. The index and actual stated problem support 90.

<a id="lil-250"></a>

## LIL-250 — change addition to subtraction

**Key terms:** योगज — obtained for addition; वियोगज — obtained for subtraction; तक्षण — respective modulus/period. **Translation:** subtract the addition-derived multiplier and quotient from their respective periods to obtain the subtraction-derived pair. From Ax+C=By, A(B−x)−C=B(A−y). For example (18,30)→(45,70) for 100x−90=63y. The periods are B and A after common cancellation. If x=0, the complementary representative B is valid but can be shifted to 0 by the same period adjustment on both variables. Commentary p.106–107 explicitly explains complementing both, not just the multiplier. `complement_subtraction`.

<a id="lil-251"></a>

## LIL-251 — second addition/subtraction example

**Translation:** find separately the multiplier of sixty so that adding or removing sixteen gives a quantity exactly divisible by thirteen. Addition: x=11,y=52. Subtraction: x=2,y=8. Check 660+16=676=13×52 and 120−16=104=13×8. The quoted numerical prose contains an intermediate parity-dependent pair; the final results are not interchanged. Both verified.

<a id="lil-252"></a>

## LIL-252 — coupled reduction and offset division

**Terms:** गुणलब्ध्योः — of multiplier and quotient; समं — equal; हरतष्ट — reduced by divisor; धनक्षेप — positive offset; शुद्धि — subtractive quantity. **Translation:** use the same reduction count in the two quantities; when the positive offset has been reduced by the divisor, obtain multiplier and quotient as before, adding the quotient from offset division to the resulting quotient; in subtraction remove that amount. Commentary p.107 (local 150) explains explicitly that the same multiple of each respective period must be subtracted. This prevents a common implementation error: from (23,46) in the equation 5x+23=3y, subtract seven copies of (3,5) to obtain (2,11). Independent residues (2,1) would violate the equation. With |C|=qB+r, first solve Ax±r=B y′, then y=y′±q. `offset_reduction` and shared `_normalize`.

<a id="lil-253"></a>

## LIL-253 — original large-offset example

**Translation:** determine the multiplier of five for which adding or subtracting twenty-three leaves no remainder on division by three. 23=7×3+2. Solve plus two: (2,4); restore y=4+7=11. Solve minus two: (1,1); restore y=1−7=−6. Thus the signed pair for subtraction is (1,−6), with positive solution (7,4) obtained by adding two periods (3,5). The root numerical prose explicitly includes the negative quotient and subsequent positive adjustment. This is not a contradictory arithmetic result. Check 5×2+23=33; 5×7−23=12.

<a id="lil-254"></a>

## LIL-254 — zero or divisible offset

**Terms:** क्षेपाभाव — absence of offset; हरोद्धृत — divided by divisor; शून्य — zero. **Translation:** if the offset is absent or exactly divisible by the divisor, take zero as the multiplier and the offset divided by the divisor as the quotient. Verify x=0, y=c/b. This is a zero multiplier in a divisible integer equation, not a division by zero. Commentary p.107 local 151 confirms the distinction.

<a id="lil-255"></a>

## LIL-255 — original zero-offset examples

**Translation:** find a multiplier of five such that adding zero, or sixty-five, yields a quantity divisible by thirteen. With c=0: (0,0),(13,5),(26,10). With c=65: (0,5),(13,10),(26,15). Source explicitly accepts zero and also gives positive alternatives. No need to force a positive multiplier in the normalization function.

<a id="lil-256"></a>

## LIL-256 — many solution pairs

**Terms:** इष्टाहत — multiplied by a chosen quantity; स्वस्वहर — each respective divisor/period. **Translation:** add the desired multiple of the respective periods to multiplier and quotient to obtain many such pairs. For a reduced equation, (x+B t,y+A t) is a solution for integer t; direct substitution verifies the property. The formula is editorial notation for the source rule. Existing `KuttakaResult` exposes both periods; new `shift_family` supplies a separate explicit operation. Commentary p.107 local 153 names the procedure.

<a id="lil-257"></a>

## LIL-257 — स्थिरकुट्टक

**Terms:** रूपक्षेप — unit addition; रूपविशुद्धि — unit subtraction; अभीप्सित — desired; स्वहारतष्ट — reduction by own respective periods. **Translation:** obtain multiplier and quotient for a unit addition or unit subtraction; multiply both by the desired offset magnitude, and reduce by their respective periods. Commentary p.107 local 154 and p.108 explicitly treats this as reusing the unit procedure, with proportional scaling. The matched subtraction counts must remain equal, as established in 252. For 17x+1=15y the pair (7,8) gives for offset +5 the scaled pair (35,40) and reduced pair (5,6). For 17x−1=15y the pair (8,9), scaling by five gives (40,45), reduced to (10,11). The same base ladder is used; no modular inverse library replaces it. New `fixed_unit` function. The subsequent astronomical application at 258 is left for later contextual study rather than making it the project priority.

## Validation and boundaries

The six test methods in `tests/test_cycle03.py` also include the A batch. Independent bounded enumeration of x across the reduced period verifies all variants for a,b in 1..20 and c in −30..30 (24,400 triples, including inadmissible ones). There are five variant calls per triple and a sixth for c≤0, totaling 134,400 variant comparisons or expected rejections. The baseline + patch passes 76 unit tests. Existing solver unchanged. Source readings and exact Sanskrit grammar still require independent proofreading and direct folio collation. No gate closed in the unseen master ledger.
