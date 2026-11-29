# लीलावती — Implemented formulas from manual cycles 01–07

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
