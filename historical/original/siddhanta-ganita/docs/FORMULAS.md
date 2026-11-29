# Formula register — सिद्धान्त गणित v1

Complete derivations, original Sanskrit verses, numerical ledgers and source witnesses: [Sanskrit anthology (194 root passage groups)](../research/SANSKRIT_VERSES.md), [Sanskrit dossier](../research/SANSKRIT_TRIGONOMETRY.md). This register consolidates the equations used in the dossier and package; it does not claim modern symbolic notation is quoted verbatim in Sanskrit.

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


---

## Integrated manual-cycle formulas (01–07)

The complete supplement below is also available as [LILAVATI_CYCLE_FORMULAS.md](LILAVATI_CYCLE_FORMULAS.md).

This supplement records the actual integrated arithmetic and preserves the distinction between root text, eligible supplementary commentary, and editorial derivation or domain restriction. Continuous locus numbering follows the worker dossiers. Exact expressions and approximations remain separate; no modern mathematical rule is adopted as textual authority. The original reports include worked examples, Sanskrit phrases, source links, and the unresolved variants. See [all cycle reports](../research/lilavati/RESEARCH_CYCLE_INDEX.md) and [public implementation register](IMPLEMENTATION_REGISTER.md).

## 01–02 · छायाव्यवहार and fractional arithmetic

[Cycle 01 shadow report](../shared/dossiers/lilavati-cycles/cycle-01-manual/B-manual-20261127.md) · [Cycle 02 report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md) · [Source](../src/lilavati_two_shadow.py) · [Tests](../tests/test_manual_shadow_cycles.py).

| Locus / rule | Native arithmetic realization | Callable / scope |
|---|---|---|
| 37–42 भिन्नपरिकर्म | Common denominator, addition/subtraction, product and divisor exchange | Existing fraction routines; see [general API](GENERAL_MATH_API.md) |
| 232–233 छायान्तर | `S=e√(1+4h²/(d²−e²)); s1=(S−d)/2; s2=(S+d)/2; K=Sd/e; k1=(K−e)/2; k2=(K+e)/2` | `shadow_pair`; d>e>0; nonnegative shadows, exact rational branch; h=12 in root, variable h derived |
| 234–238 छाया | `s=gb/(H−g); H=g+gb/s` | `lamp_shadow`, `lamp_height`; common units, lamp higher than gnomon |
| 239–240 दीपौच्च | `d=abs(s2−s1); T_i=t s_i/d; H=g T_i/s_i; b_i=T_i−s_i` | `two_shadow_height`; same ray and positive unequal shadows, t is tip separation |
| 45–47 शून्यपरिकर्म | Retained-multiplier sequence described in text/commentary | Textual profile only; no unrestricted zero-division API |
| 48–50 व्यस्तविधि | Reverse operations in reverse order | Existing `reverse_operations`; principal admissible branch, no unrestricted inverse |

![Two-shadow construction](../assets/images/two-shadow.svg)

Original examples: shadow pair `(7/2,45/2,25/2,51/2)` for differences 19,13; lamp height 156 for gnomon 12, shadows 8,12 and tip separation 52.

## 03 · वर्गकर्म and स्थिरकुट्टक

[Square constructions](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md) · [Integer procedures](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md) · [Square code](../src/lilavati_square_constructions.py) · [Integer code](../src/lilavati_kuttaka_variants.py) · [Tests](../tests/test_cycle03.py).

| Locus | Formula / operation | Callable / domain |
|---|---|---|
| 51–54 इष्टकर्म | `x=t v/f(t)` | Existing `ishta_scale`; only proportional procedure, nonzero f(t) |
| 60 | `a=(8t²−1)/(2t); b=a²/2+1` | `square_pair_first`; t>0, 8t²>1 |
| 61 | `a=1; b=t+1/(2t)` | `square_pair_second`; t>0 |
| 63 | `a=8t³; b=8t⁴+1` | `square_pair_third`; t>0 |
| 248–249 अपवर्तन | For reduced `Ax+C=By`, divide A,C by d, B,C/d by e; solve `(A/d)x'+C/(de)=(B/e)y'`; restore `x=e x', y=d y'`, normalize together | `pair_cancel`; common divisibility and selected cancellation profiles |
| 250 | `Ax−C=By` via `(B−x,A−y)` from positive offset solution | `complement_subtraction`; C≥0 |
| 252–255 | `C=sign(C)(qB+r)`; solve signed r, restore quotient by `sign(C)q` | `offset_reduction` |
| 257 | Unit-offset solution scaled by absolute reduced offset, then joint period reduction | `fixed_unit` |
| 256 | `(x,y)→(x+t B,y+t A)` with A,B reduced by common divisor | `shift_family` |

All three square constructions satisfy `b²±a²−1` rational-square conditions on the API domain. They are constructions, not a prime generator. Original integer equation `100x+90=63y` yields `(18,30)` through four cancellation routes.

![Cancellation paths](../assets/images/kuttaka-cancellation.svg)

## 04 · मूलगुणक, unit subdivisions and combined remainders

[Worker A](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md) · [Worker B](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md) · [Source audit](../shared/dossiers/lilavati-cycles/cycle-04/S-ondemand-04.md) · [Code](../src/lilavati_root_and_remainder.py) · [Tests](../tests/test_cycle04.py).

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 65–66 | `sx+c√x=v; u=√x; (u+c/(2s))²=v/s+c²/(4s²)` | `scaled_root_quantity`; s≠0; admissible rational roots; all-branches policy editorial |
| 74–76 | Extract whole part q; multiply remainder by next native subdivision radix; repeat | `source_unit_parts`; exact unit layouts, no modern conversions |
| 258 | Solve `factor*x−r=denominator*q` for each prescribed stage; carry x to next stage | `remainder_unfold`; editorial generic reconstruction, periods retained |
| 259–260 | `(a+b)x−(r+s)=m y`; test both `ax mod m=r` and `bx mod m=s` | `merged_remainder_candidates`; filtering is derived safeguard; summed equation alone may be insufficient |
| 261–270 | Products of successive counts; divide repeated multiplicity products; digit-sum count only when `S<n+9` | Existing [combinatorics](../src/combinatorics.py); boundary extension is validation only |

![Combined remainder candidates](../assets/images/combined-remainders.svg)
![Digit-sum boundary](../assets/images/digit-sum-bound.svg)
![Root construction](../assets/images/root-completion.svg)

Original examples: `7x/8−10√x=6` gives x=144; joint remainders 7 and 14 for multipliers 5 and 10 modulo 63 give x=14 modulo 63, rather than all candidates from the combined equation.

## 05 · Proportion, exchange and quadrilateral geometry

[Worker A](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md) · [Worker B](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md) · [Code](../src/lilavati_proportion_and_geometry.py) · [Tests](../tests/test_cycle05.py).

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 79–87 | `f×product(i/p)direct×product(p/i)inverse` | Existing `compound_proportion`; repeated त्रैराशिक |
| 88–89 | `q p b/(a r)` (quantity q, source price p per lot a, target price r per lot b) | `exchanged_quantity` |
| 90–91 | `M PT/(PT+It), M It/(PT+It)` | `split_principal_interest`; proportional accrual, not compounding |
| 92–93 | `w_i=P_i T_i/(I_i t_i); common=M/Σw; portions_i=common w_i` | `equal_interest_allocation`; positive rates and times |
| 178–180 | `p=(b²+l²−r²)/(2b); h²=l²−p²` | `triangle_components`; valid triangle; signed projection |
| 180–183 | `D₂²=(p−q)²+(h+k)²; A=b(h+k)/2` | `quadrilateral_diagonal_exact`; opposite-side triangles, rational heights; no generic side-only formula |
| 184–185 | `p,h²` from triangle on base b−t; diagonals² `(p+t)²+h²,(b−p)²+h²`; area² `((b+t)/2)²h²` | `parallel_side_geometry`; b>t>0 |

![Equal accrual](../assets/images/equal-interest.svg)
![Diagonal reconstruction](../assets/images/diagonal-77-85.svg)

Original examples: 1000 splits into 625 and 375; total 94 splits into 24,28,42 with equal accrual 42/5. Selected diagonal 77 yields second diagonal 85 and area 3234.

## 06 · Mixtures, gems, gold, and special quadrilateral / सूची construction

[Worker A](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md) · [Worker B](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md) · [Source audit](../shared/dossiers/lilavati-cycles/cycle-06/S-ondemand-06.md) · [Code](../src/lilavati_mixtures_and_constructions.py) · [Tests](../tests/test_cycle06.py).

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 94–95 | `T w_i/Σw` | `proportional_shares` |
| 98–100 | `c_i=p_i s_i/q_i; k=budget/Σc; quantities=k s_i; costs=k c_i` | `commodity_bundle` |
| 101–102 | `r_i=N_i−ng; p_i=K/r_i; final=K+gΣp_i` | `equal_gem_values`; positive residuals, K chosen or product of residuals |
| 103–104 | `m=Σm_i; P=Σm_i g_i; grade=P/m` | `gold_grade` |
| 103–105 | `m_final g_final=P` | `refined_gold`; idealized native mathematical model only |
| 106–107 | `g_unknown=((m+u)t−P)/u` | `unknown_gold_grade` |
| 108–109 | `m_unknown=(mt−P)/(g−t)` | `unknown_gold_mass`; g≠t |
| 110–111 | `w_low=k(high−target); w_high=k(target−low)` | `two_gold_weights`; positive scale, strictly interior target |
| 188 | `A=ab+cd; B=ad+bc; C=ac+bd; diagonal²=(BC/A,AC/B)` | `prescribed_diagonal_squares`; specially constructed configuration |
| 189–190 | Right triples `(p,q,h),(r,s,k)` → sides `(rh,pk,sh,qk)`, diagonals `(ps+qr,pr+qs)`, alternate hk | `constructed_quad_from_right_triangles` |
| Commentary p.56 (pp.93–94) | `R²=ABC/[(T−2a)(T−2b)(T−2c)(T−2d)]` | `commentary_circumradius_squared`; eligible commentary-only profile, not arbitrary quadrilateral |
| 193–194 | `P_i=b−o_i; lower_height_i=o_i h_(1−i)/P_(1−i); lower_diagonal_i=o_i D_(1−i)/P_(1−i)` | `sandhi_segments`; interior feet, verified right-triangle lengths |
| 195 | `p=bh/(b−u), q=bk/(b−v); z=pq/(p+q); base parts=(bz/q,bz/p)` | `diagonal_crossing` |
| 196–198 | `w=uk/h; den=w+v; z=bk/den; base parts=(bw/den,bv/den); lengths=(az/h,cz/k)` | `suchi_extension`; extension-apex geometry |

![Gem exchanges](../assets/images/gem-exchange.svg)
![सूची construction](../assets/images/suchi-construction.svg)

Original examples: gems (8,10,100,5) with K=96 produce values (24,16,1,96), equal holdings 233; four gold lots yield mass 20 and grade 12. Right triples (3,4,5) and (5,12,13) yield diagonals 56,63; supplementary circle radius 65/2. The textual interpolation reports and numeric variants are retained in the source audit, not silently resolved.

## 07 · Counting, accumulation, circle, sphere and inverse arc

[Worker A](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md) · [Worker B](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md) · [Code](../src/lilavati_series_and_circle.py) · [Tests](../tests/test_cycle07.py).

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 112–116 | `B₀=1; B_r=B_(r−1)(n−r+1)/r` | `selection_row`; all-light at zero, nonempty applications exclude it |
| 117–118 | `S=n(n+1)/2; T=S(n+2)/3` | `accumulated_sums`; zero boundary derived |
| 119–126 | Existing sums of squares/cubes; `L=a+(n−1)d; M=(a+L)/2; total=nM` and reverse rules | Existing `series`, `lilavati_math` |
| 199–203 | `C/D=3927/1250` or `22/7`; `area=CD/4; surface=CD; volume=CD²/6` | Existing `circle_measures`; separate textual profiles |
| 203 | `area=D²×3927/5000` or `D²×11/14`; rough volume `D³/2+(D³/2)/21=11D³/21` | `alternate_area_and_volume`; rough volume independent of area profile |
| 204 | `s=D/2−√[(D²−J²)/4]` | `minor_sagitta`; full chord J, exact Karani representation |
| 206–209 | `side=D×N/120000`; N=(103923,84853,70534,60000,52055,45922,41031) | `polygon_side`; 3–9 sides only |
| 210 | `P=a(C−a); J=4DP/(5C²/4−P)` | Existing `approximate_chord`; full chord; स्थूल |
| 212 | `P=(5C²/4)J/(4D+J); a=C/2−√(C²/4−P)` | `approximate_minor_arc`; inverse of same approximate model; exact symbolic root, no hidden rounding |
| 214–216 | `V=mean(lengths) mean(widths) mean(depths)` | `sampled_excavation_volume`; native estimate, not exact theorem for arbitrary terrain |

![Counting and accumulated sums](../assets/images/selection-and-sums.svg)
![Polygon coefficient profile](../assets/images/polygon-coefficients.svg)
![Forward and inverse chord](../assets/images/circle-arc.svg)

The transmitted seventh chord 226 remains independent from the normalized and rounded-length calculations; do not overwrite the source table. The direct approximate arc and chord rules invert one another for unrounded inputs in their stated domain.

## 08 · Inverse accumulation, four-pāda counts, perpendicular geometry and solid measures

[Full Sanskrit dossier](../research/lilavati/LILAVATI_CYCLE_08.md) · [Early commentary/source audit](../shared/dossiers/lilavati-cycles/cycle-08/S-ondemand-08.md) · [Code](../src/lilavati_progression_and_solids.py) · [Tests](../tests/test_cycle08.py).

| Locus | Native operations and domain | Callable |
|---|---|---|
| 127 | `d=(S/n−a)/((n−1)/2)`; n>1 | Existing `progression_increment` |
| 128–129 | `Q=2dS+(d/2−a)^2; n=(√Q−a+d/2)/d`; positive a,d,S, exact positive integer n | `progression_count` |
| 130–132 | Odd decrement records multiplication, even halving records square; reverse marker execution produces P; `a(P−1)/(r−1)`, r≠1 | Existing `geometric_power`, `geometric_sum`; r=1 separate derived case |
| 131 | Native denomination ratios 16,16,4,20 from niṣka down to varāṭaka | Existing `source_unit_parts` |
| 133–134 | `m=2^n` through native power; counts `(m,m²−m,m⁴−m²)` for stated four-pāda model | `metre_class_counts` |
| 135–136 | `K²=B²+C²`, `C²=K²−B²`, `B²=K²−C²`; positive perpendicular sides | `right_side_root` (exact Karani) |
| 214–216 | Mean of measurements separately, multiply three equalized dimensions | Existing `sampled_excavation_volume` (estimation) |
| 217–218 | `h[wl+uv+(w+u)(l+v)]/6` for corresponding linear dimensions of parallel rectangular sections | Existing `excavation_volume` |
| 217,219 | `V_uniform=Ah; V_pointed=Ah/3` for similar linearly tapering sections | `pointed_excavation` |
| 220–222 | `V=LWH; v=bl×bw×bh/24³; N=V/v; courses=24H/bh` (structure in hasta, bricks in angula) | `brick_course_measure`, volume quotient, not tiling guarantee |

Original examples: 80 yojanas in seven terms starting at 2 gives increment 22/7. For 360 dramma, start 3, increment 2: count 18. The geometric examples yield 2,147,483,646 and 2186. Eight syllabic positions per pāda yield 256, 65,280 and 4,294,901,760 formal patterns. The original tapered excavation gives 490 cubic hastas; square pointed volume 432; circular pointed profiles 1309/10 and 2750/21. Structure 8×5×3 hastas and brick 18×12×3 angulas: volume 120, individual volume 3/64, number 2560, courses 24.

![Inverse progression](../assets/images/progression-count-18.svg)
![Metre classes](../assets/images/metre-classes.svg)
![Excavation areas](../assets/images/excavation-sections.svg)
![Brick courses](../assets/images/brick-courses.svg)

**Evidence boundary:** Commentary pp.74–77 and 98 inspected; reported variants preserved, independent manuscript/proofreading gates remain open. No modern constants or procedures used to replace native calculations.

## Status

Every callable newly supplied by cycles 01–08 is present in the root `src/` directory, with its test files. Existing implementations remain unchanged. See [validation](VALIDATION.md). The formula register is comprehensive for the accessible software snapshot, not a claim that all original Sanskrit rules or examples have been discovered, implemented or collated. The latest scheduled coordinator's underlying artifacts are unavailable and have not been reconstructed from its summary.


## 09 · Derived number theory

[Full proof and source dossier](../research/PRIME_NUMBER_RESEARCH.md). Modular गुण–वर्ग retains the remainder after each operation; `x²−1=(x−1)(x+1)` and mutual division extract factors from nontrivial unit roots. The exact common-product predicate `gcd(N,P(floor√N))=1` classifies primes. If the divisor equals N, search the first nonunit prefix to recover a proper factor. These are derived, not quoted Sanskrit prime algorithms.


## 10 · Derived factor constructions

[Source foundation, proofs, exact domains and measured results](../research/PRIME_FACTOR_CONSTRUCTIONS.md). Store grouped products of ordinary candidates coprime to 30 through the square bound; separately test 2,3,5; descend by common divisors when necessary. For composite n with least prime factor p, `C(n,p) mod n = n/p`, and all earlier selection remainders vanish. Square-difference search steps by 2 with residual update `4a+4`; apply square residues modulo 64,63,65. For cyclic state `x²−ny²=k`, proper gcd(n,x) or gcd(n,abs(k)) recovers a factor; final unit solution checked separately. All combinations and filters are derived, not quotations.

![Grouped product](../assets/images/prime-candidate-tree.svg)


## Cycle 11 — 2–3–5 and square-block products

[Research, proof and benchmarks](../research/PRIME_SQUARE_BLOCKS.md) · [Implementation](../src/prime_square_screen.py). For x=30k+15, q=x², the product of the eight coprime-to-30 residues of a full interval is `(q−196)(q−64)(q−16)(q−4)`. Exact block tree tested through 1 crore; 143 integrated tests passed. Derived mathematics, no historical gate promotions.


## Cycle 12 — Combined square-block products

[Proof, bounds and benchmarks](../research/PRIME_GROUP_PRODUCTS.md). For m consecutive blocks starting at k, x=30k+15m. Pair each coprime-to-30 candidate with its reflection across x; 4m factors `x²−d²` give the full product. The nonoverlapping group row is a degree-8m polynomial, so after 8m+1 initial samples it can be extended with 8m additions per group. Derived mathematics; the full square-root divisor coverage remains required.


## Cycle 13 — Compact शेष products

[Exact proof and benchmarks](../research/PRIME_MODULAR_PRODUCTS.md) · [Implementation](../src/prime_modular_products.py). `gcd(N,P)=gcd(N,P mod N)` because subtracting a multiple of N preserves common divisors. For paired factor `T=(X²−d²) mod N`, update `R←RT mod N`; each residue multiplication is below N². Advance the centre and square modulo N; the degree-8m finite-difference row also works modulo composite N with no division. Stream batches, recover factors via common divisor or replay, clip at floor sqrt(N). Worst-case candidate coverage unchanged. Derived mathematics, not a historical Sanskrit prime algorithm.

![Compact modular product](../assets/images/prime-modular-stream.svg)


## Cycle 14 — Shared polynomial evaluation (derived software)

[Proof and limitations](../research/PRIME_MULTIPOINT_PRODUCTS.md) · [Implementation](../src/prime_multipoint_products.py). Define F(Q)=∏(Q−d²). Evaluate F at all complete group centre squares by a monic remainder tree: for each node M=∏(Q−Qᵢ), replace F by F mod M; at a leaf the constant is F(Qᵢ). Reversal of a monic divisor yields constant coefficient 1; reciprocal doubling g←g(2−fg) is valid modulo N without division. Choose m≈sqrt(B/120), B=floor sqrt(N), balancing degree 4m and B/(30m) evaluation points. Exact common-divisor extraction and clipped tail still required; polynomial work and packed-integer costs not counted as single scalar operations. Not an original Sanskrit primality rule.

![Shared polynomial tree](../assets/images/prime-multipoint-tree.svg)


## Cycle 15 — Direct combined product (derived comparison/experiment)

[Proof and validation](../research/PRIME_COMBINED_RESULTANT.md). With H(Q)=∏(Q−Qj), monic, `Res(H,F)=∏F(Qj)`. For degrees a≥b>0, remainder R of degree r and unit c=lc(B), `Res(A,B)=(-1)^(ab)c^(a−r)Res(B,R)`. Check gcd(c,N) before inversion; nonunit supplies proper factor. Include exact clipped tail and gcd; gcd=N requires localization. Aggregate control retains separately evaluated group residues and computes one gcd. No historical attribution, no universal performance advantage.


## Cycle 16 — Modern classification profile (not original Sanskrit rules)

[Proofs and exact bounds](../research/PRIME_CLASSIFICATION.md). Bounded MR: n−1=2^s d, evaluate a^d mod n and repeated squares; published bases guarantee exact results below exclusive bound 3317044064679887385961981. Pocklington: factored F|n−1, F²>n, each prime q|F has witness a^(n−1)=1 mod n and gcd(a^((n−1)/q)−1,n)=1. Lucas–Lehmer for prime exponent p: M=2^p−1, s₀=4, sᵢ₊₁=(sᵢ²−2) mod M, s_(p−2)=0 iff prime (p odd). Odd-only sieve for consecutive ranges. All are modern comparison/engineering profiles; no historical attribution.


## Cycle 17 — Modern exact proofs (not Sanskrit source rules)

[Detailed proof and scope](../research/PRIME_PROOFS.md). Segmented odd sieve begins each strike at max(p²,ceil(L/p)p), adjusted to odd. Recursive Pocklington proves q factors of F|n−1; if F²>n the witness conditions prove prime. If F³>n, a composite must be (1+aF)(1+bF); with R=(n−1)/F, t,s=divmod(R,F), positive integral roots of X²−sX+t are necessary. Exclude those roots to prove primality. Construct certified n=2kq+1<q² with a previously verified q and a valid witness. Separate modern profile.


## Cycle 19 — Compiled arithmetic, no new mathematical criterion

[Same Cycle 14 formulas and native compiler port](../research/PRIME_NATIVE_GMP_COMPARISON.md). Carry-free packing uses 64-bit-word aligned slots of sufficient width; integer convolution is performed by GMP and reduced exactly. The modern bounded MR algorithm is a separate backend.


## Cycle 20 — Two-sided order certificates (modern/derived)

[Full proof and examples](../research/PRIME_DUAL_CERTIFICATES.md). Pair product `(x,y)*(u,v)=(xu+D yv,xv+yu) mod N` preserves the multiplicative norm `x²−D y²`. Verified factors `F−|N−1` and `F+|N+1` and order witnesses force every prime divisor p into `p≡1 mod F−` and `p≡±1 mod F+`; check the resulting at most two residue classes modulo `lcm(F−,F+)` up to the square-root boundary. Budget exhaustion is inconclusive. The full conditions and proof are in the dossier.

## Cycle 21 — Norm-one trace acceleration (modern profile)

[Proof and benchmarks](../research/PRIME_TRACE_CERTIFICATES.md). For norm-one alpha=x+yT, `V_k=alpha^k+alpha^(−k)`, `t=2x`; `V_0=2`, `V_1=t`, `V_2k=V_k²−2`, `V_2k+1=V_k V_k+1−t`, `V_2k+2=V_k+1²−2`, all modulo N. With N odd and gcd(D,N)=1, trace 2 modulo a prime divisor p implies both coordinates equal the identity mod p; the plus witness tests `V_(N+1)=2 mod N`, `gcd(V_((N+1)/q)−2,N)=1`, together with all Cycle 20 factor and exclusion conditions. Two modular products per exponent bit; no assertion of historical novelty. Optional GMP trace and full-pair control, global rho evaluation cap and batched GCD preparation.

## Cycle 22 — Modern elliptic-curve proof profile

[Theorem, source references and benchmark](../research/PRIME_ELLIPTIC_CERTIFICATES.md). A finite point P on a nonsingular curve modulo N with [q]P=O and certified prime q>(ceil(N^(1/4))+1)² proves N prime by Hasse and reduction to every prime divisor. Candidate order generation uses checked CM norm equations and small-factor stripping. No historical Sanskrit theorem attribution.


## Cycle 23 — Modern elliptic arithmetic

[Projective coordinates, class polynomials and bounded certificate construction](../research/PRIME_EXPANDED_ELLIPTIC.md). Modern profile only.

## Siddhanta Cakra SC-11: hybrid proof-path relations

Modern proof conditions, organized by independently derived chart search; not Sanskrit primality theorems. [SC-11 dossier](../shared/dossiers/siddhanta-cakra/cycle-11/README.md).

| Rule | Formula / condition | Implementation |
|---|---|---|
| Shared preparation | `(P mod AB) mod A = P mod A` | SC03 existing tree |
| Neighbor proof | `F divides n−1`, prime-power order witnesses, `F²>n` or verified cubic-bound exclusion | `hybrid_prime`, `verify_hybrid` |
| Dual proof | `p ≡ 1 (mod F−)`, `p ≡ ±1 (mod F+)`; exclude all remaining small divisor residues after order verification | Same mixed verifier |
| Elliptic proof | Certified `q>(ceil(n^(1/4))+1)²`, finite point and `qP=O` on nonsingular curve with guarded operations | Same mixed verifier |
| Modular square root | Verify `r² ≡ a (mod n)`; Tonelli–Shanks search acceleration only | `NativeCurveSearch` |

## SC-14 — Dynamic chart relations

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-14/README.md). `s=min(r,T−r)` preserves Euclidean descent terminal for T>4; `G=gcd(P,product(H_i))`, `g_i=gcd(G,H_i)` preserves supported factors. `G_q=gcd(P,q²−1)` supplies both neighbor supports. Negative Jacobi symbol excludes roots, not primes.

## SC-15 — Transformational chart relations

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-15/README.md). `(u,v)=(a+b,a−b)`, inverse `(a,b)=((u+v)/2,(u−v)/2)` for odd modulus. Signed square-class rows compose by parity; if `product(s_i)=s f²` and `gcd(f,n)=1`, `r=product(r_i)/f mod n` is a verified root of s. Transposed neighbor support `G=gcd(P,product(q_i²−1))`, `gcd(gcd(G,q_i²−1),q_i±1)`.

## SC-16–17 — Relationship and reverse chart

[SC16](../shared/dossiers/siddhanta-cakra/cycle-16/README.md): `|D|=s f²`, `4N=t²+s w²`, `f divides w`. [SC17](../shared/dossiers/siddhanta-cakra/cycle-17/README.md): `H=floor(sqrt(4N))`, `ceil((N+1-H)/q) ≤ k ≤ floor((N+1+H)/q)`, `M=kq`, `t=abs(N+1-M)`, `Z=4N-t²`. For q above the existing bound, at most four multiples. These are search proposals, not proof.

## SC-18 — Direct determination

[Full derivations](../shared/dossiers/siddhanta-cakra/cycle-18/README.md): `gcd(n,P_B)=1` with all primes <=B proves prime for `B<n<=B²`; `gcd(r,W)=gcd(W−r,W)` compresses the wheel. For odd prime p and `D=x²−1`, `c=2(x+1)`, `alpha=x+sqrt(D)`, `V_k=alpha^k+alpha^(−k)`, `V_((p−(D/p))/2)=2(c/p) mod p`. Candidate failure of the necessary Jacobi/trace congruence proves composite, success above coverage is not sufficient. Existing SC binary recurrence; no historical attribution.

## SC-19 — महाचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-19/README.md): `S=7429*899`, `gcd(n,S)=1 iff gcd(n,7429)=gcd(n,899)=1`; canonical residue `min(r,M−r)`. `k=2^s*d`, trace recurrence `V_(2j)=V_j²−2`, prime-field predecessor states `0→−2→2→2`, `±2→2`. Necessary only beyond exact coverage.

## SC-20 — सूक्ष्मचक्र

[Micro-chart derivations](../shared/dossiers/siddhanta-cakra/cycle-20/README.md). For odd n, gcd(n,30030)=gcd(n,15015). For M|L, `(n mod L) mod M = n mod M`. For n coprime to 840, characters of 2,3,5,7 depend on `n mod 840`; for x=2..8, D=x²−1 and c=2(x+1) factor over those primes. First eligible direction and sign can therefore be looked up by one residue. A fused modulus lcm(30030,840)=120120 shares exclusion and direction. All are equivalent reorganizations of the SC19 conditions, not new primality guarantees.

## SC-21 — गतिचक्र

[Adaptive chart dossier](../shared/dossiers/siddhanta-cakra/cycle-21/README.md). `gcd(n,1517*2021*190747)=1` is equivalent to coprimality with each component, covering primes 37 through 61. Odd squares satisfy `n mod 8=1`, so other odd residue positions need no square check. If P and T are existing power and trace conditions, `P ∧ T = T ∧ P`; for fixed positive costs cP,cT and pass probabilities a,b, expected costs are cP+a*cT versus cT+b*cP. The live ordering heuristic observes only existing SC results and cannot weaken either predicate. Above B², passing remains a candidate, not an exact proof.

## SC-22 — त्रिकालचक्र

[Successive state dossier](../shared/dossiers/siddhanta-cakra/cycle-22/README.md). For odd prime n, e=(n−1)/2, 2^e ≡ ε mod n with ε=+1 for n mod 8 in {1,7}, −1 otherwise. Decompose e=2^s d. If A_i+1=A_i²≡1, A_i must be ±1. Explicit state checks are only needed beyond the signed endpoint when n mod 8=1. These necessary conditions strengthen screening, not universal proof.

## SC-23 — लयचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-23/README.md). For v=V_j, V_(3j)=v³−3v, V_(5j)=v⁵−5v³+5v. For sign s=±1, V_(3j)−2s=(v−2s)(v+s)² and V_(5j)−2s=(v−2s)(v²+s v−1)². The prime-field predecessor condition is necessary, not a general primality proof.

## SC-24 — समन्वयचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-24/README.md). The existing indices e=(n−1)/2 and f=(n+1)/2 are consecutive. For n coprime to 3, exactly one index is divisible by 3. One residue modulo 840 supplies the rhythm schedule and the existing direction lookup. For v=V_j and s=±1, V_(7j)−2s=(v−2s)(v³+s v²−2v−s)². Over a prime field at least one displayed factor must vanish. This supplies a necessary predecessor condition, not universal primality. No cross-modulus arithmetic states shared.

## SC-25 — एकीकृतचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-25/README.md). LCM(15015,840)=120120; one odd residue code supplies eligibility and direction/rhythm. Odd bounded bitmap marks multiples from p² for p≤1000, exact through one million; no change to B² guarantee.

## SC-26 — बहुचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-26/README.md). For verified `N_i=A+i*d`, if p does not divide d, the excluded positions satisfy `i ≡ -A*d^(-1) (mod p)`. Otherwise all or no positions are divisible by p. `gcd(A,d)` divides every member; positive members larger than a common divisor >1 are composite. For `840|d`, all members share a direction code. No cross-modulus power or trace state is reused. Candidate status beyond B² is unchanged.

## SC-27 — संक्षेपचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-27/README.md). Exact leading V states; for reduced a,b<n the high word of ab<n, so exact word division is safe.

## SC-28 — मूलचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-28/README.md). A negative power state at d*2^i (d odd) implies 2^(i+1)|p-1 for all prime p|n. A negative trace endpoint at even (n+1)/2 implies 2^v2(n+1)|p±1. Strict square bounds yield exact primality in those special cases. Joint norm/trace formulas apply only at documented residue positions.

## SC-29 — व्यापकचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-29/README.md). From verified power and norm-one trace order factors A and B, all prime divisors satisfy p≡1 (mod A), p≡±1 (mod B). If neither CRT class intersects [2,floor(sqrt(n))], n is prime. Shared witness states use V_(ij)(t)=V_j(V_i(t)). Smooth factors alone are not order witnesses; fallback remains candidate.

## SC-30 — अभेदचक्र

Verified A|N−1, B|N+1 imply p=1 or N mod lcm(A,B,2) for odd prime p|N. Existing trace states 2,−2,−1,1,0 and V²=3 give orders 1,2,3,6,4,12 of the powered norm-one element under the existing small-divisor and unit-discriminant conditions. See [SC-30 dossier](../shared/dossiers/siddhanta-cakra/cycle-30/README.md).

## SC-31 — सममितिचक्र

For verified SC30 supports, M=lcm(A,B,2), r=n mod M, r²=1 mod M. All proper divisors lie in {1,r}. If r≠1, complementary factors occupy opposite classes; if r=1, both occupy class 1. If a0,b0 are the first permitted nontrivial factors, a0*b0>n gives exact primality. See [derivations](../shared/dossiers/siddhanta-cakra/cycle-31/README.md).

## SC-32 — पूर्णसंयुक्तचक्र

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-32/README.md): for E=N±1 and R the product of distinct unresolved prime factors, z=2^(E/R) or V_(E/R)(t), then compose with R/l to obtain the full witness exponent E/l. Resolved 2 and eligible rhythm factors need no repeat witness.

## SC-32-R — Exact rank chart

For next prime p, update C(v) by subtracting C(floor(v/p))−C(p−1) when v≥p². The remaining count is pi(x) after rows through sqrt(x); exact rank inversion then recovers P(N). See [rank dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank/README.md).

## SC-32-R2 — Rank compression

After initial wheel includes 2, odd divisor rows preserve odd high denominators; low even positions map to preceding odd positions for v≥3. Exact local rank correction uses the difference N−pi(x) and complete small-divisor support in a bounded interval. See [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2/README.md).

## SC-32-R2-V1 — Wheel closure

For gcd(i,W)=gcd(p,W)=1, gcd(ip,W)=1. Count wheel primes separately; remaining low counts are constant between wheel survivors. [Dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v1/README.md).

## SC-32-R2-V2

I(2k+1)=I(2k+2) for even wheel modulus. Invariant map extends only at new root high-water; counting states still rebuilt. [Dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v2/README.md).

## SC-32-R2-V3

[Derivation](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v3/README.md). At divisor row p, all successive denominators up to floor((x/p)/v_q) sharing wheel predecessor q receive the same correction. Low-row states can be reused within a common root prefix.

## SC-32-R2-V4

Completed high cells give pi(floor(x/v_i)) after applicable wheel primes are restored. Chart-derived spacing interpolation proposes next probes only. [Derivation](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v4/README.md).

## SC-32-R2-V5

Empirical Chebyshev polynomial of normalized log rank schedules an exact count, never establishes primality or rank. [Derivation and provenance](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v5/README.md).

## SC-32-R2-V6

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v6/README.md). High cell d only read by divisor rows q dividing d; after its last possible reader it can be retired, preserving the final count and required anchor. Exact reciprocal division and 32-bit modular count lifting within x<=10^11.

## SC-32-R2-V7

[Derivation](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v7/README.md). After q²>r=floor(sqrt(x)), ordinary live high destinations d>q have d*q>r. Evaluate needed future high sources by sums of final low counts minus the arithmetic progression of preceding prime ranks. Preserve the two output anchors.

## SC-32-R2-V8

[Derivation](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v8/README.md). R_(Wp)(v)=R_W(v)-R_W(floor(v/p)) for p coprime to W. Odd-residue bit masks and word prefix counts give exact periodic rank; wheel primes restored separately.

## SC-32-R2-V9

[Virtual multi-row derivation](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v9/README.md): inclusion-exclusion over additional prime factors of a virtual wheel; exact quotient closure; bounded prefix acceleration.

## SC-32-R2-V10

[Derivation](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v10/README.md). Adjacent p,q with q<p²: combine two high updates with overlap C(floor(y/(pq)))-b_p when y>=p²q. Shared tail floor(floor(x/(pq))/h)=floor(x/(hpq)).

## SC-32-R2-V11

[Derivations](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v11/README.md). Small chart uses fixed wheel rank coordinates and exact recurrence. For final low states, D[i]=lo[map[i]] replaces dependent source reads.

## SC-32-R2-V12

A high denominator h becomes dead after its last possible consumer (a divisor row p dividing h). For the primary-only count, the second output anchor can be omitted; fallback must restart a valid full count. See [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v12/README.md).

## SC-32-R2-V13

[Symmetric late correction](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v13/README.md): interchange the finite triple sum, count the symmetric half of the p,k>q region twice minus the diagonal, separately count k=q.
