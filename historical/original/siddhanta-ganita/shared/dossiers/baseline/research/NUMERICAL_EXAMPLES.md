# उदाहरणानि — Worked native numerical examples

[Research index](RESEARCH_INDEX.md) · [Sanskrit anthology](SANSKRIT_VERSES.md) · [Proofs](MATHEMATICAL_PROOFS.md) · [Algorithm register](NATIVE_ALGORITHMS.md)

These cases are selected, reproducible native arithmetic examples. They are not claims of observational accuracy, historical dates or a completed manuscript collation. The input values not given as textual constants are explicitly illustrative. All expected arithmetic is checked by [`tools/check_documentation_examples.py`](../tools/check_documentation_examples.py); the results are stored in [research_example_checks.json](../data/research_example_checks.json). Exact fractions are retained where possible. Finite square-root evaluations are checked to a declared tolerance.

## 1. Time and angle, SS 1.11–12, 1.28, AB 1.6

For three नाडी: 3×60=180 विनाडी, then 180×6=1080 प्राण. The specified uniform stellar rotation gives 1080 कला, or 18 भाग by the native subdivision. One turn: 12×30×60=21600 कला. For the stated time-angle procedure 720 प्राण/60=12 कालांश. These are distinct from the separate sunrise-based day count.

## 2. Sanskrit numeral and tabular values, AB 1.2, 1.12; SS 2.15–27

मखि=25+2×100=225; भखि=24+2×100=224; the first two cumulative values are 225 and 449. धकि=19+100=119. All 24 differences sum to 3438. The ordinary ordinate at A=3600 is 2978; at A=1800 it is 1719. Thus the complementary ordinate at 1800 is 2978 and the versed ordinate is 460. At A=2250 the versed ordinate is 3438−2728=710. The separate lexical question at SS 2.24 does not change this arithmetic.

## 3. Forward and inverse, SS 2.31–33

For A=1440, divide by 225 to get n=6 and r=90. Use 1315 and 1520; Δ=205. The addition 90×205/225=82 gives 1397. To recover the arc subtract 1315, multiply 82 by 225 and divide by 205; add 90 to 1350. For A=1000, n=4, r=100, Δ=215, J=890+100×215/225=8870/9. The versed computation uses 117 and 182 and yields 1313/9. Inverting J returns 1000. Signed J(7200)=2978 and K(7200)=−1719 by quadrant folding.

![Interpolation example](../assets/images/jya-interpolation.svg)

## 4. Circle and sagitta, AB 2.9–11, 2.17

For the exact illustrative circle R=5, V1=2,V2=8: J=√(2×8)=4 and K=3. For native scale R=3438, V1=1719, V2=5157: J=√8864883≈2977.395338; the tabular value at 3600 is 2978. Their distinction is preserved. The squared closure residual of the rounded pair is 3601. AB 2.10 gives C=62832 for D=20000; proportional radius at C=21600 is 216000000/62832≈3437.738732, rounded to 3438. The unrounded experimental recurrence gives endpoint 3375.407295 instead of the prescribed 3438; no correction is applied to force equality.

![Exact two-sagitta example](../assets/images/sagitta-proof.svg)

## 5. Cycle month and day counts, SS 1.34–39

Terrestrial days = 1582237828−4320000=1577917828. Lunar months=57753336−4320000=53433336. Solar months=12×4320000=51840000. Their difference=1593336. The lunar day count is 30×53433336=1603000080; subtract the terrestrial days to obtain 25082252. These are counts over the given युग; a per-date calendar algorithm is not established here.

## 6. Declination and day circle, SS 2.28, 2.60–63

At λ=1800, J=1719, so the declination ordinate is 1397×1719/3438=1397/2. This lies between 671 and 890. Inverse: 675+225×(698.5−671)/219=102675/146 कला. At λ=5400 the result is 1440 कला. With δ=1800, day-circle radius is 3438−460=2978. If C=300 and A=21600, day=10800+600=11400, night=10800−600=10200. The complete signed table-composition example for φ=1800, δ=1440 is in [spherical mathematics](SPHERICAL_MATHEMATICS.md); its exact rational sum is 21600.

## 7. Shadow and अक्ष, SS 3.8, 3.12–14, 3.20–22

Take g=12, s=9. H=√(144+81)=15. अक्षज्या=10314/5=2062.8; लम्बज्या=13752/5=2750.4. Inverse of the former gives 134985/61 कला for northward equinoctial noon shadow. For the separate noon-shadow prediction with φ=1800, δ=0: J=1719, K=2978; s=12×1719/2978=10314/1489, H=12×3438/2978=20628/1489. This uses the rounded table components rather than exact geometric closure.

![Shadow example](../assets/images/shadow-latitude.svg)

## 8. Local rising periods and visibility, SS 3.43–48, 9.5–9

Supply illustrative चरखण्ड (100,80,20). The first three durations are (1570,1715,1915); the next three are (1955,1875,1770). Reverse the six for the remaining signs. Total=21600. At the reference durations, start at मेष zero and advance by 1670 प्राण: the result is exactly 1800 कला. For Jupiter the stated threshold is 660 प्राण; the code reports equality as `boundary`. It does not assume a physical visibility forecast. The computed twelve-sign table at φ=1800 is in [rising and setting](RISING_AND_SETTING.md).

![Reference and local rising durations](../assets/images/local-rising-periods.svg)

## 9. Eclipse contact and अवनति, SS 4.10–13, 5.10–12

Supply diameters 30,50 and relative motion 720 कला/day. S=40,D=10. For x=0, outer half-duration 40×60/720=10/3 नाडी, inner half-duration 10×60/720=5/6. At x=6, inner root √(100−36)=8 gives 2/3 नाडी. At x=15 the linear ग्रास is 25 and inner contact does not exist. At x=41 there is no overlap. For the separate supplied दृक्क्षेप=1719 and relative motion 720, the three अवनति magnitudes are 24,1719/70,49/2 कला. Direction and actual local event calculation remain separate.

![Fixed contact geometry](../assets/images/eclipse-contacts.svg)

## 10. ग्रहगणित, SS 1.53–54, 2.38–39

With zero origin and elapsed one day, solar mean arc is 21600×4320000/1577917828=23328000000/394479457 कला. A full cycle returns any given normalized origin. A reverse node follows the negative revolution count. For illustrative anomaly A=1800 and endpoints e=30,o=40, j=1719, p=35. The scaled भुज component is 1719×35/360=1337/8; the first interpolation interval has slope 1, so its inverse arc is also 1337/8 कला. This is magnitude only; the correction sequence is not inferred.

## 11. Instruments and projection, SS 13.23, 6.2–3, 6.14–16

Five calibrated water-vessel sinkings give 5 नाडी, or 1800 प्राण. With diameters 30 and 50 and drawing scale 1, radii are 49,40,15. With scale 2, radii are **49,80,30**, since the first radius is fixed in अङ्गुल and the scale applies to the other two radii. For points (0,1),(1,0),(0,−1), the two perpendicular-bisector lines meet at (0,0); radius squared=1. These are the arithmetic subproblems, not a physical instrument test or full projection of an actual eclipse.

![Three reference circles](../assets/images/projection-circles.svg)

## Executable check

From the repository root:

```bash
python tools/check_documentation_examples.py
python -m unittest discover -s tests -v
```

The example script checks 45 arithmetic cases; the original unit suite remains separate. Modern reference comparisons are run independently by `python -m validation.compare`, not used to set the native expected results.
