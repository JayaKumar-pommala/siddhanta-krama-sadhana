# Implementation register — all public callables

Generated from the actual integrated source modules, with signatures, original docstrings, research context and source line links. Counts exclude private helper functions and data classes without public methods. This index is not evidence that every callable has an individual test or fully collated Sanskrit source. Source-specific contracts, approximations and editorial extensions remain as documented.

[Formula register](FORMULAS.md) · [Research index](../research/RESEARCH_INDEX.md) · [Validation](VALIDATION.md)

## `__init__`

[Source module](../src/__init__.py) · [Research context](../README.md)

Siddhanta Ganita v1: source-profiled native astronomical arithmetic.

Public API uses exact rational values except explicitly labelled Decimal
geometry. See the linked Sanskrit dossier for verse evidence and limits.
No external ephemeris or modern trigonometric function is imported here.

Related test files (module name present in file): see full suite; no individual test-file association asserted.

## `__main__`

[Source module](../src/__main__.py) · [Research context](../README.md)

Dependency-free CLI for reproducible native calculations.

Run `python -m src --help` from the repository root. Values
are passed as exact decimal/rational strings. Results include exact
fractions and a display decimal; the display is not a rounding policy.
The SS declination operation always uses SS, regardless of other profiles.

Related test files (module name present in file): [test_advanced_math.py](../tests/test_advanced_math.py) · [test_cycle04.py](../tests/test_cycle04.py) · [test_lilavati_opening.py](../tests/test_lilavati_opening.py) · [test_lilavati_procedures.py](../tests/test_lilavati_procedures.py) · [test_native.py](../tests/test_native.py)

### `main`

[Implementation lines 15–51](../src/__main__.py#L15-L51)

```python
main()
```

Parse a single operation, select a textual profile, print value/units.

## `algebra`

[Source module](../src/algebra.py) · [Research context](../research/ALGEBRA.md)

बीजगणित foundations — AB 2.24, 2.26, 2.28; BSS 18.43 first clause.

These small equation-solving kernels are not a full बीजगणित or कुट्टक
implementation. Exact rational representations preserve native arithmetic;
no modern symbolic solver is used. Root-taking is exposed as a squared
quantity when its exact rational root does not exist.

Related test files (module name present in file): [test_general_math.py](../tests/test_general_math.py)

### `rule_of_three`

[Implementation lines 12–14](../src/algebra.py#L12-L14)

```python
rule_of_three(pramana, phala, iccha)
```

AB 2.26: इच्छाफल = फल × इच्छा / प्रमाण; nonzero प्रमाण required.

### `sum_difference`

[Implementation lines 17–23](../src/algebra.py#L17-L23)

```python
sum_difference(total, difference)
```

BSS 18.36 first clause: half the sum augmented/diminished by difference.

Return ordered pair (x,y) satisfying x+y=total and x-y=difference.

### `product_difference`

[Implementation lines 26–38](../src/algebra.py#L26-L38)

```python
product_difference(product, difference)
```

AB 2.24: root of four times product plus squared difference, then halves.

Exact rational magnitude solution when product and difference are
nonnegative and the radicand has a rational square root. Raises if
an irrational root would be necessary; does not round secretly.

### `linear_equal`

[Implementation lines 41–49](../src/algebra.py#L41-L49)

```python
linear_equal(a, b, c, d)
```

BSS 18.43 first clause: reverse constant difference / unknown difference.

Solve a*x+b=c*x+d for a != c. Equal coefficients are classified as
indeterminate or inconsistent by explicit exceptions, not divided by 0.

## `arithmetic`

[Source module](../src/arithmetic.py) · [Research context](../research/ARITHMETIC.md)

अङ्कगणित / संख्या / भिन्नगणित: source-led elementary arithmetic.

Aryabhatiya (AB) 2.2 supplies decimal positional scaling; AB 2.3 defines
square and cube. Brahmasphutasiddhanta (BSS) 12.2–4 supplies the product
of denominators and cross-multiplication rules for fractions. BSS 18.30–35
supplies signed arithmetic (धन, ऋण, ख). See research/GENERAL_MATHEMATICS.md
for original Sanskrit, independent translations and witness qualifications.

Python integers and Fraction are representations, not historical claims.
Inputs to the raw fraction operations are integer pairs with positive
nonzero denominators. Results intentionally retain the source's unreduced
product denominator; reduce with Fraction only when the caller chooses.
Zero-denominator statements in BSS 18.34–35 are documented separately and
are not coerced into executable ordinary rational arithmetic.

Related test files (module name present in file): [test_cycle03.py](../tests/test_cycle03.py) · [test_cycle05.py](../tests/test_cycle05.py) · [test_cycle07.py](../tests/test_cycle07.py) · [test_general_math.py](../tests/test_general_math.py) · [test_lilavati_opening.py](../tests/test_lilavati_opening.py) · [test_native.py](../tests/test_native.py)

### `place_value`

[Implementation lines 19–34](../src/arithmetic.py#L19-L34)

```python
place_value(digits)
```

AB 2.2: fold a nonempty sequence of decimal digits, most significant first.

Each new place multiplies the preceding value by ten. E.g. [3,0,7] -> 307.
Reject noninteger digits, including bool, and values outside 0..9.

### `square`

[Implementation lines 37–39](../src/arithmetic.py#L37-L39)

```python
square(n)
```

AB 2.3: सदृशद्वयस्य संवर्गः, product of two equal quantities.

### `cube`

[Implementation lines 42–44](../src/arithmetic.py#L42-L44)

```python
cube(n)
```

AB 2.3: सदृशत्रयसंवर्गः, product of three equal quantities.

### `fraction_add`

[Implementation lines 54–62](../src/arithmetic.py#L54-L62)

```python
fraction_add(left, right, subtract=False)
```

BSS 12.2: cross-multiply, then add or subtract numerators.

Returns (ad ± bc, bd) for a/b and c/d, without cancelling factors.
Example: (1,3) + (1,4) -> (7,12). Negative numerators extend the
representation using the separate signed-number rules.

### `fraction_multiply`

[Implementation lines 65–68](../src/arithmetic.py#L65-L68)

```python
fraction_multiply(left, right)
```

BSS 12.3: multiply numerators and denominators separately.

### `fraction_divide`

[Implementation lines 71–80](../src/arithmetic.py#L71-L80)

```python
fraction_divide(left, right)
```

BSS 12.4: invert divisor, then multiply; positive denominator invariant.

Division by zero is outside this executable rational domain. Example:
(2,3)/(4,5) -> (10,12), not automatically reduced to (5,6).

### `signed_operation`

[Implementation lines 83–96](../src/arithmetic.py#L83-L96)

```python
signed_operation(a, b, op)
```

BSS 18.30–34: धन/ऋण/ख operations in the nonzero-divisor domain.

Accept integers or Fraction. Addition/subtraction preserve sign; product
sign follows the source rules. Division returns an exact Fraction and
raises for divisor zero, a software-domain guard rather than emendation.

## `astronomy_math`

[Source module](../src/astronomy_math.py) · [Research context](../research/ASTRONOMICAL_MATHEMATICS.md)

Selected source-led astronomical kernels beyond the original ज्या library.

The Sanskrit rule map, translations and worked cases are in
research/ASTRONOMICAL_MATHEMATICS.md. This module uses the existing canonical
ज्या interpolant, exact rational arithmetic and Decimal square roots only.
No ephemeris, modern trigonometric function, civil-date epoch or modern
coordinate transform is used. These are bounded mathematical operations,
not a complete predictive astronomy system. Signed coordinates and explicit
input domains are engineering conventions. Each function states its locus.

Related test files (module name present in file): [test_astronomy_math.py](../tests/test_astronomy_math.py)

### `shadow_triangle`

[Implementation lines 32–42](../src/astronomy_math.py#L32-L42)

```python
shadow_triangle(gnomon, shadow)
```

SS 3.8: कर्ण = square root of शङ्कु² + छाया².

Both lengths must use the same arbitrary unit, conventionally अङ्गुल.
Positive gnomon, nonnegative shadow. Returns exact/decimal length.
Does not account for instrument tilt, terrain or observational error.

### `equinox_latitude`

[Implementation lines 45–56](../src/astronomy_math.py#L45-L56)

```python
equinox_latitude(gnomon, signed_shadow)
```

SS 3.12–14: equinoctial noon shadow yields अक्षज्या and लम्बज्या.

Positive signed shadow denotes northward shadow, hence northern अक्ष.
Returns (latitude in कला, अक्षज्या, लम्बज्या), with exact or finite
decimal-derived Fraction ordinates. Use equinoctial noon only.
No geographical datum or external coordinate system is assumed.

### `noon_shadow`

[Implementation lines 59–73](../src/astronomy_math.py#L59-L73)

```python
noon_shadow(latitude, declination, gnomon=12)
```

SS 3.20–22: noon नत = अक्ष−क्रान्ति with signed directions.

Returns (signed shadow, positive hypotenuse) in gnomon units. Uses
scaled ज्या and कोटिज्या: S=g J(z)/K(z), H=g R/K(z).
Rejects a noon Sun on or below the horizon; no observation predicted.

### `day_circle`

[Implementation lines 76–81](../src/astronomy_math.py#L76-L81)

```python
day_circle(declination)
```

SS 2.60: day-circle radius = त्रिज्या−उत्क्रमज्या(क्रान्ति).

### Class `DayNight`

Duration in प्राण; state labels distinguish ordinary and polar regimes.
[Class definition](../src/astronomy_math.py#L85-L89)

### `day_night`

[Implementation lines 92–120](../src/astronomy_math.py#L92-L120)

```python
day_night(latitude, declination, ahoratra=21600)
```

SS 2.60–63: चर via क्षितिज्या and day-circle radius.

Signed northern latitude/declination positive. With equinoctial shadow
B=12 J(अक्ष)/K(अक्ष), X=J(क्रान्ति) B/12, char=J^-1(R X/K(क्रान्ति)).
Add/subtract twice the चर arc (as प्राण) to the supplied half-day. The default 21600 is a fixed-cycle
test, not a complete moving-body अहोरात्र calculation (SS 2.59).
Polar saturation is a documented derived boundary convention; a point
lying continuously on the horizon is rejected as indeterminate.

### `rising_periods`

[Implementation lines 123–140](../src/astronomy_math.py#L123-L140)

```python
rising_periods(char_quadrants)
```

SS 3.43–45: local उदयासवः from three successive चरखण्ड.

Inputs are three signed increments C(30), C(60)−C(30), C(90)−C(60)
in प्राण, supplied by caller. Textual लङ्कोदय 1670,1795,1935. Return
12 durations from मेष to मीन, summing to 21600. Reject nonpositive
durations: this linear scheme is not valid in polar non-rising cases.

### `rising_advance`

[Implementation lines 143–162](../src/astronomy_math.py#L143-L162)

```python
rising_advance(start, elapsed_prana, periods)
```

SS 3.46–48: consume remaining राशि rising times, interpolate final arc.

start is a longitude in कला; elapsed is signed प्राण measured relative
to that rising point. periods must contain 12 positive durations whose
sum is 21600. Negative motion is handled by inverting a cumulative
time-coordinate (derived engineering extension of the stated rule).
Returns normalized longitude; no sunrise or civil-date calculation.

### Class `EclipseGeometry`

Fixed-geometry ग्रहण: linear obscuration, not an obscured area fraction.
[Class definition](../src/astronomy_math.py#L166-L171)

### `eclipse_geometry`

[Implementation lines 174–201](../src/astronomy_math.py#L174-L201)

```python
eclipse_geometry(grahya, grahaka, viksepa, relative_daily_motion)
```

SS 4.10–13: ग्रहण eligibility, ग्रास and half-durations.

Inputs: positive apparent diameters in कला, signed विक्षेप in कला,
positive relative daily motion in कला/day. The outer and inner
distances are sqrt(((D1±D2)/2)^2−b^2); time = distance*60/motion
in नाडी. Fixed supplied geometry only: no iteration (4.14–15),
conjunction search, size calculation, or local solar correction.
Grasp is a linear extent clipped to the obscured body's diameter.
Inner duration may be None for partial; containment is distinguished
from totality when the obscuring disc is smaller.

### `solar_nati`

[Implementation lines 204–215](../src/astronomy_math.py#L204-L215)

```python
solar_nati(drkksepa, mean_relative_daily_motion)
```

SS 5.10–11: magnitude of अवनति in कला, three stated alternatives.

Signed direction is NOT inferred here (SS 5.12 requires middle-ज्या
direction). Inputs: दृक्क्षेप scaled ordinate, mean daily difference in
कला/day. Returns ordered tuple (primary, /70 approximation, *49/R).
Alternatives are deliberately not averaged or silently reconciled.

### `mean_position`

[Implementation lines 227–234](../src/astronomy_math.py#L227-L234)

```python
mean_position(body, elapsed_days, origin=0)
```

SS 1.53–54: स्वभगण × द्युगण / कुवासर, converted to कला.

Elapsed days are counted from the caller's declared model origin; the
origin in कला is explicit. No civil epoch or absolute historic date is
provided. Return mean position modulo 21600. Not a corrected ग्रह.

### `manda_magnitude`

[Implementation lines 237–250](../src/astronomy_math.py#L237-L250)

```python
manda_magnitude(anomaly, even_periphery, odd_periphery)
```

SS 2.38–39: periphery interpolation and मान्द correction magnitude.

Peripheries are in भाग out of 360. Caller supplies witness-specific
values; no silent profile selection. Use folded भुजज्या magnitude to
interpolate from even endpoint to odd endpoint. The inverse ज्या
yields the arc in कला. Sign, sequence and epoch are separate tasks.

### `water_clock_nadi`

[Implementation lines 253–262](../src/astronomy_math.py#L253-L262)

```python
water_clock_nadi(sink_count)
```

SS 13.23: 60 sinkings per अहोरात्र; one sinking = one नाडी.

Ideal calibrated instrument, count only; no hydraulic construction,
vessel aperture size, or physical calibration asserted.

### `projection_circles`

[Implementation lines 265–276](../src/astronomy_math.py#L265-L276)

```python
projection_circles(grahya, grahaka, scale=1)
```

SS 6.2–3: वलन, समास, ग्राह्य drawing circle radii.

The fixed वलन drawing radius is 7² = 49 अङ्गुल. scale converts
angular diameter units to drawing lengths, applied to the other two
radii only. Returns (49, समास radius, ग्राह्य radius). This is the
initial geometric construction, not a completed directional परिलेख.

### `local_rising_periods`

[Implementation lines 279–293](../src/astronomy_math.py#L279-L293)

```python
local_rising_periods(latitude)
```

SS 2.60–63 + 3.43–45: derive three चर increments from the native
declinations of 30, 60, 90 भाग, then compute local राशि durations.
Uses the fixed 21600 cycle and rejects non-rising/polar boundaries.
Composition of two textual procedures, not an extra quoted formula.

### `visibility_threshold`

[Implementation lines 296–310](../src/astronomy_math.py#L296-L310)

```python
visibility_threshold(body, branch=None)
```

SS 9.6–8: textual कालांश thresholds, returned in कला.

Venus: 8 for western setting/eastern rising (larger apparent body),
10 for eastern setting/western rising (smaller). Mercury: 12 for
retrograde, 14 for swift/direct. These are rule thresholds, NOT a
physical naked-eye visibility forecast. Unknown branch is rejected.

### `visibility_by_kalamsa`

[Implementation lines 313–323](../src/astronomy_math.py#L313-L323)

```python
visibility_by_kalamsa(body, interval_prana, branch=None)
```

SS 9.5–9: compare magnitude of supplied लग्नान्तरप्राण.

The numerical correspondence gives कला equal to interval प्राण;
source कालांश is that interval divided by 60. Equality is recorded
as boundary instead of inventing a visible/not-visible decision.
The upstream दृक्कर्म and sunrise/sunset lagna are NOT calculated.

### `three_point_circle`

[Implementation lines 326–347](../src/astronomy_math.py#L326-L347)

```python
three_point_circle(points)
```

SS 6.14–16: three marked विक्षेप points, intersect two मत्स्य lines.

Algebraic realization of the perpendicular-bisector construction,
not a verbatim coordinate formula. Inputs three planar drawing points
(same length units); returns center x, y, and squared radius, exact
Fractions. Collinear/coincident points have no unique finite circle.
Does not decide contact orientation or physical eclipse conditions.

## `chakravala`

[Source module](../src/chakravala.py) · [Research context](../research/CHAKRAVALA.md)

वर्गप्रकृति, भावना and चक्रवाल — बीजगणित 70–75 (segmented witness).

State (x,y,k) denotes ज्येष्ठ, ह्रस्व, क्षेप with x²-D*y²=k. Positive
nonsquare integer प्रकृति D only.  Each cycle solves the prescribed
कुट्टक (y*m+x divisible by |k|); the candidate minimizing |m²-D| is
selected in that residue class.  The division by |k| and composition
identities are an explicit algebraic realization of the source. This
bounded implementation stops at k=±1; at -1 it applies भावना to the
same pair. The textual shortcuts for ±2 and ±4 are not implemented.
A step limit or repeated state raises, never returns a guessed solution.

Related test files (module name present in file): [test_advanced_math.py](../tests/test_advanced_math.py)

### Class `State`

(Data structure; consult source.)
[Class definition](../src/chakravala.py#L18-L21)

### Class `CycleResult`

(Data structure; consult source.)
[Class definition](../src/chakravala.py#L24-L28)

### `bhavana`

[Implementation lines 31–35](../src/chakravala.py#L31-L35)

```python
bhavana(D: int, p: State, q: State) -> State
```

वज्राभ्यास composition: multiply the क्षेप values, preserving identity.

### `chakravala`

[Implementation lines 38–73](../src/chakravala.py#L38-L73)

```python
chakravala(D: int, max_steps: int=1000) -> CycleResult
```

Run the cyclic method; ties use the smaller nonnegative multiplier.

The initial square is the first integer square above D; the closest
allowed m below and above sqrt(D) exhaust the minimum candidates
because m² is monotone for nonnegative m. No floating point is used.
k=−1 is composed with itself. This is not a claim of global minimality
or termination for all starting states.

## `combinatorics`

[Source module](../src/combinatorics.py) · [Research context](../research/COMBINATORICS.md)

अङ्कपाश and प्रस्तारयोगभेद — counting using successive products.

लीलावती 76–79 (part 2 witness) distinguishes fixed digit permutations,
repeated digits, arrangements from a larger inventory, and restricted
positive digit sums. गणितसारसङ्ग्रह, मिश्रकव्यवहार 218 (OCR provisional)
gives ascending/descending product rows for unordered choices. The
implementation of choice_count is a transparent working interpretation
also supported by the separate वृत्तरत्नाकर counting construction.
No built-in factorial, combinations or permutations in production.

Related test files (module name present in file): [test_advanced_math.py](../tests/test_advanced_math.py) · [test_cycle04.py](../tests/test_cycle04.py)

### `product_row`

[Implementation lines 17–21](../src/combinatorics.py#L17-L21)

```python
product_row(n)
```

Product of successive integers from one to n; empty product one.

### `arrangement_count`

[Implementation lines 23–29](../src/combinatorics.py#L23-L29)

```python
arrangement_count(n, r)
```

Descending product of r different objects drawn from n.

### `choice_count`

[Implementation lines 31–33](../src/combinatorics.py#L31-L33)

```python
choice_count(n, r)
```

Unordered selections: descending numerator / ascending denominator.

### `fixed_digit_count`

[Implementation lines 35–42](../src/combinatorics.py#L35-L42)

```python
fixed_digit_count(digits)
```

Distinct fixed-width digit arrangements; leading zero is not allowed here.

### `fixed_digit_sum`

[Implementation lines 44–50](../src/combinatorics.py#L44-L50)

```python
fixed_digit_sum(digits)
```

Sum over all distinct arrangements via equal occupancy of each place.

### `positive_digit_sum_count`

[Implementation lines 52–62](../src/combinatorics.py#L52-L62)

```python
positive_digit_sum_count(total, places)
```

लीलावती 78–79 restricted positive decimal digits, total < places+9.

Outside the stated bound no extrapolation is accepted. A total below
places is impossible; total=places+9 is also outside this profile.

## `declination`

[Source module](../src/declination.py) · [Research context](../research/SPHERICAL_MATHEMATICS.md)

सूर्यसिद्धान्त 2.28: ecliptic-point declination (क्रान्ति).

The Sanskrit numerical expression सप्तरन्ध्रगुणेन्दवः encodes 1397.
This is a literal source constant, not an epoch-dependent modern
obliquity. Input longitude is referred to the equinoctial origin; a
sidereal longitude requires a separate coordinate transformation. Bodies
with nonzero ecliptic latitude require additional source-specific rules.
This is not a complete planetary, sunrise or eclipse model.

Related test files (module name present in file): see full suite; no individual test-file association asserted.

### `declination_ss`

[Implementation lines 18–25](../src/declination.py#L18-L25)

```python
declination_ss(equinoctial_longitude_kala: Number)
```

Return δ=J⁻¹(1397*J(λ)/3438) in signed कला, SS profile only.

Uses exact fractions and the canonical SS interpolant, so λ=5400
returns 1440 kala (24°) and λ=16200 returns −1440. At λ=1800,
the intermediate ordinate is 1397/2, not a rounded integer.

## `geometry`

[Source module](../src/geometry.py) · [Research context](../research/CIRCULAR_GEOMETRY.md)

Separate square-root geometry profile, derived from AB 2.9, 2.11, 2.17.

For half-angle θ, half-chord J, complementary length K, sagitta V and
radius R: J²+K²=R², V=R−K, J²=V(2R−V). Unlike rounded textual nodes,
these identities describe exact geometry. Square roots are evaluated with
Decimal at caller-selected precision; irrational results are approximate.
The canonical integer table is not adjusted to enforce geometric closure.
No sine/cosine functions are used, even for geometric reconstruction.

Related test files (module name present in file): [test_native.py](../tests/test_native.py)

### `jya_from_sagitta`

[Implementation lines 25–36](../src/geometry.py#L25-L36)

```python
jya_from_sagitta(sagitta: Number, precision=50)
```

Compute nonnegative J=sqrt(V*(2R−V)); accepts 0≤V≤2R.

Minor and major arcs may share a half-chord; no angular branch inferred.
Decimal precision controls evaluation, not historical table rounding.

### `sagitta_from_jya`

[Implementation lines 39–51](../src/geometry.py#L39-L51)

```python
sagitta_from_jya(ordinate: Number, *, major=False, precision=50)
```

Return R−sqrt(R²−J²) (minor) or R+sqrt(...) (major), |J|≤R.

The minor expression is rationalized to avoid cancellation near zero.
`major=True` explicitly selects the other sagitta; signs of J are lost.

### `half_angle_jya`

[Implementation lines 54–65](../src/geometry.py#L54-L65)

```python
half_angle_jya(koti: Number, precision=50)
```

Derived J(θ/2)=sqrt(R*(R−K(θ))/2), assuming θ in [0°,180°].

Caller supplies the complementary ordinate K, not an angle. A rounded
tabular input propagates its error; use geometric components instead.

### `rotate_components`

[Implementation lines 68–76](../src/geometry.py#L68-L76)

```python
rotate_components(j_a: Number, k_a: Number, j_b: Number, k_b: Number)
```

Derived plane rotation: (Ja*Kb+Ka*Jb, Ka*Kb−Ja*Jb)/R.

Return exact fractions for the given inputs. This is not quoted as a
separate Sanskrit algorithm; if the inputs are rounded, exact rational
arithmetic does not restore their original geometric accuracy.

### `geometric_table`

[Implementation lines 79–104](../src/geometry.py#L79-L104)

```python
geometric_table(precision=50)
```

Generate 25 geometric nodes without modern trig (research only).

Start at J(30°)=R/2 from the 60° full chord. Halve 30° three times
using square roots to obtain the 3°45′ step. Iterate the rotation
formulas through 90°. Extra working digits reduce cumulative error;
return Decimal nodes rounded to requested precision, never integers
fitted to the source table. Zero and radius are exact mathematical
boundaries, not evidence of historical construction method.

## `jya`

[Source module](../src/jya.py) · [Research context](../research/TRIGONOMETRY.md)

Exact piecewise-linear native trigonometry (SS 2.29–33).

Input: angular कला, not radians or degrees. Output: Fraction scaled
ordinates on radius R=3438, not dimensionless sines. The textual table is
fixed independently of modern sine. Linear interpolation and symmetry
extend it to signed full-circle arguments, including multiple turns.
No rounding is applied. This makes inverse round-trips exact for the
interpolant, not for the physical sine. Near the maximum the inverse is
ill-conditioned relative to physical measurements.

Related test files (module name present in file): [test_native.py](../tests/test_native.py)

### `quadrant_lookup`

[Implementation lines 27–33](../src/jya.py#L27-L33)

```python
quadrant_lookup(arc_kala: Number, profile: TableProfile=SS)
```

SS 2.31–32: J[n] + r*(J[n+1]−J[n])/225, n=floor(A/225).

Valid domain is 0≤A≤5400. The last node is handled separately to avoid
reading past the table. Example: A=1440 gives 1315+90*205/225=1397.

### `jya`

[Implementation lines 36–51](../src/jya.py#L36-L51)

```python
jya(arc_kala: Number, profile: TableProfile=SS)
```

Signed full-circle ज्या using quadrant folding; periodic in 21600 kala.

[0,5400]: +J(A); (5400,10800]: +J(10800−A);
(10800,16200]: −J(A−10800); (16200,21600): −J(21600−A).
This engine sign convention must not replace source-specific signs of
planetary corrections. Example: jya(-1800) == -1719.

### `koti_jya`

[Implementation lines 54–56](../src/jya.py#L54-L56)

```python
koti_jya(arc_kala: Number, profile: TableProfile=SS)
```

Complementary signed sine K(A)=J(5400−A), SS 2.29–30.

### `utkrama_jya`

[Implementation lines 59–65](../src/jya.py#L59-L65)

```python
utkrama_jya(arc_kala: Number, profile: TableProfile=SS)
```

Versed sine V(A)=R−K(A), range [0,6876]; SS 2.22–27, 2.32.

The full-circle extension is an explicit engine convention. The
original table covers only the quadrant. At 180° the value is 6876.

### `quadrant_versed_lookup`

[Implementation lines 68–70](../src/jya.py#L68-L70)

```python
quadrant_versed_lookup(arc_kala: Number, profile: TableProfile=SS)
```

Independently interpolate the complementary versed table (SS 2.32).

### `inverse_jya`

[Implementation lines 73–90](../src/jya.py#L73-L90)

```python
inverse_jya(value: Number, profile: TableProfile=SS)
```

SS 2.33: recover principal arc in [-5400,5400] kala.

Find n with J[n]≤|y|<J[n+1] by binary search, then compute
A=225*n+225*(|y|−J[n])/(J[n+1]−J[n]). Apply sign of y.
Reject out-of-range input rather than clipping; ±3438 are explicit
endpoints. Other arcs with the same sine require quadrant context.

## `karani`

[Source module](../src/karani.py) · [Research context](../research/KARANI.md)

करणी — exact signed root quantities, बीजगणित 34 and 41–42.

A signed root is represented by (sign, nonnegative rational radicand),
not a floating point value. Two-root addition/subtraction is combined into
one signed root only when the cross-product root is rational; otherwise
both terms are retained. Rationality is tested by native वर्गमूल extraction
of numerator and denominator. The inverse square rule is restricted to
rational constant plus/minus one root. It returns exact rational radicands
or an explicit error; this is not a universal symbolic simplifier.

Related test files (module name present in file): [test_advanced_math.py](../tests/test_advanced_math.py) · [test_cycle03.py](../tests/test_cycle03.py) · [test_cycle07.py](../tests/test_cycle07.py)

### `rational_root`

[Implementation lines 16–22](../src/karani.py#L16-L22)

```python
rational_root(value: Fraction) -> Optional[Fraction]
```

Exact rational square root, or None when unavailable.

### Class `Karani`

sign * root(radicand); zero normalized to positive sign.
[Class definition](../src/karani.py#L25-L49)

### `Karani.negated`

[Implementation lines 37–39](../src/karani.py#L37-L39)

```python
Karani.negated(self)
```

Change the sign, leaving the root quantity intact.

### `Karani.multiply`

[Implementation lines 41–43](../src/karani.py#L41-L43)

```python
Karani.multiply(self, other)
```

Multiply radicands and combine signs.

### `Karani.divide`

[Implementation lines 45–49](../src/karani.py#L45-L49)

```python
Karani.divide(self, other)
```

Divide radicands; zero divisor excluded from executable domain.

### `add_roots`

[Implementation lines 52–59](../src/karani.py#L52-L59)

```python
add_roots(a: Karani, b: Karani) -> Tuple[Karani, ...]
```

बीज 34: return one root if cross term rational, otherwise two terms.

### `square_pair`

[Implementation lines 62–64](../src/karani.py#L62-L64)

```python
square_pair(a: Karani, b: Karani) -> Tuple[Fraction, Karani]
```

Return rational part and signed root cross term of (a+b)^2.

### `root_of_binomial_square`

[Implementation lines 67–78](../src/karani.py#L67-L78)

```python
root_of_binomial_square(constant, cross: Karani) -> Tuple[Karani, Karani]
```

बीज 41–42: inverse of square_pair in its rational-radicand domain.

Solve u+v=constant, 4uv=cross.radicand. For the negative cross term,
choose the smaller root negative to represent the nonnegative result.

## `kuttaka`

[Source module](../src/kuttaka.py) · [Research context](../research/KUTTAKA.md)

कुट्टक — mutual division and vallī reconstruction.

Source: लीलावती, कुट्टक 63–67 (electronic witness).  The executable domain is positive
integer भाज्य and हार, signed क्षेप.  The source's divisibility gate,
quotient stack, multiplication/addition ascent and parity reversal are
retained.  Return a least nonnegative गुण and its exact लब्धि, with the
full family obtained by adding reduced हार and भाज्य respectively.
No external solver, modular inverse, or modern number theory routine.

Related test files (module name present in file): [test_advanced_math.py](../tests/test_advanced_math.py) · [test_cycle03.py](../tests/test_cycle03.py)

### Class `KuttakaResult`

a*multiplier+c=b*quotient; add steps times any integer to both.
[Class definition](../src/kuttaka.py#L14-L22)

### `mutual_divisor`

[Implementation lines 25–31](../src/kuttaka.py#L25-L31)

```python
mutual_divisor(a: int, b: int) -> int
```

Repeated mutual division until the final nonzero remainder.

### `kuttaka`

[Implementation lines 34–61](../src/kuttaka.py#L34-L61)

```python
kuttaka(a: int, b: int, c: int) -> KuttakaResult
```

Solve a*x+c=b*y by the quotient ladder, or reject दुष्ट उद्दिष्ट.

Reduction of all three quantities preserves the equation. The stack
ends before division by one. Starting with (क्षेप, ख), each reversed
quotient updates (u,v) to (q*u+v,u). For an odd number of divisions
reverse the signs (equivalent to subtraction from the reduced moduli).
Normalize x and recompute y exactly; this handles signed c and b=1.
The order of returned fields is गुण, लब्धि, not the visual stack order.

## `lilavati_arithmetic`

[Source module](../src/lilavati_arithmetic.py) · [Research context](../research/lilavati/OPENING_LOCUS_AUDIT.md)

Source-led Līlāvatī arithmetic, continuous loci 14–18, 30–46, 54.

See research/lilavati/OPENING_LOCUS_AUDIT.md for the textual crosswalk.
The digit layouts below are explicit arithmetic realizations of the source,
not claims about the original manuscript's exact written alignment. Inputs
are nonnegative integers unless specified; Fraction is an exact storage type.
No modern mathematical model is required for these procedures.

Related test files (module name present in file): [test_lilavati_opening.py](../tests/test_lilavati_opening.py)

### `multiply_by_places`

[Implementation lines 13–22](../src/lilavati_arithmetic.py#L13-L22)

```python
multiply_by_places(a, b)
```

LIL 14–15: multiply by each positional digit, adding shifted products.

Returns (product, partial_products); the first partial is the units place.
For 135×12, partial products are 270 and 1350.

### `multiply_by_parts`

[Implementation lines 25–31](../src/lilavati_arithmetic.py#L25-L31)

```python
multiply_by_parts(a, parts)
```

LIL 14–16: split the multiplier into additive, possibly signed parts.

Returns the sum of individual products. Offset multiplication
is represented by parts (chosen larger multiplier, negative offset).

### `multiply_by_factor_split`

[Implementation lines 34–38](../src/lilavati_arithmetic.py#L34-L38)

```python
multiply_by_factor_split(a, b, divisor)
```

LIL 15: divide multiplier by an exact divisor and multiply in stages.

### `divide_by_places`

[Implementation lines 41–55](../src/lilavati_arithmetic.py#L41-L55)

```python
divide_by_places(n, d)
```

LIL 18: choose each quotient digit by repeated subtraction.

Returns quotient, remainder, and per-place (available, digit, remainder)
trace. Restricts divisor to positive integers and dividend to nonnegative
integers. This is a derived layout, not a facsimile of a manuscript.

### `common_denominator`

[Implementation lines 58–66](../src/lilavati_arithmetic.py#L58-L66)

```python
common_denominator(a, b, c, d, cancel=1)
```

LIL 30: cross-multiply denominators, optionally remove common factor.

cancel must divide both denominators; return numerator1, numerator2,
common denominator. No automatic choice of reduction is implied.

### `fraction_chain`

[Implementation lines 69–76](../src/lilavati_arithmetic.py#L69-L76)

```python
fraction_chain(parts)
```

LIL 32: nested portions; multiply numerators and denominators separately.

Return the exact product, without forcing intermediate rounding.

### `self_share_chain`

[Implementation lines 79–83](../src/lilavati_arithmetic.py#L79-L83)

```python
self_share_chain(initial, signed_shares)
```

LIL 34–36: each signed share is taken of the current quantity.

### `rational_power_root`

[Implementation lines 86–98](../src/lilavati_arithmetic.py#L86-L98)

```python
rational_power_root(value, power)
```

LIL 43–44: extract roots of numerator and denominator separately.

Only nonnegative perfect rational powers are supported; otherwise fail
explicitly, not by approximating or assuming a root is rational.

### `initial_from_remainder`

[Implementation lines 101–109](../src/lilavati_arithmetic.py#L101-L109)

```python
initial_from_remainder(final, removed_shares)
```

LIL 54: successive shares removed from what remains, not initial total.

A fraction of one destroys information and is excluded. Compute surviving
proportion then divide the observed remainder by it; exact arithmetic.

## `lilavati_kuttaka_variants`

[Source module](../src/lilavati_kuttaka_variants.py) · [Research context](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md)

Native variants of कुट्टक from लीलावती continuous loci 248–257.

All solve a*x+c=b*y, with integer x (गुण), y (लब्धि), positive a,b.
The existing quotient-ladder implementation remains the base method.
These separate procedures reproduce source alternatives rather than
silently substituting a different solver. Output pairs are normalized to
0<=x<reduced b; y may be negative. An optional positive-quotient shift is
separate from the source's signed result. No external solver is used.

Related test files (module name present in file): [test_cycle03.py](../tests/test_cycle03.py)

### `pair_cancel`

[Implementation lines 28–47](../src/lilavati_kuttaka_variants.py#L28-L47)

```python
pair_cancel(a, b, c, method='both')
```

LIL-248–249: after common cancellation, cancel dividend and offset,
divisor and offset, or both; restore quotient and multiplier respectively.
Select greatest available divisor as an explicit implementation choice;
the text does not require the greatest. Works also for zero offset.
Return normalized (multiplier, quotient).

### `complement_subtraction`

[Implementation lines 50–59](../src/lilavati_kuttaka_variants.py#L50-L59)

```python
complement_subtraction(a, b, c)
```

LIL-250: from positive offset c solve the negative offset -c by
subtracting both quantities from respective periods, then normalize.
c>=0. Keep signed quotient if necessary; use shift_family separately.

### `offset_reduction`

[Implementation lines 62–71](../src/lilavati_kuttaka_variants.py#L62-L71)

```python
offset_reduction(a, b, c)
```

LIL-252–255: divide magnitude of offset by divisor, solve smaller
remainder, restore the quotient of offset division with its sign.
No separate independent normalization of quotient and multiplier.

### `fixed_unit`

[Implementation lines 74–81](../src/lilavati_kuttaka_variants.py#L74-L81)

```python
fixed_unit(a, b, c)
```

LIL-257: solve unit addition/subtraction once on reduced coefficients;
multiply both solutions by absolute reduced offset and subtract equal
period counts. This is the स्थिरकुट्टक method, not a new base solver.

### `shift_family`

[Implementation lines 84–92](../src/lilavati_kuttaka_variants.py#L84-L92)

```python
shift_family(a, b, x, y, t)
```

LIL-256: add chosen integer multiple of each respective period.
This shifts a given solution while preserving its offset. Input must
already be a solution; no offset is supplied or inferred as authority.

## `lilavati_math`

[Source module](../src/lilavati_math.py) · [Research context](../research/LILAVATI_ADDITIONAL_MATH.md)

Further लीलावती procedures: श्रेढी 52–55, क्षेत्र 39–43, चिति 52.

Exact rational arithmetic. The circumference ratios are separate textual
profiles, not imported modern constants. Root-valued chord calculations
retain an exact radicand through Karani. Geometric power follows the
odd-decrement/even-halving and reversed operation sequence of verse 55.

Related test files (module name present in file): [test_advanced_math.py](../tests/test_advanced_math.py) · [test_cycle07.py](../tests/test_cycle07.py)

### `progression_first`

[Implementation lines 11–14](../src/lilavati_math.py#L11-L14)

```python
progression_first(total, n, increment)
```

Recover मुख from total, गच्छ and चय.

### `progression_increment`

[Implementation lines 16–19](../src/lilavati_math.py#L16-L19)

```python
progression_increment(total, n, first)
```

Recover चय; a single term does not identify an increment.

### `geometric_power`

[Implementation lines 21–30](../src/lilavati_math.py#L21-L30)

```python
geometric_power(r, n)
```

Odd decrement records multiplication, even halving records square.

### `geometric_sum`

[Implementation lines 32–35](../src/lilavati_math.py#L32-L35)

```python
geometric_sum(first, r, n)
```

गुणोत्तर total; r=1 is the explicitly derived constant-row case.

### `circle_measures`

[Implementation lines 37–43](../src/lilavati_math.py#L37-L43)

```python
circle_measures(diameter, profile='sukshma')
```

क्षेत्र 39–40: circumference, plane area, surface area, globe volume.

### `full_chord`

[Implementation lines 45–49](../src/lilavati_math.py#L45-L49)

```python
full_chord(diameter, sagitta)
```

क्षेत्र 43: twice the root of sagitta times remaining diameter.

### `diameter_from_chord`

[Implementation lines 51–55](../src/lilavati_math.py#L51-L55)

```python
diameter_from_chord(chord, sagitta)
```

क्षेत्र 43: half-chord squared divided by sagitta, plus sagitta.

### `brick_count`

[Implementation lines 57–61](../src/lilavati_math.py#L57-L61)

```python
brick_count(area, height, brick_volume)
```

चिति: volume divided by volume of one brick; exact quotient retained.

## `lilavati_mixtures_and_constructions`

[Source module](../src/lilavati_mixtures_and_constructions.py) · [Research context](../shared/dossiers/lilavati-cycles/cycle-06/COORD-ondemand-06.md)

Līlāvatī 95–110, 186–200; Paramēśvara supplementary rule p.56.

All inputs are in one native measurement unit per dimension. Fraction is
an exact arithmetic carrier; no modern trigonometric or solver dependency.
Symbols and domain guards are editorial reconstructions, not Sanskrit
quotations. Root-text and commentary-only functions remain distinguishable.

Related test files (module name present in file): [test_cycle06.py](../tests/test_cycle06.py)

### `proportional_shares`

[Implementation lines 17–24](../src/lilavati_mixtures_and_constructions.py#L17-L24)

```python
proportional_shares(total, weights)
```

LIL-94–95: प्रक्षेपक; multiply each contribution by combined value,
then divide by the sum of contributions. Return exact shares in input order.
Example: 300 distributed as 51:68:85 -> 75,100,125. Total >= 0.

### `commodity_bundle`

[Implementation lines 27–37](../src/lilavati_mixtures_and_constructions.py#L27-L37)

```python
commodity_bundle(budget, items)
```

LIL-98–100: पण्य, मूल्य and स्वभाग. Each item is (price, lot, share).
Calculate the price of each share, sum the prices, divide budget by that
sum and scale both quantities and costs. All prices use a common unit;
quantities may be different commodities with explicitly fixed share units.
Returns (quantities, costs). Positive lot, price, share; nonnegative budget.

### `equal_gem_values`

[Implementation lines 40–57](../src/lilavati_mixtures_and_constructions.py#L40-L57)

```python
equal_gem_values(counts, gift=1, chosen=None)
```

LIL-101–102: each merchant gives gift gems to every other merchant.
Residual coefficient = original count minus number of merchants times gift.
Common remaining value is a freely chosen इष्ट; when omitted use product
of residual coefficients as the text's integral-value construction.
Returns (unit values, equal final holdings value). Requires positive residuals;
does not assert uniqueness of prices without fixing the chosen scale.

### `gold_grade`

[Implementation lines 60–68](../src/lilavati_mixtures_and_constructions.py#L60-L68)

```python
gold_grade(lots)
```

LIL-103: सुवर्णवर्ण; weighted grade from (weight, वर्ण) pairs.
Grades are native grades, not converted to modern fineness; positive weights,
nonnegative grades. Returns (total mass, grade, weight-grade product sum).

### `refined_gold`

[Implementation lines 71–79](../src/lilavati_mixtures_and_constructions.py#L71-L79)

```python
refined_gold(lots, *, mass=None, grade=None)
```

LIL-103–105: preserve the sum of weight-grade products under the
prescribed idealized purification. Supply exactly one final mass or grade;
return the other. No chemical or metallurgical claim beyond the model.

### `unknown_gold_grade`

[Implementation lines 82–90](../src/lilavati_mixtures_and_constructions.py#L82-L90)

```python
unknown_gold_grade(known, unknown_mass, target_grade)
```

LIL-106–107: subtract known weight-grade products from total desired
product and divide by the unknown lot's known mass. Nonnegative solution.

### `unknown_gold_mass`

[Implementation lines 93–102](../src/lilavati_mixtures_and_constructions.py#L93-L102)

```python
unknown_gold_mass(known, unknown_grade, target_grade)
```

LIL-108–109: divide the difference of desired and actual known products
by the difference of grades. Equal grades do not determine a unique mass.
Returns a nonnegative mass or raises for inconsistent/nonunique data.

### `two_gold_weights`

[Implementation lines 105–112](../src/lilavati_mixtures_and_constructions.py#L105-L112)

```python
two_gold_weights(low, high, target, chosen=1)
```

LIL-110–111: weights are opposite grade differences times इष्ट.
Return low-grade weight, high-grade weight. Strict interior target gives
both weights positive; scale chosen freely. No unique total mass stated.

### `prescribed_diagonal_squares`

[Implementation lines 121–127](../src/lilavati_mixtures_and_constructions.py#L121-L127)

```python
prescribed_diagonal_squares(sides)
```

LIL-188: sides in cyclic order; return squared diagonal lengths for
the particular constructed configuration, not arbitrary four-sided figures.
Return (B*C/A,A*C/B), where A=ab+cd, B=ad+bc, C=ac+bd.

### `constructed_quad_from_right_triangles`

[Implementation lines 130–138](../src/lilavati_mixtures_and_constructions.py#L130-L138)

```python
constructed_quad_from_right_triangles(first, second)
```

LIL-189–190: scale each जात्य triangle's legs by other's hypotenuse.
Inputs (भुजा, कोटि, कर्ण), both positive exact right triples. Output ordered
sides, two bilinear diagonal lengths and common hypotenuse product for
the permuted configuration. Side order chosen to match LIL-188 convention.

### `commentary_circumradius_squared`

[Implementation lines 141–151](../src/lilavati_mixtures_and_constructions.py#L141-L151)

```python
commentary_circumradius_squared(sides)
```

Paramēśvara commentary, supplementary verse p.56 (printed p.93–94),
not a Līlāvatī root verse: product of three pairwise-product sums divided
by the product of four differences (sum of other sides minus each side).
Returns squared half-diameter for the configuration whose four corners
lie on the circle; no assumption that a general quadrilateral is cyclic.
The limiting triangle case is separately described by the commentator.

### `sandhi_segments`

[Implementation lines 154–168](../src/lilavati_mixtures_and_constructions.py#L154-L168)

```python
sandhi_segments(base, heights, sides, diagonals, offsets)
```

LIL-193–194: संधि and पीठ; offsets are the horizontal segment from
the associated outer base endpoint, measured inwards. Heights and sides
must satisfy the right-triangle relation. Each diagonal is the line
from the opposite base endpoint to the given top point. Return पीठ,
lower perpendicular segments and lower diagonal segments, in corresponding
order (the lower diagonal uses the *other* diagonal length). Interior
foot and noncrossed top sides required. No irrational root rounding.

### `diagonal_crossing`

[Implementation lines 171–182](../src/lilavati_mixtures_and_constructions.py#L171-L182)

```python
diagonal_crossing(base, heights, offsets)
```

LIL-195: extend diagonals to opposite verticals, making वंश values.
The previous crossed-pole proportion gives intersection height and base
segments. Return poles, crossing height, two segments from left/right.
Input ordering as sandhi_segments; positive interior offsets.

### `suchi_extension`

[Implementation lines 185–195](../src/lilavati_mixtures_and_constructions.py#L185-L195)

```python
suchi_extension(base, heights, offsets, sides)
```

LIL-196–198: extend both sides to their common apex (सूची).
Equalize the first संधि to the second height by proportion, sum with
the second संधि, recover both base segments and full apex height, then
scale the original sides. Exact Fraction results. Same inward-offset
convention as sandhi_segments; positive interior feet required.

## `lilavati_procedures`

[Source module](../src/lilavati_procedures.py) · [Research context](../research/LILAVATI_STUDY.md)

Selected independent लीलावती rules; see research/LILAVATI_STUDY.md.

References use the local numbering of Sanskrit Wikisource लीलावती ३,
qualified by subject (the geometry section restarts numbering). Arithmetic
is rational, with exact root extraction delegated to the existing native
roots/Karani modules. No external numerical or astronomical model is used.
The APIs and domain checks are editorial engineering decisions, not verses.

Related test files (module name present in file): [test_cycle03.py](../tests/test_cycle03.py) · [test_cycle04.py](../tests/test_cycle04.py) · [test_cycle05.py](../tests/test_cycle05.py) · [test_cycle07.py](../tests/test_cycle07.py) · [test_lilavati_opening.py](../tests/test_lilavati_opening.py) · [test_lilavati_procedures.py](../tests/test_lilavati_procedures.py) · [test_manual_shadow_cycles.py](../tests/test_manual_shadow_cycles.py)

### `square_shift`

[Implementation lines 13–19](../src/lilavati_procedures.py#L13-L19)

```python
square_shift(n, offset)
```

परिकर्म 9: square via (n-offset)(n+offset)+offset².

Example: 297² = (297-3)(297+3)+9. Rational inputs allowed.

### `fraction_adjust`

[Implementation lines 22–28](../src/lilavati_procedures.py#L22-L28)

```python
fraction_adjust(value, share)
```

भागानुबन्ध/अपवाह 17–18: add signed fraction of the value itself.

share=1/3 adds a third; share=-1/3 removes a third. This is the
self-share case, not an arbitrary nested fraction parser.

### `reverse_operations`

[Implementation lines 31–58](../src/lilavati_procedures.py#L31-L58)

```python
reverse_operations(result, operations)
```

व्यस्तविधि 23–24: undo an ordered sequence, last operation first.

Operations are (name, rational operand) pairs: add, subtract, multiply,
divide, self_share, square, root. Square inversion uses the nonnegative
rational root only; irrational or ambiguous signed branches are outside
this API. Root denotes the forward nonnegative square root. A zero
multiplier or zero self-share factor destroys invertibility.

### `ishta_scale`

[Implementation lines 61–67](../src/lilavati_procedures.py#L61-L67)

```python
ishta_scale(trial, trial_result, observed)
```

इष्टकर्म 25: scale trial quantity by observed/trial-result.

Only homogeneous proportional operations; additive constants or roots
of the unknown do not generally preserve proportionality.

### `square_difference_pair`

[Implementation lines 70–76](../src/lilavati_procedures.py#L70-L76)

```python
square_difference_pair(square_difference, difference)
```

वर्गसंक्रमण 26: recover ordered quantities from a²-b² and a-b.

A zero difference leaves the pair underdetermined; reject it.

### `root_quantity_solutions`

[Implementation lines 79–91](../src/lilavati_procedures.py#L79-L91)

```python
root_quantity_solutions(observed, coefficient)
```

मूलगुणक 31: x + c√x = observed, with signed rational c.

Complete the square in the nonnegative root u. Keep all nonnegative
rational u branches; return squared roots. Irrational discriminant
raises rather than pretending the equation has no solution.

### `inverse_proportion`

[Implementation lines 94–98](../src/lilavati_procedures.py#L94-L98)

```python
inverse_proportion(reference, result, desired)
```

व्यस्तत्रैराशिक 33–34: constant product, reference*result/desired.

### `compound_proportion`

[Implementation lines 101–113](../src/lilavati_procedures.py#L101-L113)

```python
compound_proportion(base_result, direct=(), inverse=())
```

पञ्चराशिकादि 35: each pair is (reference, desired), with its role explicit.

Multiply desired/reference for direct factors; reference/desired for
inverse factors. Never infer a factor's role from its position alone.

### `allocate_proportion`

[Implementation lines 116–123](../src/lilavati_procedures.py#L116-L123)

```python
allocate_proportion(total, weights)
```

मिश्रव्यवहार: प्रक्षेपक proportional allocation, unnumbered after 36.

Preserve the total exactly. Weights are nonnegative and not all zero.

### `filling_time`

[Implementation lines 126–133](../src/lilavati_procedures.py#L126-L133)

```python
filling_time(times)
```

वापीपरिपूर्ति 40: simultaneous constant positive filling rates.

Each time is for one complete vessel. Leaks and changing flow excluded.

### `alloy_ratio`

[Implementation lines 136–144](../src/lilavati_procedures.py#L136-L144)

```python
alloy_ratio(low, high, target)
```

सुवर्ण 46: weights in ratio high-target : target-low.

Target must lie between two distinct grades. Returns unscaled weights;
use allocate_proportion to obtain quantities for a supplied total.

### `accumulated_sums`

[Implementation lines 147–150](../src/lilavati_procedures.py#L147-L150)

```python
accumulated_sums(n)
```

श्रेढी 50: sum of successive sums from one through n.

### `right_triangle`

[Implementation lines 153–161](../src/lilavati_procedures.py#L153-L161)

```python
right_triangle(p, q)
```

क्षेत्र 7 (UoH 147): sides 2pq, p²-q², p²+q², p>q>0.

Generates a valid right triangle; does not claim primitive or unique
enumeration, nor a prime-number generator.

### `triangle_measure`

[Implementation lines 164–174](../src/lilavati_procedures.py#L164-L174)

```python
triangle_measure(base, left, right)
```

क्षेत्र 16–17: base segments, exact height and area as Karani.

Signed projection from left base vertex may be outside the base. A
strict triangle inequality is required. Area is returned as an exact
root quantity, not rounded to a decimal.

### `approximate_chord`

[Implementation lines 177–190](../src/lilavati_procedures.py#L177-L190)

```python
approximate_chord(diameter, circumference, arc)
```

क्षेत्र 47 / UoH 210: स्थूलजीवा, a full chord for a full-circle arc.

P = arc*(C-arc); chord = 4*D*P/(5*C²/4-P). All inputs in consistent
length units, 0<=arc<=C. C may be a supplied native circumference
scale, D an independent diameter scale. Output is a rational
approximation. Do not merge with canonical ज्या nodes. To obtain
half-chord for a half-angle, supply the corresponding doubled arc
and divide the resulting full chord by two.

### `excavation_volume`

[Implementation lines 193–202](../src/lilavati_procedures.py#L193-L202)

```python
excavation_volume(top_width, top_length, bottom_width, bottom_length, depth)
```

खात 50–51: face areas plus area formed from sums of side dimensions.

Rectangular parallel sections with corresponding widths and lengths
varying linearly along the depth (derived domain condition).
Does not apply to arbitrary excavations from endpoint dimensions alone.

### `lamp_shadow`

[Implementation lines 205–209](../src/lilavati_procedures.py#L205-L209)

```python
lamp_shadow(gnomon, lamp_height, distance)
```

छाया unnumbered before 59: h*d/(H-h); level ground, H>h>0.

### `lamp_height`

[Implementation lines 212–216](../src/lilavati_procedures.py#L212-L216)

```python
lamp_height(gnomon, distance, shadow)
```

छाया 59: inverse of lamp_shadow, H=h+h*d/s; nonzero d and s.

## `lilavati_proportion_and_geometry`

[Source module](../src/lilavati_proportion_and_geometry.py) · [Research context](../shared/dossiers/lilavati-cycles/cycle-05/COORD-ondemand-05.md)

Līlāvatī 79–94 and 176–185, continuous edition numbering.

Native product/quotient and triangle-splitting procedures. Fraction preserves
all intermediate quantities exactly. Square-root lengths are represented by
Karani; no trigonometry. Domain guards are editorial, not textual readings.
The APIs retain independent source profiles; no replacement of earlier APIs.

Related test files (module name present in file): [test_cycle05.py](../tests/test_cycle05.py)

### `exchanged_quantity`

[Implementation lines 12–22](../src/lilavati_proportion_and_geometry.py#L12-L22)

```python
exchanged_quantity(quantity, source_price, source_lot, target_price, target_lot)
```

LIL-088–089, भाण्डप्रतिभाण्डक: equalize value, then recover quantity.

Prices must share one monetary unit. Each price refers to its supplied
lot size. Return exact target quantity; no assumption of market rates.
Example: ten mangoes, 16 pana per 300 mangoes, 1 pana per 30 pomegranates
gives 16 pomegranates. (The source's 30 is the number of pomegranates.)

### `split_principal_interest`

[Implementation lines 25–35](../src/lilavati_proportion_and_geometry.py#L25-L35)

```python
split_principal_interest(total, reference_principal, reference_period, reference_interest, elapsed)
```

LIL-090–091, मिश्रक: split combined amount in the ratio P*T : I*t.

Periods use the same unit. Constant simple proportional accrual only,
not compounding. Returns (मूलधन, कलान्तर). For total 1000 and reference
100, 1 month, 5, elapsed 12 months: (625,375).

### `equal_interest_allocation`

[Implementation lines 38–54](../src/lilavati_proportion_and_geometry.py#L38-L54)

```python
equal_interest_allocation(total, terms)
```

LIL-092–093: portions giving equal फल under differing simple rates.

Each term is (reference capital, reference period, reference interest,
elapsed period). Form each समफल weight P*T/(I*t); distribute total
in these weights. Returns portions, common interest; exact rational.
All rates and periods must be positive. No compounding assumed.

### `triangle_components`

[Implementation lines 57–67](../src/lilavati_proportion_and_geometry.py#L57-L67)

```python
triangle_components(base, left, right)
```

LIL-178/180: base projection and squared height, using difference of squares.

left/right measure from the same respective endpoints in both triangles.
Strict triangle inequalities; signed projection allowed for obtuse case.
Return (आबाधा from left, squared लम्ब). Units are length and length².

### `quadrilateral_diagonal_exact`

[Implementation lines 70–84](../src/lilavati_proportion_and_geometry.py#L70-L84)

```python
quadrilateral_diagonal_exact(base, upper_left, upper_right, lower_left, lower_right)
```

LIL-180–183: two triangles on opposite sides of a chosen diagonal.

Returns projections, rational heights, second diagonal squared and area.
Requires rational heights; use triangle_components for exact radicands
when irrational. The opposite-side construction is an explicit input
assumption; no claim that four sides determine a general quadrilateral.
Area sums the two triangles; no cyclicity assumption. A second diagonal
may fall outside the first for a concave construction.

### `parallel_side_geometry`

[Implementation lines 87–97](../src/lilavati_proportion_and_geometry.py#L87-L97)

```python
parallel_side_geometry(bottom, top, left, right)
```

LIL-184–185: equal perpendiculars; triangle based on difference of parallel sides.

bottom>top>0. Return left offset, squared common height, squared diagonals,
squared area, preserving exact radicands. Equal bases are a separate case
not resolved by this difference-base procedure. Left offset may be signed.

## `lilavati_root_and_remainder`

[Source module](../src/lilavati_root_and_remainder.py) · [Research context](../shared/dossiers/lilavati-cycles/cycle-04/COORD-ondemand-04.md)

Native mathematical research supplement for Līlāvatī continuous loci 65–66,
73–78, 258–260. Sanskrit authority is the cited root text; the filtering
safeguard below is an explicit editorial deduction, not a textual claim.

All calculations use exact integer/Fraction arithmetic and the existing
native root and kuttaka modules. No modern trigonometric or number-theory
solver is used. Continuous references follow the Āpaṭe/Śarma index.

Related test files (module name present in file): [test_cycle04.py](../tests/test_cycle04.py)

### `scaled_root_quantity`

[Implementation lines 14–29](../src/lilavati_root_and_remainder.py#L14-L29)

```python
scaled_root_quantity(observed, root_coefficient, retained_share=1)
```

LIL-065–066: solve s*x+c*sqrt(x)=v for rational nonnegative x.

s is the signed remaining coefficient of the original rāśi (e.g. 7/8
when one eighth is removed). Divide both the observed quantity and
the signed root coefficient by s before the half-coefficient square
construction. Returns all admissible rational branches from the
existing root solver; the all-branches policy is an explicit software
extension of the text's displayed branch. s=0 is outside this profile.
An irrational discriminant raises as in the existing rational profile.
Example: scaled_root_quantity(6,-10,Fraction(7,8)) == (144,).

### `source_unit_parts`

[Implementation lines 32–48](../src/lilavati_root_and_remainder.py#L32-L48)

```python
source_unit_parts(value, subdivision_radices)
```

Express a nonnegative exact quantity in successive native units.

LIL-074–076 and definitions 2–8: e.g. niṣka -> dramma -> paṇa ->
kākiṇī -> varāṭaka uses (16,16,4,20). Each radix is the number of next
smaller units in the current one. Return integral components followed
by the residual fractional part of the smallest supplied unit.
This is an editorial arithmetic realization of the textual layouts;
no modern conversion or inferred historical currency value is used.

### `merged_remainder_candidates`

[Implementation lines 51–67](../src/lilavati_root_and_remainder.py#L51-L67)

```python
merged_remainder_candidates(a, b, modulus, r, s)
```

LIL-259–260: solve summed equation (a+b)*x-(r+s)=modulus*y.

Return the candidate residue and period, followed by a tuple of all
candidates in 0 <= x < modulus that independently satisfy BOTH initial
remainder statements. Summation is the textual operation; enumeration
and independent filtering are a derived safeguard. If summed equation
is inconsistent, return (None, None, ()). Positive integer multipliers
and modulus, canonical nonnegative remainders required. The output
residue set describes all solutions modulo modulus, not only one.

### `remainder_unfold`

[Implementation lines 70–87](../src/lilavati_root_and_remainder.py#L70-L87)

```python
remainder_unfold(remainder, denominator, multipliers)
```

Generic arithmetic reconstruction of the LIL-258 remainder ladder.

At each level solve factor*x - remainder = denominator*q by the
native kuttaka, record its least nonnegative x and associated quotient,
then pass x to the next level as the remainder. Preserve periods in the
returned states: without a selected range the inverse may not be unique.
This generic function is a mathematical demonstration only; it is not
a dated planetary algorithm or a claim that the least representative
alone always recovers the original historical inputs.

## `lilavati_series_and_circle`

[Source module](../src/lilavati_series_and_circle.py) · [Research context](../shared/dossiers/lilavati-cycles/cycle-07/COORD-ondemand-07.md)

Native गणित kernels from continuous Līlāvatī 112–126 and 201–214.

The continuous numbering follows the Hayashi electronic root witness.
Read the accompanying A/B/S reports for source links, proof and caveats.
Fractions retain exact intermediate values; textual integer approximations
are never silently imposed. Existing choice, series and chord APIs are not
modified. Modern comparison is outside the production functions.

Related test files (module name present in file): [test_cycle07.py](../tests/test_cycle07.py)

### `selection_row`

[Implementation lines 16–30](../src/lilavati_series_and_circle.py#L16-L30)

```python
selection_row(n)
```

LIL-112–116: divide descending counts by ascending counts and
successively multiply the quotients. Include one empty choice at index 0
(the all-light pattern of 115). For nonempty selections sum row[1:].
The same operation is used for guru counts, architectural alternatives
and taste combinations; it does not count orderings or multiplicities.

### `accumulated_sums`

[Implementation lines 33–41](../src/lilavati_series_and_circle.py#L33-L41)

```python
accumulated_sums(n)
```

LIL-117: संकलित, then संकलितैक्य, for 1 through n.
Return (sum of integers, sum of the successive cumulative sums).
n=0 is an explicitly supported empty-sum software boundary.

### `alternate_area_and_volume`

[Implementation lines 44–58](../src/lilavati_series_and_circle.py#L44-L58)

```python
alternate_area_and_volume(diameter, profile='sukshma')
```

LIL-203: direct circle area and separate rough globe volume.
Area coefficient 3927/5000 (सूक्ष्म) or 11/14 (स्थूल).
Globe volume = half the cubed diameter increased by its 1/21.
Volume is explicitly the rough rule regardless of selected area profile.
Return (plane area, rough volume), not a unified constant profile.

### `minor_sagitta`

[Implementation lines 61–71](../src/lilavati_series_and_circle.py#L61-L71)

```python
minor_sagitta(diameter, chord)
```

LIL-204: return exact expression (D/2, Karani((D²-J²)/4))
to be read as rational part MINUS root. J is the full chord.
This selects the smaller of the two possible sagittas. The major sagitta
D minus minor is a derived companion, not the stated source branch.
Keeping the radicand permits nonrational outputs without floating roots.

### `polygon_side`

[Implementation lines 74–83](../src/lilavati_series_and_circle.py#L74-L83)

```python
polygon_side(diameter, sides)
```

LIL-206–209: source numerical profile for regular inscribed polygons
with 3 through 9 sides. Multiply diameter by the recorded numerator,
divide by 120000. Do not substitute modern trigonometric values or
invent coefficients for additional polygons. Output is a full chord.

### `approximate_minor_arc`

[Implementation lines 86–99](../src/lilavati_series_and_circle.py#L86-L99)

```python
approximate_minor_arc(diameter, circumference, chord)
```

LIL-212: inverse of the LIL-210 स्थूलजीवा rule.
Set P=(5*C*C/4)*J/(4*D+J); return (C/2, Karani(C²/4-P)),
an exact representation of C/2 minus the root, the minor arc.
The complementary arc is C minus that result. Inputs share length units;
C may be scaled independently if arc output uses the same scale as C.
Rounded chords need not recover exact original arcs; no hidden rounding.
This inverts the native approximate model, not the exact physical circle.

### `sampled_excavation_volume`

[Implementation lines 102–114](../src/lilavati_series_and_circle.py#L102-L114)

```python
sampled_excavation_volume(lengths, widths, depths)
```

LIL-214: arithmetic means of measured lengths, widths and depths,
multiplied together. Equal-interval sampling is supported by
Paramēśvara p.97. Accept separate nonempty positive sample sets;
return a native estimated volume, not exact volume of arbitrary terrain.
The original question spans LIL-215–216.

## `lilavati_square_constructions`

[Source module](../src/lilavati_square_constructions.py) · [Research context](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md)

लीलावती 60–63: वर्गकर्म, three constructions of two root quantities.

References use continuous Āpaṭe/Śarma locus numbers. The arithmetic below
is an exact reconstruction of the given prescriptions, with domain checks
added for this API. No modern root formula or external solver is used.
The returned pair is ordered (smaller, larger), not necessarily the order
of the two quantities in the original example. Each construction makes
both the sum and the positive difference of their squares, diminished by
one, perfect rational squares. It does not enumerate all possible pairs.

Related test files (module name present in file): [test_cycle03.py](../tests/test_cycle03.py)

### `square_pair_first`

[Implementation lines 14–24](../src/lilavati_square_constructions.py#L14-L24)

```python
square_pair_first(chosen)
```

LIL-060: multiply the chosen square by eight, subtract one,
halve, divide by the chosen quantity to obtain a. Square a,
halve and increase by one to obtain b. Require a positive first
quantity: t>0 and 8*t*t>1. Example t=1/2 -> (1, 3/2).

### `square_pair_second`

[Implementation lines 27–34](../src/lilavati_square_constructions.py#L27-L34)

```python
square_pair_second(chosen)
```

LIL-061: add the reciprocal of twice t to t; the other is one.
Positive rational chosen quantity. Example t=2 -> (1, 9/4).

### `square_pair_third`

[Implementation lines 37–45](../src/lilavati_square_constructions.py#L37-L45)

```python
square_pair_third(chosen)
```

LIL-063: multiply fourth power and cube by eight; add one to
the fourth-power quantity. Example t=1 -> (8, 9).
The text gives rational as well as integral choices; require t>0.

## `lilavati_two_shadow`

[Source module](../src/lilavati_two_shadow.py) · [Research context](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md)

Līlāvatī 239: same-ray, two-shadow lamp geometry.

Exact arithmetic implementation of the two successive proportional
calculations in LIL-239; no external trigonometry or approximation.
Inputs must be positive lengths expressed in the same unit, on level
terrain, with a vertical common gnomon and a fixed higher lamp. Shadow
tip separation is not the distance between the gnomon positions.
Returns (lamp height, distances from lamp base to tips, distances from
lamp base to gnomon positions). Equal shadows are underdetermined.
Integrated in the accessible v1 software snapshot. Historical gate
reconciliation remains pending; see the archived worker evidence.

Related test files (module name present in file): [test_manual_shadow_cycles.py](../tests/test_manual_shadow_cycles.py)

### `two_shadow_height`

[Implementation lines 15–26](../src/lilavati_two_shadow.py#L15-L26)

```python
two_shadow_height(gnomon, shadow1, shadow2, tip_separation)
```

Perform the stated two proportions; reject inconsistent geometry.

### `shadow_pair`

[Implementation lines 29–51](../src/lilavati_two_shadow.py#L29-L51)

```python
shadow_pair(shadow_difference, hypotenuse_difference, gnomon=12)
```

LIL-232–233: recover two shadows from their differences and hypotenuses.

The source fixes a 12-अङ्गुल gnomon, hence 576=4*12². Supplying another
gnomon is an explicitly derived extension. Require d>e>0, h>0 and an
exact rational root; reject negative shadows. Return (smaller shadow,
larger shadow, smaller hypotenuse, larger hypotenuse). Use the native
वर्गमूल implementation for the exact rational root, not the independent
isqrt checker retained in the archived manual report.

## `numerals`

[Source module](../src/numerals.py) · [Research context](../research/SANSKRIT_TRIGONOMETRY.md)

Decode the limited अक्षरसङ्ख्या notation used in AB Gītikāpāda 12.

AB 1.2 assigns consonant values and vowel multipliers. The particular
24-word sequence in AB1/AB2C needs only the inherent vowel अ (1) and
इ (100). This is NOT a general Sanskrit numeral or भूतसङ्ख्या parser.
Consonants joined by virāma are summed before applying the vowel factor.
The alternative verse-10 witness is deliberately not normalized into this
profile. See the Sanskrit dossier §§5.4–5.5 and source registry.

Related test files (module name present in file): [test_native.py](../tests/test_native.py)

### `decode_ab_word`

[Implementation lines 15–42](../src/numerals.py#L15-L42)

```python
decode_ab_word(word: str) -> int
```

Decode one supported letter-numeral; reject other vowels/characters.

Example: मखि = 25 + 2×100 = 225; हस्झ = 100+90+9 = 199.
A virāma links a consonant to the next member of the same cluster.
The next ordinary consonant without such a link begins a new syllable.
This implementation supports exactly the notation required by the
selected witness, not every orthographic convention in Aryabhata.

## `plane_geometry`

[Source module](../src/plane_geometry.py) · [Research context](../research/PLANE_GEOMETRY.md)

क्षेत्रगणित: शुल्बसूत्र and Brahmasphutasiddhanta geometric procedures.

All lengths share one caller-selected unit, areas its square. Return exact
rational radicands where a length or area requires a root. This preserves
the distinction between an exact squared quantity and a numerical root
approximation. See research/PLANE_GEOMETRY.md. No modern trigonometry.

Related test files (module name present in file): [test_general_math.py](../tests/test_general_math.py)

### `diagonal_squared`

[Implementation lines 17–20](../src/plane_geometry.py#L17-L20)

```python
diagonal_squared(a, b)
```

Baudhayana online numbering 0.12: diagonal produces the two side areas.

### `double_square_side`

[Implementation lines 23–32](../src/plane_geometry.py#L23-L32)

```python
double_square_side(side)
```

Baudhayana 1.12 / Apastamba 1.6: finite दीर्घकरणी approximation.

Increase the side by one third, then one fourth of that third less
one thirty-fourth of that fourth. Returns exact rational 577/408 times
the side, not an exact diagonal. Source numbering is witness-specific.

### `joined_square_side_squared`

[Implementation lines 35–37](../src/plane_geometry.py#L35-L37)

```python
joined_square_side_squared(a, b)
```

Baudhayana 1.1: combine two square areas using a rectangle diagonal.

### `triangle_area_squared`

[Implementation lines 40–49](../src/plane_geometry.py#L40-L49)

```python
triangle_area_squared(a, b, c)
```

BSS 12.21: three-sided case of the semiperimeter product.

Returns s(s-a)(s-b)(s-c); rejects degenerate/impossible triangles.
The fourth side is zero in the algebraic specialization, not a
literal instruction to construct a degenerate quadrilateral.

### `cyclic_quadrilateral_area_squared`

[Implementation lines 52–63](../src/plane_geometry.py#L52-L63)

```python
cyclic_quadrilateral_area_squared(a, b, c, d, *, cyclic)
```

BSS 12.21: four-factor product under explicit cyclic restriction.

Four sides alone do not determine an arbitrary quadrilateral's area.
Cyclicity is a domain guard of the mathematical realization, not a
word silently added to the cited verse. Caller must assert cyclic=True.
Returns the area squared; reject impossible or degenerate lengths.

## `prana`

[Source module](../src/prana.py) · [Research context](../research/TIME_MATHEMATICS.md)

प्राण–कला rotational reckoning, not an absolute time-scale converter.

SS 1.11–12 defines 6 prāṇa per विनाडी, 60 विनाडी per नाडी and
60 नाडी per sidereal day. AB 1.6 directly relates stellar rotation to कला.
SS 9.5 converts a specified rising-time interval into कालांश by /60.
A time duration and angular increment remain dimensionally distinct.
UTC, UT1, TT, ΔT, time zones and observer-dependent rising times are
outside this module; they belong to an explicit time-mapping boundary.

Related test files (module name present in file): [test_native.py](../tests/test_native.py)

### `sidereal_prana_to_rotation_kala`

[Implementation lines 16–22](../src/prana.py#L16-L22)

```python
sidereal_prana_to_rotation_kala(prana: Number)
```

Uniform sidereal rotation: one prāṇa corresponds to one kala.

Returns an unwrapped angular increment; does not describe Sun/Moon
longitude motion or the nonuniform rising of ecliptic signs.

### `rotation_kala_to_sidereal_prana`

[Implementation lines 25–27](../src/prana.py#L25-L27)

```python
rotation_kala_to_sidereal_prana(kala: Number)
```

Inverse of the uniform rotation mapping, preserving signed duration.

### `prana_to_time_degrees`

[Implementation lines 30–32](../src/prana.py#L30-L32)

```python
prana_to_time_degrees(prana: Number)
```

SS 9.5: P/60 yields rotational time-degrees (कालांश).

### `prana_to_seconds`

[Implementation lines 35–44](../src/prana.py#L35-L44)

```python
prana_to_seconds(prana: Number, day_seconds: Number)
```

P * day_seconds / 21600; caller must specify a positive day model.

86400 seconds is nominal civil scaling, not a sidereal day. The
illustrative 86164.0905-second sidereal model is not epoch-specific.

### `seconds_to_prana`

[Implementation lines 47–52](../src/prana.py#L47-L52)

```python
seconds_to_prana(seconds: Number, day_seconds: Number)
```

Inverse duration conversion with the same explicit positive day model.

## `profiles`

[Source module](../src/profiles.py) · [Research context](../research/TRIGONOMETRY.md)

Immutable textual profiles and separately attributed numerical witnesses.

SS 2.17–22 gives direct क्रमज्या values; SS 2.23–27 gives उत्क्रमज्या.
AB Gītikāpāda 12 (AB1/AB2C numbering) gives 24 first differences. The
zero entry is a mathematical boundary, not an additional quoted numeral.
The canonical integers are never regenerated from modern trig or from
the drifting SS recurrence. See research/SANSKRIT_TRIGONOMETRY.md.

Related test files (module name present in file): [test_native.py](../tests/test_native.py)

### `accumulate_differences`

[Implementation lines 18–25](../src/profiles.py#L18-L25)

```python
accumulate_differences(differences)
```

Return J[0]=0 and successive cumulative sums of integer increments.

### Class `TableProfile`

A validated, immutable 3438-radius, 225-kala-step profile.

The inverse assumes strictly increasing nodes. Radius and grid are
fixed in v1; arbitrary-radius tables require a different API. A custom
profile is permitted only with explicit identifiers and provenance.
Validation does not certify that a custom table is a textual witness.
[Class definition](../src/profiles.py#L32-L55)

### `TableProfile.versed`

[Implementation lines 53–55](../src/profiles.py#L53-L55)

```python
TableProfile.versed(self)
```

SS 2.22: V[n]=R−J[24−n], including mathematical zero.

## `prosody`

[Source module](../src/prosody.py) · [Research context](../research/PROSODY_MATHEMATICS.md)

छन्दोगणित — वर्णप्रस्तार, नष्ट, उद्दिष्ट, लगक्रिया, सङ्ख्या, अध्वयोग.

Piṅgala 8.2–9 and Kedara's वृत्तरत्नाकर 6.1–9. G denotes गुरु and L
लघु; leftmost place changes first, all-G row is numbered ONE. These are
symbolic metre patterns, not a Sanskrit syllable scanner. Rank uses
successive doubling of weights; unrank uses the even/odd halving rule.
Enumeration is lazy and follows the explicit row construction of 6.2–3.
The lagakriya implementation counts patterns by number of L syllables
using accumulated adjacent counts, a derived implementation, not a
claim about the exact historical table layout.

Related test files (module name present in file): [test_advanced_math.py](../tests/test_advanced_math.py)

### `pattern_count`

[Implementation lines 13–18](../src/prosody.py#L13-L18)

```python
pattern_count(n)
```

Double one once per place (including the empty-pattern extension).

### `uddishta`

[Implementation lines 20–27](../src/prosody.py#L20-L27)

```python
uddishta(pattern)
```

One-based row number from L positions; first weight is one.

### `nashta`

[Implementation lines 29–37](../src/prosody.py#L29-L37)

```python
nashta(n, row)
```

Recover pattern: even → L/halve; odd → G/add one then halve.

### `prastara`

[Implementation lines 39–46](../src/prosody.py#L39-L46)

```python
prastara(n)
```

Enumerate rows: change first G to L and restore preceding places to G.

### `lagakriya`

[Implementation lines 48–53](../src/prosody.py#L48-L53)

```python
lagakriya(n)
```

Counts for zero to n L places by adjoining G or L to shorter rows.

### `adhvayoga`

[Implementation lines 55–57](../src/prosody.py#L55-L57)

```python
adhvayoga(n)
```

Numerical span from VR 6.9; physical spacing not modeled.

## `recurrence`

[Source module](../src/recurrence.py) · [Research context](../research/TRIGONOMETRY.md)

Research-only unrounded recurrence reconstruction (SS 2.15–16; AB 2.12).

The cumulative quotient rule is interpreted as J0=0, d1=J1=225,
then d[n+1]=d[n]−J[n]/225 and J[n+1]=J[n]+d[n+1]. No intermediate
rounding, endpoint adjustment or fitted coefficient is performed. This
specific interpretation ends at ~3375.407295, not the explicit 3438.
It must never overwrite or masquerade as the canonical textual profile.

Related test files (module name present in file): [test_native.py](../tests/test_native.py)

### `recurrence_exact`

[Implementation lines 13–26](../src/recurrence.py#L13-L26)

```python
recurrence_exact(count: int=24)
```

Return count+1 exact cumulative nodes; count must be integer 1..24.

Output is an experimental sequence rather than a TableProfile; the
endpoint fails the canonical 3438 contract by design.

## `roots`

[Source module](../src/roots.py) · [Research context](../research/ROOT_EXTRACTION.md)

वर्गमूल and घनमूल — decimal digit extraction (AB 2.4–5).

The text distinguishes square/non-square and cube/non-cube places. The
implementation below is a transparent arithmetic reconstruction of the
place-wise procedure, not an assertion that the compact verses specify
Python control flow. It selects the next digit by testing 9 down to 0,
using the expanded square or cube increment. No modern root function is
used. See research/ROOT_EXTRACTION.md for derivation, trace and limits.

Domain: nonnegative integers, no floating point; returns floor root and
remainder, along with a trace. For nonperfect powers the remainder is
explicit. Decimal extension is a separate derived scaling operation.

Related test files (module name present in file): [test_general_math.py](../tests/test_general_math.py)

### Class `RootStep`

One digit group: brought-down group, base root, remainder before/after.
[Class definition](../src/roots.py#L18-L25)

### Class `RootResult`

Integer root, leftover, and immutable extraction trace.
[Class definition](../src/roots.py#L28-L32)

### `square_root`

[Implementation lines 52–58](../src/roots.py#L52-L58)

```python
square_root(n)
```

AB 2.4: two-place groups, double the accumulated root, subtract square.

Example square_root(15625).root == 125; invariant n = root² + remainder.
The selected digit is maximal so remainder < 2*root+1.

### `cube_root`

[Implementation lines 61–68](../src/roots.py#L61-L68)

```python
cube_root(n)
```

AB 2.5: three-place groups; subtract 3b²d, 3bd² and d³.

Example cube_root(1953125).root == 125; n = root³ + remainder.
The remainder is less than (root+1)³-root³. No negative input is
accepted by this particular magnitude-extraction profile.

## `series`

[Source module](../src/series.py) · [Research context](../research/SERIES.md)

श्रेढीगणित — arithmetic accumulation, AB 2.19, 2.22–23.

Exact rational arithmetic is used to represent halves and sixths without
rounding. Formulas are direct translations into operations; the finite
sum identities in the documentation are independently derived checks.

Related test files (module name present in file): [test_cycle07.py](../tests/test_cycle07.py) · [test_general_math.py](../tests/test_general_math.py)

### `progression_sum`

[Implementation lines 14–22](../src/series.py#L14-L22)

```python
progression_sum(first, increment, n)
```

AB 2.19: middle value times count, or half count times endpoints.

The empty-series value 0 is an explicit software extension. Example:
progression_sum(3,4,5) == 55. Signed increments are representational
extensions; the source describes accumulated amounts.

### `square_sum`

[Implementation lines 25–28](../src/series.py#L25-L28)

```python
square_sum(n)
```

AB 2.22: 1²+...+n² = n(n+1)(2n+1)/6.

### `cube_sum`

[Implementation lines 31–34](../src/series.py#L31-L34)

```python
cube_sum(n)
```

AB 2.22: sum of cubes is square of the sum of the first n integers.

### `pair_product_sum`

[Implementation lines 37–44](../src/series.py#L37-L44)

```python
pair_product_sum(values)
```

AB 2.23: half the difference of squared sum and sum of squares.

For values [2,3,4], return 26, the sum of products of distinct pairs.
The empty/singleton input gives zero by the same identity.

## `units`

[Source module](../src/units.py) · [Research context](../research/SANSKRIT_TRIGONOMETRY.md)

Native angular units and explicit rational input conversion.

Source: सूर्यसिद्धान्त 1.28 (angular subdivisions), 1.11–12 (time).
A कला is an angular measure, whereas a scaled ordinate is a length in
units of the tabular circle. The two must not be interchanged merely
because both are represented by fractions. A प्राण is a time duration.

All functions return exact Fraction values; no implicit binary floating
point conversion is accepted. Strings such as '698.5' and Decimal values
are accepted so callers can retain decimal intent. Negative unwrapped
angles and durations are supported; normalization is always explicit.

Related test files (module name present in file): see full suite; no individual test-file association asserted.

### `rational`

[Implementation lines 28–42](../src/units.py#L28-L42)

```python
rational(value: Number) -> Fraction
```

Convert an exact input to Fraction; reject float, bool and nonfinite values.

Raises TypeError for unsupported types and ValueError for invalid strings,
nonfinite decimals or a zero denominator. Floats must be intentionally
converted to decimal strings by the calling boundary, not by this library.

### `degrees_to_kala`

[Implementation lines 45–47](../src/units.py#L45-L47)

```python
degrees_to_kala(degrees: Number) -> Fraction
```

SS 1.28: multiply degree-sized भाग by 60; do not wrap the result.

### `kala_to_degrees`

[Implementation lines 50–52](../src/units.py#L50-L52)

```python
kala_to_degrees(kala: Number) -> Fraction
```

SS 1.28: divide कला by 60, preserving sign and full revolutions.

### `normalize_kala`

[Implementation lines 55–57](../src/units.py#L55-L57)

```python
normalize_kala(kala: Number) -> Fraction
```

Return the unique cyclic representative in [0, 21600).

## `lilavati_progression_and_solids`

[Source module](../src/lilavati_progression_and_solids.py) · [Research dossier](../research/lilavati/LILAVATI_CYCLE_08.md) · [Tests](../tests/test_cycle08.py)

### `progression_count`

`progression_count(total, first, increment)` · [Source lines](../src/lilavati_progression_and_solids.py#L15-L37)

LIL-128: recover गच्छ from सर्वधन, मुख and positive चय.

Multiply the total by twice the increment; add the square of the
difference between half the increment and the first term. Extract its
root, remove the first term, restore half the increment, divide by the
increment. Return the exact positive integer count. The positive first
term, increment and total restrictions and integer-result check are
explicit software domain guards. Constant/decreasing progressions and
irrational or fractional counts are not supported by this profile.
Example: progression_count(360, 3, 2) == 18.

### `metre_class_counts`

`metre_class_counts(positions)` · [Source lines](../src/lilavati_progression_and_solids.py#L40-L55)

LIL-133–134: सम, अर्धसम and विषम counts in the four-pāda model.

Obtain the गुण-वर्ग result with multiplier 2 for the stated number of
syllabic positions, using the earlier odd/even operation procedure.
Let m denote the resulting number of possible pāda patterns. Return
(m, m*m-m, m**4-m*m). Four equal-length pādas and two alternatives
per position are the textual model; lexical/metrical validity is not
tested. Zero positions is excluded from this source profile.
Example: metre_class_counts(8) == (256,65280,4294901760).

### `right_side_root`

`right_side_root(first, second, missing='karna')` · [Source lines](../src/lilavati_progression_and_solids.py#L58-L74)

LIL-135–136: भुजा, कोटि, कर्ण from two perpendicular quantities.

With missing='karna', first and second are the two perpendicular legs.
With missing='koti' or 'bhuja', first is the known leg and second is
the hypotenuse. All lengths must be positive, with hypotenuse > leg.
Return the exact positive Karani, even if no rational root exists.
Does not apply to arbitrary nonperpendicular triangles.

### `pointed_excavation`

`pointed_excavation(base_area, depth)` · [Source lines](../src/lilavati_progression_and_solids.py#L77-L91)

LIL-217 and 219: सूचीखात = one third of the corresponding समखात.

Input an already calculated mouth area in squared length units and
depth in the same length unit. Return (uniform prism volume, pointed
volume). The model assumes a pointed solid with similar parallel
sections decreasing linearly toward its apex; arbitrary irregular
excavations cannot be recovered from these two values alone.
Example: pointed_excavation(144,9) == (1296,432).

### `brick_course_measure`

`brick_course_measure(length, width, height, brick_length, brick_width, brick_height, angula_per_hasta=24)` · [Source lines](../src/lilavati_progression_and_solids.py#L94-L113)

LIL-220–222: चिति volume, इष्टका volume, number and courses (स्तर).

Construction dimensions are supplied in हस्त; brick dimensions in
अङ्गुल. Convert each brick dimension before multiplying. Return
(construction_volume, brick_volume, brick_count, courses), all exact
fractions. The default 24 comes from LIL-5–8 measurement definitions.
This is volume-based arithmetic, not an exact tiling or mortar model;
fractional counts/courses are retained without rounding. Changing the
conversion factor is an explicit caller-controlled profile extension.
Example: (8,5,3,18,12,3) -> (120,3/64,2560,24).


## `prime_research`

[Source](../src/prime_research.py) · [Research dossier](../research/PRIME_NUMBER_RESEARCH.md) · [Tests](../tests/test_prime_research.py).

### `modular_power`

`modular_power(base, exponent, modulus)` · [Source lines](../src/prime_research.py#L49-L57)

Adapt the LIL-130 operation stack by taking शेष after every operation.
Requires nonnegative integer exponent, positive integer modulus and integer
base. Negative bases are reduced to the canonical remainder. For modulus
one return zero. No claim that modular powering appears in the source verse.

### `residue_evidence`

`residue_evidence(n, base=2)` · [Source lines](../src/prime_research.py#L66-L94)

Return a mathematically sufficient composite witness or INCONCLUSIVE.
For odd n>=3, split n−1 by successive halving into 2^s*d with d odd.
Form base^d mod n by the derived गुण-वर्ग stack and square residues.
A nontrivial square root of unity exposes a proper common divisor of
n and x−1 or x+1. Failure of the terminal power to be unity is another
composite witness (proof in the dossier); it need not yield a factor.
Early ±1 is inconclusive, not a prime proof. Modern strong probable-prime
testing is equivalent as a comparator; not attributed to the source.

### `exact_wheel`

`exact_wheel(n)` · [Source lines](../src/prime_research.py#L115-L123)

Exact factor search using derived 2×3×5 candidate wheel and square bound.
All primes are proven by exhausting possible divisors through sqrt(n),
without a floating root. Composite outputs always include a factor.
Integers less than two are outside the primality experiment domain.

### `exact_hybrid`

`exact_hybrid(n, *, recover_factor=False)` · [Source lines](../src/prime_research.py#L126-L141)

Exact hybrid. Small divisors first, then derived base-two residue test.
If a composite witness gives no factor, optional recover_factor runs the
exact wheel. Every inconclusive residue result must run the exact wheel;
thus no bounded or unbounded prime claim depends on probable-prime status.
Returns method, factor if obtained, trial divisions and modular products.
Counts exclude gcd remainder steps and loop/control overhead.

### `prime_product_index`

`prime_product_index(maximum)` · [Source lines](../src/prime_research.py#L144-L159)

Construct prefix products of all primes up to floor sqrt(maximum).
The index is prepared by exact_wheel, not an external prime oracle.
Entry k contains the product of all primes <= k. This is the project's
earlier derived exact common-product approach, not a Sanskrit quotation.
Storage grows with the chosen bound; do not treat it as a scalable
arbitrary-precision primality algorithm. Return immutable tuple.

### `prime_product_factor_at_bound`

`prime_product_factor_at_bound(n, index, bound)` · [Source lines](../src/prime_research.py#L162-L182)

Return None for prime or a proper factor using a complete trusted index.
Caller supplies exact floor sqrt(n), checked against consecutive squares;
this is efficient for a consecutive scan. Index must originate from
prime_product_index and cover the bound. If common divisor equals n,
find the first prefix whose common divisor exceeds one. Its transition
introduces exactly one prime, hence gives a proper factor. Binary search
of the monotone prefix predicate is an editorial algorithm, not a verse.
A proper returned divisor may be composite; no full prime factorization.

### `prime_product_factor`

`prime_product_factor(n, index)` · [Source lines](../src/prime_research.py#L185-L192)

Standalone exact common-product query, using native वर्गमूल for bound.
Requires an index built by prime_product_index with sufficient coverage.
Returns None for prime; otherwise a proper divisor (not necessarily prime).


## `prime_factor_constructions`

[Research](../research/PRIME_FACTOR_CONSTRUCTIONS.md) · [Source](../src/prime_factor_constructions.py) · [Tests](../tests/test_prime_factor_constructions.py)

### `build_candidate_tree`

`build_candidate_tree(maximum)` · [Source lines](../src/prime_factor_constructions.py#L28-L49)

Build a 2/3/5-screened product tree, excluding 2,3,5 themselves.

Small factors are handled separately on query. For any composite n<=maximum,
its least prime factor is either 2,3,5 or one of these candidate leaves.
Composite leaves are deliberately retained; no prime generation is used.
A one-only tree represents an empty candidate row. Native digit-wise root
supplies the bound. Storage is smaller than keeping every growing prefix,
but still scales with the bound; not a scalable arbitrary-size prime oracle.

### `tree_factor`

`tree_factor(n, tree, *, least=False)` · [Source lines](../src/prime_factor_constructions.py#L52-L76)

None for prime, otherwise a proper divisor, for 2<=n<=tree.maximum.

When least=True always return the smallest prime factor. Default may
return a composite proper divisor. Use fixed root product for all queries,
independent of n's individual root. If gcd equals n, descend to the first
nonunit leaf, which must be prime: its smaller prime factors would have
already occurred otherwise. If that leaf equals n, n is prime. This also
handles primes at or below the global bound without a false rejection.
A trusted, complete tree built by build_candidate_tree is required.

### `tree_factorization`

`tree_factorization(n, tree)` · [Source lines](../src/prime_factor_constructions.py#L79-L93)

Return the sorted complete prime factorization, preserving multiplicity.

Recursively divide by exact factors; no probable-prime leaves. Use the
same trusted tree to classify every smaller cofactor. Iterative stack
avoids recursion limits. E.g. 341 -> (11,31).

### `selection_failure`

`selection_failure(n, tree)` · [Source lines](../src/prime_factor_constructions.py#L96-L106)

Derived shortcut for first nondivisible selection count C(n,k).

The first k<=floor sqrt(n) with n not dividing C(n,k) is the least prime
factor p, and C(n,p) mod n = n/p. Return (p,n//p), or None for prime.
This computes the consequence without constructing huge coefficients.
It reuses exact least-factor search, so is NOT an independent faster
primality algorithm. The derivation is documented in the dossier.

### `near_square_factor`

`near_square_factor(n, span=64)` · [Source lines](../src/prime_factor_constructions.py#L111-L135)

AB 2.24-derived difference-of-squares search in a bounded interval.

Search a from ceil sqrt(n) to ceil sqrt(n)+span-1, using only the parity
compatible with odd n and three necessary square-residue filters.
Returns (proper factor or None, candidate checks, exact root checks).
Even n>2 returns 2. Failure is INCONCLUSIVE, not a primality proof.
Trivial factor 1 is excluded. Filters are derived optimizations.

### `cyclic_factor_evidence`

`cyclic_factor_evidence(n, max_steps=100)` · [Source lines](../src/prime_factor_constructions.py#L138-L155)

Compare completed वर्गप्रकृति unit solution with intermediate states.

Return (final factor, any state factor, state count, final x bit length,
composed_negative_one). For each exact state x²−ny²=k, common divisors
of x or |k| with n can yield proper factors. The final unit solution
gives common divisors of x−1 and x+1. All factors are independently
checked. Existing solver runs fully first; this is postprocessing, not
an early-stop speed claim. Solver errors propagate; missing factors
are inconclusive. Squares and invalid inputs are rejected by solver.



## `prime_square_screen`

[Research](../research/PRIME_SQUARE_BLOCKS.md) · [Tests](../tests/test_prime_square_screen.py)

### `square_table`

`square_table(limit)` · [Source](../src/prime_square_screen.py#L13-L19)

Ascending squares and inverse map via (k+1)^2-k^2=2k+1.

### `build_square_screen`

`build_square_screen(maximum, span=4)` · [Source](../src/prime_square_screen.py#L33-L41)

Prepare trusted candidate tree and odd-increment square table.
Table covers n<=maximum and all a²-n for span positions from ceil sqrt(n).
span is a nonnegative count of consecutive positions, not a time budget.

### `screened_factor`

`screened_factor(n, prepared, mode='square')` · [Source](../src/prime_square_screen.py#L43-L70)

Exact proper divisor or None for prime, within prepared range.
Modes: wheel (2/3/5 lookup only), square (table), residue_square
(mod120 gate), difference (bounded square difference then tree).
A failed square/difference screen NEVER establishes primality.

### `square_residue_classes`

`square_residue_classes(modulus)` · [Source](../src/prime_square_screen.py#L72-L75)

Square residues of numbers coprime to 30, for multiples of 30.

### `build_square_block_tree`

`build_square_block_tree(maximum)` · [Source](../src/prime_square_screen.py#L87-L109)

Full block via four square differences, not eight candidate leaves.
(x²−196)(x²−64)(x²−16)(x²−4), x=30k+15.
Only the partial last block enumerates its <=8 residues. One is neutral.
No prime list, no overshoot beyond native floor sqrt(maximum).

### `square_block_factor`

`square_block_factor(n, tree, *, least=False)` · [Source](../src/prime_square_screen.py#L111-L131)

Exact classification and proper factor recovery; optional least prime factor.
First shared block and first shared candidate within it give the least
prime factor. Fixed products may include n itself if n is a small prime.


## `prime_group_products`

[Derived mathematical dossier](../research/PRIME_GROUP_PRODUCTS.md) · [Tests](../tests/test_prime_group_products.py).

### `group_offset_squares`

`group_offset_squares(blocks)` · [Source](../src/prime_group_products.py#L11-L18)

Pair the 8*blocks candidates about the centre of 30*blocks integers.
Return squares of positive distances from that centre; 4*blocks terms.
Block count is a positive integer. Offsets are reusable across all groups.

### `group_polynomial`

`group_polynomial(blocks)` · [Source](../src/prime_group_products.py#L21-L31)

Coefficients (constant first) of product(q-offset²), by successive
multiplication of linear factors. Derived exact polynomial, degree 4m.
No prime table or intermediate 30-block products needed.

### `group_product`

`group_product(start_block, blocks, method='paired')` · [Source](../src/prime_group_products.py#L34-L50)

Product of all coprime-to-30 candidates in m complete consecutive
blocks starting at block k, including neutral 1. k>=0, m>=1.
Paired: product of 4m square differences. Horner: reusable polynomial
evaluated at the centre square. Both are derived representations.

### `group_product_row`

`group_product_row(blocks, count, method='paired')` · [Source](../src/prime_group_products.py#L53-L87)

Return count complete consecutive grouped products from block zero.
Each group contains m 30-blocks. The paired and Horner methods reuse
offsets/coefficients and update the centre square by an arithmetic
difference. 'differences' uses a degree-8m finite-difference row:
initial 8m+1 polynomial samples, then additions only per new group.
For short rows, only required samples are computed. No asymptotic
sublinear product construction is asserted; exact output grows rapidly.

### `build_group_product_tree`

`build_group_product_tree(maximum, blocks=4, method='paired')` · [Source](../src/prime_group_products.py#L99-L123)

Construct exact grouped tree covering candidates <= floor sqrt(maximum).
Full groups are computed directly, without individual 30-block products.
A final partial group is built from complete 30-blocks and clipped residues;
neutral padding never introduces a divisor. No known prime list required.

### `grouped_factor`

`grouped_factor(n, tree, *, least=False)` · [Source](../src/prime_group_products.py#L126-L150)

None for prime or an exact proper divisor. For a trusted complete
grouped tree, first nonunit group then first dividing candidate returns
least prime factor. Direct division at leaf is an editorial optimization:
the smallest prime dividing n occurs before every composite multiple of it.
A fixed tree may contain n itself; only return None on that leaf if no
smaller divisor is found. No residue-only prime claim is made.


## `prime_modular_products`

[Research](../research/PRIME_MODULAR_PRODUCTS.md) · [Tests](../tests/test_prime_modular_products.py)

### `modular_group_product`

`modular_group_product(start_block, blocks, modulus)` · [Source](../src/prime_modular_products.py#L39-L52)

Return G_m(k) mod N from 4m paired factors; never form G_m(k).

All inputs integers: k>=0, m>=1, N>=2. Reduce centre and offset
differences before accumulation; every product of residues is <N².
Cached offset squares depend on the group width, not on N or its primes.
A zero residue is a valid exact result, not an error or a prime result.
Example: modular_group_product(0, 1, 77) == 0.

### `modular_group_row`

`modular_group_row(start_block, blocks, count, modulus)` · [Source](../src/prime_modular_products.py#L55-L70)

Yield residues of consecutive nonoverlapping complete groups.

Update centre square by श्रेढी: q' = q+2hx+h² (mod N), x'=x+h
(mod N), h=30m. Each emitted value equals the Cycle 12 exact group
product reduced modulo N. No full product row is stored.

### `modular_group_row_differences`

`modular_group_row_differences(start_block, blocks, count, modulus)` · [Source](../src/prime_modular_products.py#L73-L91)

Yield the same group residues using Cycle 12 finite differences.

Initialize at most 8m+1 samples modulo N, then update by additions
and remainders. Works over composite N as well: uses no modular
division. State contains O(m) residues, not unreduced group values.
When count is short, the initialization alone suffices.

### `modular_interval_product`

`modular_interval_product(bound, modulus, blocks=8)` · [Source](../src/prime_modular_products.py#L94-L115)

Product modulo N of all coprime-to-30 candidates <= bound.

Complete groups use paired products and the final incomplete group
is clipped explicitly. The integer 1 is neutral. No 2,3,5 factors
included. The accumulator may be zero; no need to multiply further.
This is a linear coverage procedure, not a sublinear factorial formula.

### `streaming_factor`

`streaming_factor(n, blocks=8, batch_groups=1, *, least=False)` · [Source](../src/prime_modular_products.py#L127-L165)

Exact prime classification (None) or a proper divisor, no prepared tree.

Check 2,3,5; use native floor sqrt(n), and return root of a square
immediately unless least=True. Visit only complete groups contained in
[1, floor sqrt(n)], and clip the final group. Accumulate up to
batch_groups group residues before a common-divisor check. If nonunit,
return a proper gcd (unless least=True); if gcd=n or least requested,
replay the implicated interval with direct division. Ascending traversal
guarantees the first dividing candidate is the least prime factor.
No full integer group or interval product, nor prime table is constructed.
Example: streaming_factor(77) == 7 (or another proper divisor by contract).
Worst-case visits O(sqrt(n)) candidates; not a new historical algorithm.

## `prime_multipoint_products`

[Source](../src/prime_multipoint_products.py) · [Research](../research/PRIME_MULTIPOINT_PRODUCTS.md) · [Tests](../tests/test_prime_multipoint_products.py)

### `polynomial_values`

`polynomial_values(coefficients, points, modulus)` · [Source lines](../src/prime_multipoint_products.py#L94-L108)

Evaluate a polynomial (constant coefficient first) at many points.

Build a tree of monic products (X-point), pass remainders down the tree.
Valid for integer modulus >=2 even when points repeat or differences are
nonunits. Empty point set returns empty tuple. Uses exact convolution;
no floating transforms, field-only interpolation, or modular division.

### `balanced_group_blocks`

`balanced_group_blocks(bound)` · [Source lines](../src/prime_multipoint_products.py#L111-L118)

Choose m near sqrt((B+1)/120), balancing 4m degree and B/(30m) points.

A planning heuristic derived from Cycle 12 dimensions, not a guarantee
of fastest wall-clock time. Uses the existing exact integer root.

### `shared_group_residues`

`shared_group_residues(start_block, blocks, count, modulus)` · [Source lines](../src/prime_multipoint_products.py#L121-L138)

Evaluate G_m(k+j*m) mod N for j=0..count-1 using ONE polynomial.

Construct degree-4m polynomial ∏(Q-d²); evaluate at each centre square
using the monic remainder tree. No direct 4m-factor scan per point.
Returns the complete group residues in ascending interval order.

### `shared_interval_product`

`shared_interval_product(bound, modulus, blocks=None)` · [Source lines](../src/prime_multipoint_products.py#L151-L163)

Product of all coprime-to-30 candidates <= bound, reduced modulo N.

Full groups evaluated together; a final clipped tail is scanned directly.
Default width balances degree and point count. Correct for any N>=2,
any bound>=0 and any positive group width; no prime table required.

### `shared_factor`

`shared_factor(n, blocks=None, *, least=False)` · [Source lines](../src/prime_multipoint_products.py#L166-L190)

Exact standalone proper factor (None for prime), no prime list.

Screen 2,3,5, then perfect squares (unless least=True). Evaluate all
complete groups via one shared polynomial; inspect gcds in ascending
order. Replay a nonunit group if gcd=n or least requested. Clip tail
exactly at floor sqrt(n). The default balanced group size reduces the
number of separately generated offsets and centre points to O(n^1/4),
but polynomial arithmetic has its own nonconstant cost. No claim of
constant-time primality or universal performance superiority.

### `adaptive_shared_factor`

`adaptive_shared_factor(n, *, least=False, cutoff_bound=100000)` · [Source lines](../src/prime_multipoint_products.py#L193-L222)

Combine early native screens, streaming for small bounds and shared evaluation.

For non-least requests, test four consecutive square-difference positions
starting at ceil sqrt(n). Check one initial 30-block group of eight blocks
before shared evaluation. With least=True, skip square/difference exits
and preserve the first dividing candidate. Threshold is an empirical
policy, not a source rule or universally optimal crossover. The shared
evaluator repeats the first group if the inexpensive precheck is clean.


## `prime_combined_resultant`

[Source module](../src/prime_combined_resultant.py) · [Research](../research/PRIME_COMBINED_RESULTANT.md) · [Tests](../tests/test_prime_combined_resultant.py)

### `polynomial_resultant`

`polynomial_resultant(a, b, modulus)` · [Source lines](../src/prime_combined_resultant.py#L31-L78)

Compute Res(A,B) mod N, or return a proper factor of N.

Constant-first coefficient lists. For nonzero A,B of degrees a,b,
R=A rem B (degree r), Res(A,B)=(-1)^(ab)lc(B)^(a-r)Res(B,R).
Use kuttaka to invert lc(B) only after mutual division proves it a unit.
If gcd(lc(B),N)>1, it is a proper factor (lc(B) is reduced and nonzero).
If the remainder is zero for nonconstant B, the resultant is zero.
The residue is exact even for composite N if all required inversions
exist. Returns an explicit factor instead of a residue otherwise.
This is a derived Euclidean resultant, not a historical Sanskrit rule.

### `combined_group_product`

`combined_group_product(start_block, blocks, count, modulus)` · [Source lines](../src/prime_combined_resultant.py#L81-L98)

Return the complete-group product via Res(H,F), or a proper factor.

H=product(Q-Q_j) monic; F=product(Q-d²). Both are monic even modulo
composite N, so their degrees cannot change at construction. The
resultant equals product(F(Q_j)), including repeated roots. No separate
F(Q_j) list is produced. A nonunit in the Euclidean recurrence is already
a valid compositeness witness. Empty group collection has product 1.

### `aggregate_shared_factor`

`aggregate_shared_factor(n, blocks=None, *, least=False)` · [Source lines](../src/prime_combined_resultant.py#L101-L123)

Cycle 14 evaluation with ONE aggregate gcd before group localization.

Residues are still produced separately; combine them and the exact tail
modulo n. If gcd=1, prime; if proper gcd and least=False, return it.
Otherwise localize first nonunit group; gcd=n is never returned as a factor.
No prime table and no candidates past floor sqrt(n). This control tests
whether aggregation alone is useful, distinct from the resultant method.

### `resultant_factor`

`resultant_factor(n, blocks=None, *, least=False)` · [Source lines](../src/prime_combined_resultant.py#L126-L146)

Exact factor/None via combined resultant, with safe localization.

Screen 2/3/5, squares; full group resultant and clipped tail. If a
proper factor is revealed by a nonunit or the final gcd, return it.
When gcd=n or least requested, use the existing exact shared evaluator
to locate the first divisor. For primes no per-group residues produced.


## `prime_classification` — Modern classification profile

[Research](../research/PRIME_CLASSIFICATION.md) · [Code](../src/prime_classification.py) · [Tests](../tests/test_prime_classification.py).

### `is_prime_bounded`

`is_prime_bounded(n)` · [Source lines](../src/prime_classification.py#L35-L56)

Exact Boolean classification for integers n < EXACT_LIMIT.

Reject unsupported larger inputs. For small n, exploit smaller established
bounds; use seven published bases below 2**64, then 12 or 13 prime bases.
This is the modern profile, not a historical Sanskrit algorithm.

### `odd_prime_flags`

`odd_prime_flags(limit)` · [Source lines](../src/prime_classification.py#L59-L73)

Exact odd-only sieve. Index i represents 2*i+1; 2 handled separately.

Returns bytearray of (limit+1)//2 entries; 1 is marked nonprime.
O(limit) storage in bytes with exact slice marking; modern batch profile.

### `primes_through`

`primes_through(limit)` · [Source lines](../src/prime_classification.py#L76-L81)

Return iterator over primes <= limit; exact sieve, no prior prime list.

### `verify_pocklington`

`verify_pocklington(cert)` · [Source lines](../src/prime_classification.py#L93-L112)

Verify F | n-1, F²>n, exact q primes and the Pocklington congruences.

No trust in the generator is needed. Factor primes are proven by the
published bounded profile, not merely probable-prime tests.

### `pocklington_certificate`

`pocklington_certificate(n, trial_limit=100000, witness_limit=64)` · [Source lines](../src/prime_classification.py#L115-L142)

Attempt proof using small factors of n-1 and an exact bounded cofactor.

Factoring n-1 is optional proof preparation, not factoring the input n.
Return certificate or None (inconclusive). No claim of universal success.

### `mersenne_is_prime`

`mersenne_is_prime(exponent)` · [Source lines](../src/prime_classification.py#L145-L156)

Exact Lucas–Lehmer test for 2**p-1 with a proven prime exponent.

For composite p the Mersenne number is composite. Exponents must lie
within the bounded profile and be computationally feasible for caller.

### `classify_prime`

`classify_prime(n, *, trial_limit=100000, exact_fallback=False)` · [Source lines](../src/prime_classification.py#L166-L183)

Primality-only dispatcher. Beyond finite MR bounds use proof or unknown.

Passing 13 fixed bases beyond their bound is not a proof or a quantified
random-error test. Explicit exact_fallback invokes Cycle 14, potentially
extremely expensive; default never does this silently.

### `shared_is_prime`

`shared_is_prime(n)` · [Source lines](../src/prime_classification.py#L186-L199)

Cycle 14 criterion, classification only: no composite-factor localization.

Retains the exact divisor boundary and shared product construction. The
use of stdlib gcd is an explicit software accelerator in this new profile.

## `prime_proofs`

[Source](../src/prime_proofs.py) · [Dossier](../research/PRIME_PROOFS.md) · [Tests](../tests/test_prime_proofs.py)

### `segmented_prime_flags`

`segmented_prime_flags(start, stop, *, segment_odds=32768)` · [Source lines](../src/prime_proofs.py#L13-L39)

Yield (first odd, bytearray flags) for odd numbers in inclusive range.

Each segment marks multiples of base primes through sqrt(stop). The prime
2 is not represented; use segmented_primes for enumeration. Memory is
O(sqrt(stop) + segment_odds) including the base sieve and prime table.
Negative/zero positions are not emitted. No fixed upper bound beyond
available memory and time; a huge stop may be impractical.

### `segmented_primes`

`segmented_primes(start, stop, *, segment_odds=32768)` · [Source lines](../src/prime_proofs.py#L42-L49)

Yield all primes in the inclusive range, without a full-range bitmap.

### `segmented_prime_count`

`segmented_prime_count(start, stop, *, segment_odds=32768)` · [Source lines](../src/prime_proofs.py#L52-L54)

Count primes in inclusive range using bounded odd-segment buffers.

### `verify_recursive_certificate`

`verify_recursive_certificate(cert)` · [Source lines](../src/prime_proofs.py#L81-L99)

Verify all recursive proof nodes; reject malformed factors/witnesses.

Accept the cubic bound only if the corresponding quadratic cannot have
positive integral roots. This is a BLS-style refinement derived in the
dossier. No assumption about the primality of an unverified cofactor.

### `recursive_prime_certificate`

`recursive_prime_certificate(n, *, trial_limit=10000, rho_steps=100000, witness_limit=64, max_depth=16)` · [Source lines](../src/prime_proofs.py#L117-L171)

Attempt a recursive n-1 proof, with cubic-bound refinement.

Factor preparation strips small primes then uses a bounded rho search
if necessary. An above-bound probable prime factor is accepted only
after its own verified certificate. Return None on any exhausted route;
not a compositeness conclusion. Global rho step budget; trial and
witness limits apply per node. Known small prime factors are reused.

### `classify_prime_extended`

`classify_prime_extended(n, **proof_options)` · [Source lines](../src/prime_proofs.py#L174-L188)

Return (status, method, certificate), exact or explicitly inconclusive.

Published bounded classifier and special Mersenne route are unchanged.
A failed strong witness proves compositeness. Passing the screen alone
above the bound never proves prime. Proof attempts are resource-bounded.

### `extend_certified_prime`

`extend_certified_prime(parent, digits, *, max_candidates=10000, witness_limit=64)` · [Source lines](../src/prime_proofs.py#L191-L216)

Construct a certified prime of a requested decimal length from a proof.

Search n=2*k*q+1, q=parent.n, starting at the requested lower bound.
This is a structured prime generator, NOT a proof for arbitrary input
primes or a uniform random/cryptographic prime generator. Require q^2
larger than the full decimal interval for the square-bound certificate.
Return None if the finite search budget is exhausted. The parent proof
is verified before use and every returned certificate is reverified.


## Cycle 19 optional compiled backend

[NativePrimeBackend](../src/prime_native_backend.py) exposes `derived_is_prime(n)` and `modern_is_prime(n)` with explicit domain checks. [C derived implementation](../native/derived/cycle14_gmp.c) · [C modern implementation](../native/modern/exact_gmp.c) · [Research](../research/PRIME_NATIVE_GMP_COMPARISON.md).


## `prime_dual_certificates`

[Research](../research/PRIME_DUAL_CERTIFICATES.md) · [Tests](../tests/test_prime_dual_certificates.py). Modern/derived proof profile.

### `quadratic_power`

`quadratic_power(pair, exponent, D, n)` · [Source](../src/prime_dual_certificates.py#L14-L22)

Power of x+y sqrt(D) in Z/nZ[T]/(T²-D), by pair composition.

### `jacobi`

`jacobi(a, n)` · [Source](../src/prime_dual_certificates.py#L25-L36)

Jacobi symbol, used for witness selection only, not a proof.

### `residue_classes`

`residue_classes(fminus, fplus)` · [Source](../src/prime_dual_certificates.py#L39-L48)

Return modulus and residues compatible with p=1 mod F-, p=±1 mod F+.

### `excluded_divisor_classes`

`excluded_divisor_classes(n, fminus, fplus, max_checks=64)` · [Source](../src/prime_dual_certificates.py#L51-L66)

Exact exclusion, or False if a possible divisor or budget remains.

No assumption that a tested residue representative is prime. The
order witnesses must establish the classes before using this result.

### `verify_dual_certificate`

`verify_dual_certificate(cert)` · [Source](../src/prime_dual_certificates.py#L83-L111)

Independent exact verifier; reject incomplete witness/coverage data.

### `dual_prime_certificate`

`dual_prime_certificate(n, *, trial_limit=10000, rho_steps=100000, child_steps=20000, max_checks=64, witness_limit=64)` · [Source](../src/prime_dual_certificates.py#L134-L166)

Attempt both-sided proof, bounded factor preparation of n±1.

Same D for every plus witness; separate witnesses for each q permitted.
None means inconclusive. Not a general arbitrary-size proof engine.


## `prime_trace_certificates`

[Source](../src/prime_trace_certificates.py) · [Dossier](../research/PRIME_TRACE_CERTIFICATES.md) · [Tests](../tests/test_prime_trace_certificates.py).

### `quadratic_trace`

`quadratic_trace(t, exponent, n)` · [Source](../src/prime_trace_certificates.py#L17-L29)

V_0=2, V_1=t, V_(k+1)=t V_k−V_(k−1), via binary doubling.

Works over any integer modulus >=2, including composites. No inversions.
Two modular products per bit, maintaining the consecutive pair V_k,V_k+1.

### `plus_order_trace`

`plus_order_trace(n, D, q, x, y)` · [Source](../src/prime_trace_certificates.py#L32-L42)

Check norm-one order witness per prime divisor of odd n.

q primality and q**e divisibility are separate certificate conditions.
Trace 2 mod p implies alpha=1 mod p in the quadratic algebra, because
p is odd, D is a unit and x^2-D*y^2=1. No primality conclusion alone.

### `NativeTraceBackend.trace`

`NativeTraceBackend.trace(self, t, exponent, n)` · [Source](../src/prime_trace_certificates.py#L53-L59)

Exact GMP trace with the same domain as quadratic_trace.

### `NativeTraceBackend.pair_trace`

`NativeTraceBackend.pair_trace(self, x, y, D, exponent, n)` · [Source](../src/prime_trace_certificates.py#L61-L67)

GMP full quadratic-pair control; return twice its first coordinate.

### `NativeTraceBackend.plus_order`

`NativeTraceBackend.plus_order(self, n, D, q, x, y)` · [Source](../src/prime_trace_certificates.py#L69-L72)

Check a PLUS witness with GMP, not the primality of n or q.

### `verify_trace_certificate`

`verify_trace_certificate(cert, *, plus_check=plus_order_trace)` · [Source](../src/prime_trace_certificates.py#L75-L104)

Exact dual certificate verification using trace order conditions.

Child proofs use the unchanged recursive verifier. The trace test may
accept additional valid order witnesses compared with full pair equality
mod n, but still proves every required order modulo each prime divisor.
plus_check is a trusted arithmetic implementation, not untrusted input.

### `PreparationBudget.step`

`PreparationBudget.step(self, x, c, n)` · [Source](../src/prime_trace_certificates.py#L116-L119)



### `bounded_rho`

`bounded_rho(n, budget, *, batched=True, batch=64)` · [Source](../src/prime_trace_certificates.py#L122-L156)

Floyd control or Brent batched-GCD rho, same evaluation budget.

Return a proper factor or None. Used only to prepare n±1 proof evidence.
This is established modern factor preparation, not a new theorem.

### `shared_budget_certificate`

`shared_budget_certificate(n, *, rho_evaluations=300000, trial_limit=10000, dual=True, batched=True, max_checks=64, witness_limit=64, max_depth=16, plus_check=plus_order_trace)` · [Source](../src/prime_trace_certificates.py#L159-L229)

Attempt single/dual certificate with one global rho-evaluation budget.

All child factor preparation uses the same counter; two-sided allocation
starts with half for n-1 (unused capacity is returned), then n+1. The
single-sided route can spend all evaluations on n-1. Trial and witness
work is separately measured/limited per node, so equal rho counts are not
identical total work. Return (certificate or None, measured preparation).

## `prime_elliptic_certificates` — modern

[Source](../src/prime_elliptic_certificates.py) · [Dossier](../research/PRIME_ELLIPTIC_CERTIFICATES.md) · [Tests](../tests/test_prime_elliptic_certificates.py)

### `elliptic_add`

`elliptic_add(P, Q, A, n)` · [Source lines](../src/prime_elliptic_certificates.py#L35-L53)

Affine addition with invertible denominator; None denotes infinity.

Nonunit denominators raise ValueError instead of assuming a field.
Callers must supply points of the same nonsingular short Weierstrass curve.
Every successful operation commutes with reduction modulo each prime p|n.

### `elliptic_mul`

`elliptic_mul(k, P, A, n)` · [Source lines](../src/prime_elliptic_certificates.py#L56-L63)

Binary point multiplication; preserves unit-denominator guard.

### `elliptic_order_bound`

`elliptic_order_bound(n)` · [Source lines](../src/prime_elliptic_certificates.py#L66-L70)

Conservative integer upper bound on (n^(1/4)+1)^2, no floats.

### `verify_elliptic_certificate`

`verify_elliptic_certificate(c)` · [Source lines](../src/prime_elliptic_certificates.py#L73-L90)

Exact certificate verifier, independent of CM/order search.

Affine finite point stays finite modulo every divisor. If qP=O with
certified prime q above the bound, every prime divisor p of n has
curve group order >=q. Hasse excludes p<=sqrt(n), so n is prime.
Nonunit denominator, malformed record or unsupported child rejects.

### `cm_candidate_orders`

`cm_candidate_orders(n, D)` · [Source lines](../src/prime_elliptic_certificates.py#L117-L153)

Candidate orders under primality assumption from norm equations.

For D=-4,-8 solve a²+|D|/4*b²=n; odd D solve t²+|D|v²=4n.
Cornacchia Euclidean reduction; check each integer representation.
D=-3 and -4 include the extra unit twists. No order is trusted by verifier.

### `cm_prime_certificate`

`cm_prime_certificate(n, *, trial_limit=10000, max_nodes=128, max_depth=40, point_limit=12)` · [Source lines](../src/prime_elliptic_certificates.py#L175-L220)

Restricted CM search with trial division only for candidate orders.

Return (certificate, counters), or (None, counters) on failed/exhausted
search. For each norm equation try candidate orders, strip small primes,
and use the remaining probable prime q only if recursively proved. No
factoring of n±1 required; no full CM polynomial database, no rho or ECM.
Bounded search is not a universal decision procedure. For n within the
published leaf bound this interface returns None (use bounded classifier).

## Cycle 23 modern CM search

[Research](../research/PRIME_EXPANDED_ELLIPTIC.md) · [Source](../src/prime_expanded_elliptic.py)

### `ProjectiveBackend.mul`

`ProjectiveBackend.mul(self, k, P, A, n)` · [Source](../src/prime_expanded_elliptic.py#L52-L53)

See module contract; search only.

### `ProjectiveBackend.affine_mul`

`ProjectiveBackend.affine_mul(self, k, P, A, n)` · [Source](../src/prime_expanded_elliptic.py#L54-L56)

Same GMP arithmetic affine benchmark control, not proof API.

### `expanded_orders`

`expanded_orders(n, D)` · [Source](../src/prime_expanded_elliptic.py#L67-L88)

Proposed CM orders from a norm equation, not a trusted curve order.

### `cm_j_roots`

`cm_j_roots(n, D)` · [Source](../src/prime_expanded_elliptic.py#L91-L98)

Linear and quadratic class polynomial roots, explicitly checked.

### `expanded_curves`

`expanded_curves(n, D)` · [Source](../src/prime_expanded_elliptic.py#L101-L109)

Generate candidate curves and twists; actual point orders checked later.

### `expanded_cm_certificate`

`expanded_cm_certificate(n, *, trial_limit=10000, max_nodes=128, max_depth=40, point_limit=12, backend=None, discriminants=DISCRIMINANTS, rho_evaluations=0, rho_per_order=100000)` · [Source](../src/prime_expanded_elliptic.py#L112-L166)

Bounded expanded CM search. Same trusted affine verification as Cycle 22.

Optional projective GMP arithmetic only changes generation. No claim
of complete CM search or production fastECPP performance.

## SC-14 — Dynamic chart

[`DynamicCurveSearch.orders` and `dynamic_residuals`](../src/siddhanta_cakra/dynamic.py); [`dynamic_prime`](../src/siddhanta_cakra/sc14_search.py). [Dossier](../shared/dossiers/siddhanta-cakra/cycle-14/README.md). Optional hit audit and feedback region scheduling; unchanged SC11 verifier.

## SC-15 — Transformational chart

[`CharacterChart`, `RootBasis`, `TransformCurveSearch`, `neighbor_support`, `diagonal_axes`, `inverse_axes`, `transport_axes`, `scale_curve_point`](../src/siddhanta_cakra/transform.py); [`transformational_prime`](../src/siddhanta_cakra/sc15_search.py). [Dossier](../shared/dossiers/siddhanta-cakra/cycle-15/README.md). Independent verifier and proof algorithms unchanged.

## SC-16–17

[Relationship search](../src/siddhanta_cakra/sc16_search.py), [reverse search](../src/siddhanta_cakra/sc17_search.py), [reverse norm helpers](../src/siddhanta_cakra/reverse.py). Independent verifier remains unchanged.

## SC-18 — Direct determination

[`Determination`, `basis_primes`, `signed_trace_pass`, `trace_value`, `shared_support`](../src/siddhanta_cakra/determination.py), [C implementation](../native/derived/sc18_determination.c), [dossier](../shared/dossiers/siddhanta-cakra/cycle-18/README.md). Separate candidate API; native rotated default, GMP and exact MR comparison modes. No change to legacy proof API.

## SC-19 — Direct determination

[`Maha`, `predecessor_pass`](../src/siddhanta_cakra/maha.py); [native kernel](../native/derived/sc19_determination.c); [dossier](../shared/dossiers/siddhanta-cakra/cycle-19/README.md). Separate candidate API; no change to SC18 or earlier proof APIs.

## SC-20 — Direct numerical micro-chart

[`Micro`](../src/siddhanta_cakra/micro.py), [native chart implementation](../native/derived/sc20_micro.inc), [tests](../tests/test_sc20.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-20/README.md). `pack`, `run_buffer`, `run`, `close`, `table_bytes`; native unsigned 64-bit buffer only, candidate above coverage, separate modern controls. Selected-layout memory excludes allocator and prime-product basis. SC19 arbitrary-precision path unchanged.

## SC-21 — Adaptive direct determination

[`Gati`](../src/siddhanta_cakra/gati.py), [native implementation](../native/derived/sc21_gati.inc), [tests](../tests/test_sc21_gati.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-21/README.md). Native uint64 buffer only; `power`, `trace`, `adaptive`, `live`, their expanded exclusion profiles, and arithmetic ablations. `set_policy` validates a 32-bucket policy; `probe` is an untimed diagnostic only. SC20 and earlier public functions remain unchanged. Modern comparison/validation modes are separate.

## SC-22 — Successive-state determination

[`Trikala`](../src/siddhanta_cakra/trikala.py), [native source](../native/derived/sc22_trikala.inc), [tests](../tests/test_sc22_trikala.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-22/README.md). `run`, `run_buffer`, `power_probe`; native uint64. Conditional predecessor and feedback profiles; adaptive-chain does not enforce the stronger predicate on every input. Earlier APIs unchanged.

## SC-23 — Rhythmic state determination

[`Laya`](../src/siddhanta_cakra/laya.py), [native source](../native/derived/sc23_laya.inc), [tests](../tests/test_sc23_laya.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-23/README.md). Optional prefix and rhythm profiles; exact coverage unchanged.

## SC-24 — Synchronized rhythm determination

[`Samanvaya`](../src/siddhanta_cakra/samanvaya.py), [native source](../native/derived/sc24_samanvaya.inc), [tests](../tests/test_sc24_samanvaya.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-24/README.md). Optional synchronized, sevenfold, leading-state, native and feedback profiles. Prior public APIs unchanged; exact through B² and candidate above.

## SC-25 — Unified direct determination

[`Ekikrta`](../src/siddhanta_cakra/ekikrta.py), [native implementation](../native/derived/sc25_ekikrta.inc), [tests](../tests/test_sc25_ekikrta.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-25/README.md). Optional fused, split, bitmap, prefix, Montgomery and live profiles.

## SC-26 — Simultaneous direct determination

[`Bahu`](../src/siddhanta_cakra/bahu.py), [native kernel](../native/derived/sc26_bahu.inc), [tests](../tests/test_sc26_bahu.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-26/README.md). Optional progression, adjacent and exact-key reuse, staged and selective group profiles; no changes to earlier API defaults.

## SC-27 — Minimum arithmetic

[`Samksepa`](../src/siddhanta_cakra/samksepa.py), [native kernel](../native/derived/sc27_samksepa.inc), [tests](../tests/test_sc27_samksepa.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-27/README.md).

## SC-28 — Fundamental determination

[`Mula`](../src/siddhanta_cakra/mula.py), [native kernel](../native/derived/sc28_mula.inc), [tests](../tests/test_sc28_mula.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-28/README.md). `run`, `run_buffer`; `order` is optional default, `joint`, `joint_order` experimental, `power_audit`, `trace_audit` diagnostic only. Prior APIs unchanged.

## SC-29 — Generalized order intersection

[`Vyapaka`](../src/siddhanta_cakra/vyapaka.py), [native kernel](../native/derived/sc29_vyapaka.inc), [tests](../tests/test_sc29_vyapaka.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-29/README.md). `baseline`, `smooth`, `post`, `shared` profiles; exact status only after verified order exclusion. Earlier defaults unchanged.

## SC-30 — Invariant-state determination

[Abheda API](../src/siddhanta_cakra/abheda.py), [native SC kernel](../native/derived/sc30_abheda.inc), [reference-only kernel](../native/modern/sc30_reference.inc), [tests](../tests/test_sc30_abheda.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-30/README.md). `baseline`, `observed`, `positions`, `remaining`; `Reference.reference` is external benchmarking only.

## SC-31 — Symmetry

[Sammiti API](../src/siddhanta_cakra/sammiti.py), [kernel](../native/derived/sc31_sammiti.inc), [tests](../tests/test_sc31_sammiti.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-31/README.md). Optional symmetry, positions, remaining profiles.

## SC-32 — Combined determination

[`Purna`](../src/siddhanta_cakra/purna.py), [native](../native/derived/sc32_purna.inc), [tests](../tests/test_sc32_purna.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/README.md). Optional `pruned`, `radical`, `selective`; inherited profiles preserved.

## SC-32-R — Exact rank

[`Rank`](../src/siddhanta_cakra/rank.py), [native chart](../native/derived/sc32_rank.c), [reference](../native/modern/sc32_rank_reference.cpp), [tests](../tests/test_sc32_rank.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank/README.md). `nth`, `count`; separate library.

## SC-32-R2 — Optimized rank

[`Rank2`](../src/siddhanta_cakra/rank2.py), [native kernel](../native/derived/sc32_rank2.inc), [tests](../tests/test_sc32_rank2.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2/README.md). Guided adaptive wheel default; earlier APIs unchanged.

## SC-32-R2-V1 — Exact arbitrary rank

[`Rank2V1`](../src/siddhanta_cakra/rank2_v1.py), [native](../native/derived/sc32_rank2_v1.inc), [tests](../tests/test_sc32_rank2_v1.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v1/README.md). Existing APIs unchanged.

## SC-32-R2-V2

[`Rank2V2`](../src/siddhanta_cakra/rank2_v2.py), [kernel](../native/derived/sc32_rank2_v2.inc), [tests](../tests/test_sc32_rank2_v2.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v2/README.md).

## SC-32-R2-V3

[Rank2V3](../src/siddhanta_cakra/rank2_v3.py), [native](../native/derived/sc32_rank2_v3.inc), [tests](../tests/test_sc32_rank2_v3.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v3/README.md).

## SC-32-R2-V4

[Rank2V4](../src/siddhanta_cakra/rank2_v4.py), [native](../native/derived/sc32_rank2_v4.inc), [tests](../tests/test_sc32_rank2_v4.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v4/README.md).

## SC-32-R2-V5

[Rank2V5](../src/siddhanta_cakra/rank2_v5.py), [native](../native/derived/sc32_rank2_v5.inc), [tests](../tests/test_sc32_rank2_v5.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v5/README.md).

## SC-32-R2-V6

[`Rank2V6`](../src/siddhanta_cakra/rank2_v6.py), [kernel](../native/derived/sc32_rank2_v6.inc), [tests](../tests/test_sc32_rank2_v6.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v6/README.md). Optional auto, retirement, last-reader and word profiles.

## SC-32-R2-V7

[`Rank2V7`](../src/siddhanta_cakra/rank2_v7.py), [kernel](../native/derived/sc32_rank2_v7.inc), [tests](../tests/test_sc32_rank2_v7.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v7/README.md).

## SC-32-R2-V8

[`Rank2V8`](../src/siddhanta_cakra/rank2_v8.py), [kernel](../native/derived/sc32_rank2_v8.inc), [tests](../tests/test_sc32_rank2_v8.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v8/README.md). Cached immutable wheel only; each rank chart independently constructed.

## SC-32-R2-V9

[`Rank2V9`](../src/siddhanta_cakra/rank2_v9.py), [native source](../native/derived/sc32_rank2_v9.inc), [tests](../tests/test_sc32_rank2_v9.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v9/README.md).

## SC-32-R2-V10

[`Rank2V10`](../src/siddhanta_cakra/rank2_v10.py), [native](../native/derived/sc32_rank2_v10.inc), [tests](../tests/test_sc32_rank2_v10.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v10/README.md).

## SC-32-R2-V11

[`Rank2V11`](../src/siddhanta_cakra/rank2_v11.py), [native](../native/derived/sc32_rank2_v11.inc), [tests](../tests/test_sc32_rank2_v11.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v11/README.md).

## SC-32-R2-V12

[`Rank2V12`](../src/siddhanta_cakra/rank2_v12.py), [native](../native/derived/sc32_rank2_v12.inc), [modern references](../native/modern/sc32_v12_reference.cpp), [actual library harness](../tools/benchmark_sc32_rank2_v12_external.py), [tests](../tests/test_sc32_rank2_v12.py). V11 is stable; V12 experimental.

## SC-32-R2-V13

[`Rank2V13`](../src/siddhanta_cakra/rank2_v13.py), [native](../native/derived/sc32_rank2_v13.inc), [tests](../tests/test_sc32_rank2_v13.py), [dossier](../shared/dossiers/siddhanta-cakra/cycle-32/rank2-v13/README.md).
