# Worker B — LIL-186–200: कर्ण, सूची and वृत्त

**Status:** targeted review of 15 existing numbered loci; all gate changes remain proposals. [Root Sanskrit electronic witness](https://sa.wikisource.org/wiki/लीलावती_2), continuous markers १८६–२०० and associated prose. [Early Paramēśvara commentary edition](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content), printed pp.89–94 (PDF indices 98–103). Use this separate witness to corroborate procedural meaning; no direct handwritten folio evidence. Number words in the electronic text are corrupted; preserve raw witness, rely on clearly displayed numeric layouts for working examples. Terminology below is selected lexical analysis, not a substitute for complete diplomatic transcription or independent Sanskrit proofreading. [Implementation](src/lilavati_mixtures_and_constructions.py), [tests](tests/test_cycle06.py).

## LIL-186

**भुजा, मुख, मही:** two lateral sides 52 and 39, upper side 25, lower side 60. The question continues into 187. The side sequence used in the code is (25,39,60,52) in order around the perimeter. Four side lengths alone do not determine an arbitrary quadrilateral. Use an explicitly chosen configuration.

## LIL-187

The problem contrasts diagonals 56 and 63 of the prescribed special configuration with other choices of diagonal. In the numerical layout, choosing 63 gives the other diagonal 56; choosing 32 produces a sum of two root quantities √621+√2700 (approximate source roots 24 23/25 and 51 24/25). The समानलम्ब example uses difference of parallel sides 35, projection 3/5 and 172/5, squared height 38016/25; the two squared diagonals 5049 and 2176. These are separate constructions, not inconsistent values for the same fixed shape. Previous cycle's triangle APIs supply the component calculations; exact radicands and source approximations must stay distinct.

## LIL-188

**कर्णाश्रितभुजघातैक्य:** add pairs of products of sides incident to diagonal endpoints. For ordered sides a,b,c,d form A=ab+cd, B=ad+bc, C=ac+bd. The stated reciprocal product operation gives prescribed diagonal squares BC/A and AC/B. Original values A=4095, B=3640, C=3528; resulting squares 3136 and 3969, roots 56 and 63. This calculation is for the specially constructed configuration; no general side-only diagonal solver. The result product of diagonal lengths is C; independent check follows by multiplying their squares. See commentary pp.89–90. The commentary separately reports disputed interpolation after its explanation; retain its report and root locus without deciding authenticity.

## LIL-189

**जात्य:** right triangle. Choose two right triangles with legs (p,q), (r,s) and hypotenuses h,k. Multiply legs of each by the other's hypotenuse. Four generated sides can be ordered (rh,pk,sh,qk). This implements the textual construction, with explicit ordering. It does not solve arbitrary quadrilateral geometry. Commentary local 118, pp.90–91.

## LIL-190

The root rule gives the two diagonals by the sums of products of the original legs: ps+qr and pr+qs. For right triangles (3,4,5), (5,12,13), sides 25,39,60,52; diagonals 36+20=56 and 15+48=63. The prose notes a different side arrangement whose diagonal is the product of hypotenuses 65. The implementation returns this product separately. Algebraic reasoning: (ps+qr)(pr+qs)=pq(r²+s²)+rs(p²+q²)=pq k²+rs h²=C for the ordered scaled sides. Substitution into the preceding diagonal-square operations proves agreement of the two algorithms. No modern trigonometric operation is required. [Construction diagram](assets/suchi-construction.svg) relates to later geometry, not these right triangles.

## LIL-191

The extended-field example supplies lower base 300, upper side 125, outer sides 260 and 195, diagonals 280 and 315, perpendiculars 189 and 224. Associate each lower endpoint with its upper point: left 195/189, right 260/224. Each diagonal joins a top point to the opposite base endpoint. This gives top points (48,189), (168,224) relative to base endpoints (0,0), (300,0). Top side square is 120²+35²=125². Coordinates are an explanatory reconstruction of the source's arithmetic, not a claim about its original diagram layout.

## LIL-192

The problem asks for lower portions of perpendiculars and diagonals, the crossing height of diagonals and the apex quantities when lateral sides are extended. Treat it jointly with 191 and the rules 193–198. Do not assign all these results to a single verse.

## LIL-193

**संधि, पीठ:** foot offset from corresponding outer base endpoint; remaining base length. Left offset √(195²−189²)=48; right √(260²−224²)=132. पीठ lengths 300−48=252 and 300−132=168. These are exact. Positive interior feet assumed in implemented profile. Independent geometry check uses the two given diagonal right triangles.

## LIL-194

For each offset, multiply by the other perpendicular or its diagonal; divide by the other पीठ. Lower perpendicular segments: 48×224/168=64; 132×189/252=99. Lower diagonal segments: 48×280/168=80; 132×315/252=165. These results follow by proportional triangles. Commentary local 120, p.92. They are segments at the perpendiculars, not the two crossing heights.

## LIL-195

Extend the diagonals to vertical lines at the outer base endpoints. The two वंश heights are 300×189/252=225 and 300×224/168=400. The previous crossed-pole calculation then yields the height 225×400/(225+400)=144. The base segments are 108 and 192. Verification: 400×108/300 = 225×192/300 =144. Both diagrams and software preserve the distinction between diagonal extensions and side extensions. Commentary local 121, p.92.

## LIL-196

**सम, परसंधि, हार:** choose one perpendicular as reference and equalize its corresponding foot offset to the other height. Using first offset 48 with first height 189 and second height 224 gives equalized offset 512/9. Add second offset 132 to get divisor 1700/9. Equivalent opposite normalization is also possible and shown in source prose; both must produce the same apex. This is repeated त्रैराशिक, not a trigonometric calculation.

## LIL-197

Multiply both equalized offsets by the base and divide by their sum to obtain base portions 1536/17 and 3564/17. Divide other height multiplied by base by same divisor to obtain the extended side apex height 6048/17. Their sum is 300. This apex is different from the diagonal intersection height 144.

## LIL-198

Multiply original sides by the full apex height and divide each by its original perpendicular. Extended side lengths 6240/17 and 7020/17. The arithmetic is a native proportion reconstruction. Verify the two squared side lengths by the right-triangle relation with apex height and base portions. Commentary pp.92–93 explicitly explains all these steps as proportional calculations. [Illustration](assets/suchi-construction.svg).

## LIL-199

The two textual circumference multipliers are 3927/1250 (सूक्ष्म) and 22/7 (स्थूल, व्यवहारयोग्य). Preserve both profiles. Divide by chosen multiplier for inverse diameter. The more precise adjective differs in the electronic edition's reported Sharma reading (सुसूक्ष्म); no change in constants. No modern circle constant is required for the calculations. Already implemented in `src/lilavati_math.py`; no duplicate routine added. Commentary p.94 confirms reversing multiplication and division for inverse diameter.

## LIL-200

Diameter 7 yields circumference 27489/1250 =21 1239/1250 under the first profile or 22 under the second. Circumference 22 yields inverse diameter 27500/3927=7 11/3927 or exactly 7 respectively. These two profiles remain separate; do not mix a forward result of one with the inverse of another. Computation exact.

## New supplementary commentary evidence (not a root locus)

See [Source report](S-ondemand-06.md#supplementary-circle-construction) for the early commentary's supplementary four-vertex circle rule, printed pp.93–94, p.56 in its supplementary verse numbering. For the prescribed special quadrilateral (25,39,60,52), radius squared 4225/4; half-diameter 65/2. The code deliberately exposes this in a separate commentary-named function. This is not a statement that arbitrary four-sided figures admit a circle through all vertices.

The 15 target loci are at working-review depth. LIL-187 alternative irrational roots are preserved as radicands/approximations rather than claimed as exact rational lengths. All new direct manuscript and independent Sanskrit proofreading gates remain open. Cross-text verification requires a separate batch; the root prose itself attributes a diagonal rule to Brahmagupta and earlier mathematicians but no new exact BSS passage is asserted here.
