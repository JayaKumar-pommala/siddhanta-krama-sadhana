# लीलावती — additional API

All new functions accept exact rational inputs except integer counts. See [root passages and examples](../research/LILAVATI_STUDY.md) and [documented implementation](../src/lilavati_procedures.py).

| Procedure | Source group | Formula | Example |
|---|---|---|---|
| `square_shift` | [parikarma 9](../research/LILAVATI_STUDY.md#lil-study-parikarma-9) | `(u+v)^2=u^2+2uv+v^2; n²=(n−e)(n+e)+e²` | 297²=294×300+9=88209. |
| `fraction_adjust` | [fractions 17–18](../research/LILAVATI_STUDY.md#lil-study-fractions-17-18) | `v=a/b; share=c/d; v_new=a(d+c)/(bd) with signed c` | A quarter increased by its third becomes 1/3; then increased by its half becomes 1/2. |
| `reverse_operations` | [reverse 23–24](../research/LILAVATI_STUDY.md#lil-study-reverse-23-24) | `v←v−a, v+a, v/a, va, √v, v² or v/(1+c/d), according to the forward operation` | Forward 5×3+2=17; square gives 289. Reverse 289→17→15→5. |
| `ishta_scale` | [ishta 25](../research/LILAVATI_STUDY.md#lil-study-ishta-25) | `x=x0 y/y0` | Trial 6 yields 15; observed 35 gives 6×35/15=14. |
| `square_difference_pair` | [sankramana 26](../research/LILAVATI_STUDY.md#lil-study-sankramana-26) | `s=(a²−b²)/d; a=(s+d)/2; b=(s−d)/2` | Original numerical example: difference 8, square difference 400 → sum 50 → 29 and 21. |
| `root_quantity_solutions` | [mulagunaka 31](../research/LILAVATI_STUDY.md#lil-study-mulagunaka-31) | `u²+cu=v; (u+c/2)²=v+c²/4; x=u²` | The adjacent example gives x+9√x=1240. Add (9/2)² to get 5041/4; its root is 71/2. Subtract 9/2 to get 31; x=961. |
| `inverse_proportion` | [proportion 33](../research/LILAVATI_STUDY.md#lil-study-proportion-33) | `f_new=f×i/p; inverse f_new=f×p/i` | Reference 7 measures gives 100 units; inverse with measure 5 gives 140 units. |
| `inverse_proportion` | [proportion 34](../research/LILAVATI_STUDY.md#lil-study-proportion-34) | `p f=i f_new` | 100 containers of capacity 7 hold the same quantity as 140 of capacity 5 (700 units). |
| `compound_proportion` | [proportion 35](../research/LILAVATI_STUDY.md#lil-study-proportion-35) | `f_new=f×Π(i/p)direct×Π(p/i)inverse` | The adjacent example: 5 interest units on 100 for one month; on 16 for twelve months gives 5×16/100×12=48/5. This is a proportional, not compound-interest, example. |
| `allocate_proportion` | [mishra unnumbered-after-36](../research/LILAVATI_STUDY.md#lil-study-mishra-unnumbered-after-36) | `s_i=T w_i/Σw` | Original example contributions 51, 68, 85 and total 300 give 75, 100, 125; gains are 24, 32, 40. |
| `filling_time` | [mishra 40](../research/LILAVATI_STUDY.md#lil-study-mishra-40) | `T=1/(Σ1/t_i)` | Rates 1,2,3,6 vessels per day sum to 12; combined time 1/12 day. |
| `alloy_ratio; allocate_proportion` | [suvarna 46](../research/LILAVATI_STUDY.md#lil-study-suvarna-46) | `w_low:w_high=(high−target):(target−low)` | Grades 10,16 with target 12 give 4:2; for total 30 choose 20 and 10. Weighted grade=(200+160)/30=12. |
| `accumulated_sums` | [shredhi 50](../research/LILAVATI_STUDY.md#lil-study-shredhi-50) | `S=n(n+1)/2; A=S(n+2)/3` | n=9 gives S=45 and A=165. A(n)−A(n−1)=S(n). |
| `right_triangle` | [kshetra 7](../research/LILAVATI_STUDY.md#lil-study-kshetra-7) | `(2pq)²+(p²−q²)²=(p²+q²)²` | p=3, q=2 gives sides 12,5,13. |
| `triangle_measure` | [kshetra 16–17](../research/LILAVATI_STUDY.md#lil-study-kshetra-16-17) | `x=(b²+l²−r²)/(2b); y=b−x; h²=l²−x²; area²=b²h²/4` | Base 14, other sides 13 and 15 → segments 5 and 9, altitude 12, area 84. UoH 165–167 includes the same example. |
| `No general quadrilateral area API; triangle_measure for triangle only.` | [kshetra 18–19](../research/LILAVATI_STUDY.md#lil-study-kshetra-18-19) | `Triangle: A²=s(s−a)(s−b)(s−c), derived with fourth side zero; general quadrilateral: underdetermined` | Four sides all 5: a square area 25, a rhombus with height 3 area 15. Both have identical side lengths; different diagonals and areas. |
| `approximate_chord` | [kshetra 47 (arc rule)](../research/LILAVATI_STUDY.md#lil-study-kshetra-47-arc-rule) | `P=a(C−a); chord=4DP/(5C²/4−P)` | Using the adjacent example scale C=18, D=240, a=1: P=17, denominator 388, numerator 16320, result 4080/97≈42.0619. At a=9 the chord is 240. |
| `excavation_volume` | [khata 50–51](../research/LILAVATI_STUDY.md#lil-study-khata-50-51) | `V=h[wl+uv+(w+u)(l+v)]/6` | Source example: top 10×12, bottom 5×6, depth 7 → 7(120+30+270)/6=490. Pointed 12×12, depth 9 gives 432. |
| `lamp_shadow` | [chaya unnumbered-before-59](../research/LILAVATI_STUDY.md#lil-study-chaya-unnumbered-before-59) | `s=h d/(H−h)` | Gnomon height 1, lamp height 7/2, separation 3: s=6/5 in the same unit. |
| `lamp_height` | [chaya 59](../research/LILAVATI_STUDY.md#lil-study-chaya-59) | `H=h+h d/s` | h=1, d=3, s=6/5 → H=7/2. |


## Additional implemented cycles

[All cycle formulas and native implementations](LILAVATI_CYCLE_FORMULAS.md) · [Public callable register](IMPLEMENTATION_REGISTER.md) · [Tests and validation](VALIDATION.md).
