# Formula register — सिद्धान्त गणित v1

Complete derivations, original Sanskrit verses, numerical ledgers and source witnesses: [129-locus Sanskrit anthology](../research/SANSKRIT_VERSES.md), [Sanskrit dossier](../research/SANSKRIT_TRIGONOMETRY.md). This register consolidates the equations used in the dossier and package; it does not claim modern symbolic notation is quoted verbatim in Sanskrit.

**Notation:** A, λ, δ in कला unless specified; n = table index; R = 3438; J = ज्या, K = कोटिज्या, V = उत्क्रमज्या / sagitta. P = प्राण, T = chosen day duration in seconds. θ in radians only for continuous geometry equations. Distinguish full central bow angle 2θ from tabular argument θ.

## Angular scale and time

![Rotation](../assets/images/prana-kala.png)

| Rule | Formula | Basis |
|---|---|---|
| विकला / कला | 1 कला = 60 विकला | SS 1.28 |
| भाग / कला | 1 भाग = 60 कला | SS 1.28 |
| राशि | 30 × 60 = 1800 कला | SS 1.28 |
| भगण | 12 × 1800 = 21600 कला = 1296000 विकला | SS 1.28 |
| Equal नक्षत्र sector | 21600 / 27 = 800 कला | Derived equal sector; not star extent |
| Quadrant | 21600 / 4 = 5400 कला | Derived |
| Step | 1800 / 8 = 225 कला; 5400 / 225 = 24 | SS 2.15–16 |
| Degree conversion | A = 60d; d = A/60 | Derived from SS 1.28 |
| Wrap | A mod 21600 | Engine |
| विनाडी | 6 प्राण | SS 1.11 |
| नाडी | 60 विनाडी = 360 प्राण | SS 1.11 |
| नाक्षत्र अहोरात्र | 60 नाडी = 21600 प्राण | SS 1.12 |
| Uniform rotation | angular increment in कला = P | AB 1.6; SS 1.11–12 |
| कालांश | D = P/60 | SS 9.5, specified rising-time interval |
| Explicit seconds | s = PT/21600; P = 21600s/T | Engine; T > 0 |

3438 प्राण at T=86400 gives 13752 s; T=86164.0905 gives about 13714.45 s. The first is nominal civil scaling, the second an illustrative sidereal scale, not an epoch-specific conversion.

## Circle and bow geometry

![Bow](../assets/images/dhanus-jya-shara.png)

| Rule | Formula | Basis |
|---|---|---|
| Circumference approximation | C/D = ((104×8)+62000)/20000 = 3.1416 | AB 2.10 |
| Radius from circumference | R = C/(2π); C=21600 ⇒ R≈3438 | Derived |
| π implied by rounded radius | π≈21600/(2×3438) | Derived |
| Modern radian equivalent | 21600/(2π)≈3437.74677 कला | Separate reference only |
| Full chord | AB = 2J | Geometry |
| Bow arc length | L = 2Rθ | Separate continuous-geometry comparison |
| Right triangle | J² + K² = R² | AB 2.17 |
| Sagitta | V = R − K | Derived |
| Complementary sagittas | V and 2R−V | AB 2.17 |
| Product of sagittas | J² = V(2R−V) | AB 2.17 |
| Half-chord from sagitta | J = √[V(2R−V)] | Derived |
| Sagitta from half-chord | V = R ± √(R²−J²) | Derived; minus minor arc, plus major |
| Stable minor branch | V = J²/(R+√(R²−J²)) | Derived computational form |
| Complementary geometry | K = √(R²−J²) for first quadrant | Derived |
| 30° sine | J(30°) = R/2 | AB 2.9 |
| Half-angle | J(θ/2) = √[R(R−K(θ))/2] | Derived |
| Rotation J | J(a+b) = [J(a)K(b)+K(a)J(b)]/R | Derived |
| Rotation K | K(a+b) = [K(a)K(b)−J(a)J(b)]/R | Derived |

![Radius](../assets/images/trijya-3438.png)

Exact geometric closure does not hold for every rounded textual node; e.g. 1719² + 2978² − 3438² = 3601. The geometric profile never overwrites the textual table.

## Tabular trigonometry and recurrence

![Quadrant](../assets/images/jya-24-table.png)

| Rule | Formula | Basis |
|---|---|---|
| Node argument | A[n] = 225n | SS 2.15–16 |
| First difference | d[n] = J[n] − J[n−1] | AB 1.12 |
| Cumulative reconstruction | J[n] = sum of d[1..n], J[0]=0 | AB 1.12 |
| Second-difference loss | d[n−1] − d[n] | Derived |
| Complementary node | K[n] = J[24−n] | SS 2.29–30 |
| Versed node | V[n] = R−J[24−n] | SS 2.22–27 |
| Recurrence initial values | J[0]=0, J[1]=d[1]=225 | SS 2.15–16 reconstruction |
| Recurrence increment | d[n+1] = d[n]−J[n]/225 | Same, research only |
| Recurrence cumulative | J[n+1] = J[n]+d[n+1] | Same |
| Equivalent recurrence | J[n+1] = 2J[n]−J[n−1]−J[n]/225 | Derived |
| Modern exact recurrence coefficient | 2(1−cos(π/48)) | Validation only |
| Interpolation cell | n=floor(A/225), r=A−225n | SS 2.31–32 |
| Forward | J(A)=J[n]+r(J[n+1]−J[n])/225 | SS 2.31–32 |
| Versed forward | V(A)=V[n]+r(V[n+1]−V[n])/225 | SS 2.32 |
| Inverse | A=225n+225(y−J[n])/(J[n+1]−J[n]) | SS 2.33 |
| Full-circle cosine | K(A)=J(5400−A) | Engine signed extension |
| Full-circle versed sine | V(A)=R−K(A) | Engine signed extension |

For A=5400 return J[24] directly; inverse endpoints ±R return ±5400. For signed full-circle sine, normalize a=A mod 21600 and fold:

| Interval | Result (Q = quadrantal lookup) |
|---|---|
| 0 ≤ a ≤ 5400 | Q(a) |
| 5400 < a ≤ 10800 | Q(10800−a) |
| 10800 < a ≤ 16200 | −Q(a−10800) |
| 16200 < a < 21600 | −Q(21600−a) |

## Declination and comparison

| Rule | Formula | Basis |
|---|---|---|
| Maximum declination sine | Jmax = 1397 | SS 2.28 |
| Ecliptic-point declination ordinate | Jδ = 1397 J(λ)/3438 | SS 2.28 |
| Declination angle | δ = inverse_jya(Jδ) | SS 2.28, 2.33 |
| Modern comparison | Jref(A)=3438 sin(πA/10800) | Validation only |
| Node or sampled error | Jnative−Jref; max absolute error | Validation only |

Example: J(1440)=1315+90(1520−1315)/225=1397. Inverse returns 1440. At λ=1800, Jδ=698.5 and δ≈11°43′15.2″. The equinoctial origin and zero ecliptic latitude assumptions are required.

## Complete tables

- [25-row canonical ledger including zero, all differences, complementary and versed sines, modern reference and residual](../research/SANSKRIT_TRIGONOMETRY.md#6-complete-numerical-ledger) · [CSV](../data/jya_ledger.csv)
- [All recurrence and geometry reconstruction nodes](../data/reconstruction.csv)
- [Sanskrit numerical discrepancies](../data/numeric_discrepancies.csv)
- [Validation results](../data/validation_report.json)


## Expanded mathematical astronomy — native formula register

Original Sanskrit, independent working translations, detailed explanations and witness qualifications: [ASTRONOMICAL_MATHEMATICS.md](../research/ASTRONOMICAL_MATHEMATICS.md). T = text rule; D = composition or derivation; E = engineering convention. The formulas below are arithmetic transcription of the cited procedures, not modern replacements. R=3438, J=ज्या, K=कोटिज्या, V=उत्क्रमज्या.

| Rule | Native arithmetic | Locus / status |
|---|---|---|
| Shadow hypotenuse | H=√(g²+s²) | SS 3.8 T |
| Equinoctial अक्षज्या | Rs/H | SS 3.13–14 T |
| Equinoctial लम्बज्या | Rg/H | SS 3.13–14 T |
| Noon shadow / hypotenuse | gJ(z)/K(z), gR/K(z), z=φ−δ in signed convention | SS 3.20–22 T/E |
| Day-circle radius | H=R−V(δ) | SS 2.60 T |
| क्षितिज्या | X=J(δ)B/12 | SS 2.61 T |
| चर | C=J⁻¹(RX/H) | SS 2.61–62 T |
| Day and night | A/2+2C, A/2−2C | SS 2.62–63 T/E |
| Local rising durations | e−c, reverse(e+c), then reverse first six | SS 3.44–45 T; received profile e=(1670,1795,1935) |
| Rising fraction | (remaining time / sign duration)×1800 कला | SS 3.46–48 T |
| Visibility threshold | abs(lagna interval in प्राण)/60 vs stated कालांश | SS 9.5–9 T; equality E |
| ग्रास | min(a,max(0,(a+b)/2−abs(x))) | SS 4.10–11 T/E |
| स्थित्यर्ध / विमर्दार्ध | 60√(((a±b)/2)²−x²)/v, when radicand nonnegative | SS 4.12–13 T |
| अवनति | Xv/(15R), X/70, 49X/R, separately | SS 5.10–11 T |
| Terrestrial cycle days | 1582237828−4320000=1577917828 | SS 1.34,39 T/D |
| Mean motion | (origin+21600*d*N/B) modulo 21600 | SS 1.53–54 T/E |
| Variable periphery | e+(o−e)abs(J)/R | SS 2.38 T |
| मान्द magnitude | J⁻¹(abs(J)*periphery/360) | SS 2.39 T |
| Calibrated water vessel | 60 sinkings = one अहोरात्र; 1 sinking = 1 नाडी | SS 13.23 T/D |
| Drawing circle radii | 49, (a+b)*scale/2, a*scale/2 | SS 6.2–3 T/E |
| Three-point path | intersect two perpendicular bisectors via squared-distance differences | SS 6.14–16 D |

The completed kernel boundaries and open work are listed in the [milestone ledger](../data/milestone_status.csv).


## Additional contextual rules (not implemented by this supplement)

| Rule | Native arithmetic or scope | Verse |
|---|---|---|
| Lunar months | 57753336−4320000=53433336 | [SS 1.35](../research/SANSKRIT_VERSES.md#ss-1-35) |
| Solar months | 12×4320000=51840000 | [SS 1.39](../research/SANSKRIT_VERSES.md#ss-1-39) |
| Intercalary month count | 53433336−51840000=1593336 | [SS 1.35, 1.38](../research/SANSKRIT_VERSES.md#ss-1-38) |
| Lunar day count | 30×53433336=1603000080 | [SS 1.37](../research/SANSKRIT_VERSES.md#ss-1-37) |
| Tithi-loss count | 1603000080−1577917828=25082252 | [SS 1.36–38](../research/SANSKRIT_VERSES.md#ss-1-36) |
| Body-specific अहोरात्र | 21600 + motion×rising_prana/1800; inputs to be established | [SS 2.59](../research/SANSKRIT_VERSES.md#ss-2-59) |
| Reference rising intervals | successive differences of the prescribed arcs; preceding 3.42 is required | [SS 3.43](../research/SANSKRIT_VERSES.md#ss-3-43) |
| Equatorial duration | 30 नाडी day and 30 नाडी night | [SS 12.56](../research/SANSKRIT_VERSES.md#ss-12-56) |
| Instrument ring construction | scale, directional offsets, star and horizon circles; construction audit required | [SS 13.3–15](../research/SANSKRIT_VERSES.md#ss-13-3) |

These cycle identities and contextual rules are documented, not promoted to new software APIs. See [verse inventory](../data/verse_inventory.csv) and [milestone status](../data/milestone_status.csv).

## Expanded research and proofs

See the [research index](../research/RESEARCH_INDEX.md), [mathematical proof register](../research/MATHEMATICAL_PROOFS.md), [checked examples](../research/NUMERICAL_EXAMPLES.md) and [algorithm register](../research/NATIVE_ALGORITHMS.md). The fixed वलन radius of 49 अङ्गुल in `projection_circles` is not rescaled; the scale applies only to the two apparent-diameter-derived radii.

## General mathematical rules (mathematics-first batch)

For the full Sanskrit, scope and derivation see [General mathematics corpus](../research/GENERAL_MATHEMATICS.md) and [API](GENERAL_MATH_API.md).

| Native operation | Formula / arithmetic realization | Basis |
|---|---|---|
| दशगुणस्थान | next place = 10 × previous | AB 2.2 |
| वर्ग, घन | a², a³ | AB 2.3 |
| वर्गमूल | increment 2bd+d², b=10r | AB 2.4 derived digit procedure |
| घनमूल | increment 3b²d+3bd²+d³ | AB 2.5 derived digit procedure |
| भिन्न सङ्कलित / व्यवकलित | (ad±bc)/bd | BSS 12.2 |
| भिन्न प्रत्युत्पन्न | ac/bd | BSS 12.3 |
| भिन्न भागहार | ad/bc, nonzero divisor | BSS 12.4 |
| धन–ऋण | signed arithmetic, ordinary nonzero divisor profile | BSS 18.30–35 |
| श्रेढी | n(a+(n−1)d/2) | AB 2.19 |
| वर्गचिति | n(n+1)(2n+1)/6 | AB 2.22 |
| घनचिति | [n(n+1)/2]² | AB 2.22 |
| संवर्ग | ((sum a)²−sum a²)/2 | AB 2.23 |
| two factors | t²=4P+D²; (t±D)/2 | AB 2.24 |
| त्रैराशिक | फल × इच्छा / प्रमाण | AB 2.26 |
| सङ्क्रमण | (S±D)/2 | BSS 18.36 |
| एकवर्णसमीकरण | (d−b)/(a−c) | BSS 18.43 first clause |
| rope diagonal | a²+b² (squared length) | BaudhSS 0.12 |
| द्विकरणी | a(1+1/3+1/12−1/408) | BaudhSS 1.12; ApastSS 1.6 |
| सूक्ष्मफल | product of four half-sum-minus-side factors (area squared); cyclic guard for quadrilateral | BSS 12.21 |

Zero-denominator textual rules are recorded independently, not overwritten by a software domain convention.


## Advanced native mathematics

[Root-text loci and explanations](../research/ADVANCED_MATHEMATICS.md). Symbols express source operations or separately labelled derivations.

| Rule | Formula / procedure | Source |
|---|---|---|
| Feasibility | g divides a,b,c for a x+c=b y | [कुट्टक](../research/KUTTAKA.md) |
| Quotient ascent | (u,v) → (q u+v,u), starting (C,0); parity sign and reduction | same |
| वर्गप्रकृति | x²−D y²=k | [चक्रवाल](../research/CHAKRAVALA.md) |
| भावना | (x u+D y v, x v+y u, k l) | same |
| Cyclic reduction | ((xm+Dy)/abs(k),(x+ym)/abs(k),(m²−D)/k) | same |
| करणी square | u+v ± root(4uv) | [करणी](../research/KARANI.md) |
| करणी inverse | (S±root(S²−C))/2 for cross radicand C | same |
| Arrangements | descending product, divided by repeated multiplicity products where applicable | [अङ्कपाश](../research/COMBINATORICS.md) |
| Unordered choices | descending product / ascending product; GSS OCR provisional | [गणितसारसङ्ग्रह](../research/GANITASARASANGRAHA.md) |
| उद्दिष्ट | one + successive doubled weights at L positions | [छन्दोगणित](../research/PROSODY_MATHEMATICS.md) |
| नष्ट | even row → L, halve; odd → G, add one and halve | same |
| सङ्ख्या | repeated doubling of one | same |
| गुणोत्तर | a(r^n−1)/(r−1), constant ratio case separately derived | [लीलावती](../research/LILAVATI_ADDITIONAL_MATH.md) |
| Inverse progression | a=S/n−(n−1)d/2 | same |
| Circle | C=d × ratio; separate profiles 3927/1250 and 22/7 | same |
| Globe | A=Cd/4, surface=4A, volume=surface×d/6 | same |
| Chord | c=2root(s(d−s)); d=c²/(4s)+s | same |
| Brick count | area×height / single brick volume | same |

## Additional independent लीलावती rules

[Detailed source passages, examples and domains](../research/LILAVATI_STUDY.md).

| Rule | Source | Formula |
|---|---|---|
| वर्ग — square by chosen offset | [parikarma 9](../research/LILAVATI_STUDY.md#lil-study-parikarma-9) | `(u+v)^2=u^2+2uv+v^2; n²=(n−e)(n+e)+e²` |
| भागानुबन्ध / भागापवाह | [fractions 17–18](../research/LILAVATI_STUDY.md#lil-study-fractions-17-18) | `v=a/b; share=c/d; v_new=a(d+c)/(bd) with signed c` |
| व्यस्तविधि — inverse operations | [reverse 23–24](../research/LILAVATI_STUDY.md#lil-study-reverse-23-24) | `v←v−a, v+a, v/a, va, √v, v² or v/(1+c/d), according to the forward operation` |
| इष्टकर्म — chosen trial | [ishta 25](../research/LILAVATI_STUDY.md#lil-study-ishta-25) | `x=x0 y/y0` |
| वर्गसंक्रमण — recover from differences | [sankramana 26](../research/LILAVATI_STUDY.md#lil-study-sankramana-26) | `s=(a²−b²)/d; a=(s+d)/2; b=(s−d)/2` |
| मूलगुणक — quantity and its root | [mulagunaka 31](../research/LILAVATI_STUDY.md#lil-study-mulagunaka-31) | `u²+cu=v; (u+c/2)²=v+c²/4; x=u²` |
| त्रैराशिक — three quantities | [proportion 33](../research/LILAVATI_STUDY.md#lil-study-proportion-33) | `f_new=f×i/p; inverse f_new=f×p/i` |
| व्यस्तत्रैराशिक — inverse proportion | [proportion 34](../research/LILAVATI_STUDY.md#lil-study-proportion-34) | `p f=i f_new` |
| पञ्चराशिकादि — compound proportion | [proportion 35](../research/LILAVATI_STUDY.md#lil-study-proportion-35) | `f_new=f×Π(i/p)direct×Π(p/i)inverse` |
| प्रक्षेपक — proportional allocation | [mishra unnumbered-after-36](../research/LILAVATI_STUDY.md#lil-study-mishra-unnumbered-after-36) | `s_i=T w_i/Σw` |
| वापीपरिपूर्ति — simultaneous filling | [mishra 40](../research/LILAVATI_STUDY.md#lil-study-mishra-40) | `T=1/(Σ1/t_i)` |
| सुवर्ण — mixing two grades | [suvarna 46](../research/LILAVATI_STUDY.md#lil-study-suvarna-46) | `w_low:w_high=(high−target):(target−low)` |
| सङ्कलितैक्य — sum of successive sums | [shredhi 50](../research/LILAVATI_STUDY.md#lil-study-shredhi-50) | `S=n(n+1)/2; A=S(n+2)/3` |
| जात्यत्रिभुज — construction of three sides | [kshetra 7](../research/LILAVATI_STUDY.md#lil-study-kshetra-7) | `(2pq)²+(p²−q²)²=(p²+q²)²` |
| आबाधा / लम्ब — triangle measurement | [kshetra 16–17](../research/LILAVATI_STUDY.md#lil-study-kshetra-16-17) | `x=(b²+l²−r²)/(2b); y=b−x; h²=l²−x²; area²=b²h²/4` |
| चतुर्भुज — limit of side-only area rules | [kshetra 18–19](../research/LILAVATI_STUDY.md#lil-study-kshetra-18-19) | `Triangle: A²=s(s−a)(s−b)(s−c), derived with fourth side zero; general quadrilateral: underdetermined` |
| स्थूलजीवा — direct approximate chord | [kshetra 47 (arc rule)](../research/LILAVATI_STUDY.md#lil-study-kshetra-47-arc-rule) | `P=a(C−a); chord=4DP/(5C²/4−P)` |
| खात — excavation and pointed volume | [khata 50–51](../research/LILAVATI_STUDY.md#lil-study-khata-50-51) | `V=h[wl+uv+(w+u)(l+v)]/6` |
| छाया — lamp shadow | [chaya unnumbered-before-59](../research/LILAVATI_STUDY.md#lil-study-chaya-unnumbered-before-59) | `s=h d/(H−h)` |
| दीपौच्च — recover lamp height | [chaya 59](../research/LILAVATI_STUDY.md#lil-study-chaya-59) | `H=h+h d/s` |


## लीलावती opening arithmetic supplement

See [loci 1–54](../research/lilavati/OPENING_LOCUS_AUDIT.md) for formulas, conditions and examples, including the independent multiplication layouts, reduced common-denominator operation and successive remainder calculation. Zero-denominator expressions are separately documented as textual forms.
