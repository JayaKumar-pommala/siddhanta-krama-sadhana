# Expanded native astronomical API

The [consolidated 102-locus anthology](../research/SANSKRIT_VERSES.md) contains individually translated Sanskrit verses, and the [Sanskrit source supplement](../research/ASTRONOMICAL_MATHEMATICS.md) gives the original root-text excerpts, English translations, conceptual meaning, formulas and limitations. The functions below implement only the listed subproblems. Import from `src.astronomy_math`, retaining the existing `src` package. All angular inputs are कला unless otherwise stated. All time inputs and outputs are labelled प्राण, नाडी or days. Scaled ordinates use त्रिज्या=3438 and are not angles. Fractions are exact for rational arithmetic; irrational square roots are evaluated at 40-digit Decimal precision, then may be converted to a rational representation of that finite approximation. Float and bool inputs are rejected by the existing `rational` boundary. No modern trigonometric functions or external astronomy libraries are used.

| API | Arguments | Output and limits |
|---|---|---|
| `shadow_triangle(g,s)` | Positive gnomon, nonnegative shadow, same units | Hypotenuse, exact fraction or Decimal |
| `equinox_latitude(g,s)` | Positive gnomon, signed equinoctial noon shadow | Tuple (signed अक्ष in कला, अक्षज्या, लम्बज्या) |
| `noon_shadow(phi,delta,g=12)` | Signed latitude/declination and gnomon; actual parameter name `gnomon` | (signed shadow, hypotenuse); rejects nonilluminated noon |
| `day_circle(delta)` | Signed declination within quadrant | Radius in scaled units |
| `day_night(phi,delta,ahoratra=21600)` | Signed latitude and declination, explicit cycle duration in प्राण | `DayNight(day,night,state)`; fixed-cycle default; polar boundary convention |
| `rising_periods(c)` | Three signed चर increments in प्राण | 12 positive local durations; cycle 21600 |
| `local_rising_periods(phi)` | Signed latitude in कला | Native composed चर increments and local rising periods; non-rising rejected |
| `rising_advance(start,t,p)` | Reference longitude, elapsed signed प्राण, 12 validated durations | Normalized longitude in कला; no civil clock |
| `visibility_threshold(body,branch=None)` | Named body and, when required, its textual branch | Threshold in कला-equivalent प्राण, not a raw elongation |
| `visibility_by_kalamsa(body,t,branch=None)` | Supplied lagna interval in प्राण | Above/below/boundary; not physical visibility |
| `eclipse_geometry(a,b,x,v)` | Obscured/obscurer diameters, offset in कला, positive relative daily motion in कला/day | `EclipseGeometry(state,grasp,outer_half_nadi,inner_half_nadi)`; fixed geometry only; optional inner time |
| `solar_nati(X,v)` | Nonnegative दृक्क्षेप ≤3438, positive mean relative daily motion | Three alternative magnitude values, कला; no sign or averaging |
| `mean_position(body,d,origin=0)` | Named received-text profile, elapsed days, explicitly declared origin | Cyclic mean position, कला; no epoch conversion |
| `manda_magnitude(anomaly,e,o)` | Anomaly in कला; even and odd peripheries in भाग | Nonnegative correction magnitude in कला; no sign/sequence |
| `water_clock_nadi(n)` | Nonnegative count of calibrated sinkings | Duration in नाडी; not a hydraulic model |
| `projection_circles(a,b,scale=1)` | Positive diameters and drawing scale | Three radii in drawing units (49, combined half-diameter, obscured half-diameter) |
| `three_point_circle(points)` | Three distinct non-collinear planar points | Center x,y and radius squared; exact rational solution |

## Worked calls

```python
from src.astronomy_math import (
    shadow_triangle, equinox_latitude, day_night, local_rising_periods,
    rising_advance, eclipse_geometry, solar_nati, mean_position,
    visibility_by_kalamsa, water_clock_nadi, projection_circles,
    three_point_circle,
)

assert shadow_triangle(12, 9) == 15
latitude, axa_jya, lamba_jya = equinox_latitude(12, 9)
lengths = day_night(1800, 1440)
assert lengths.day + lengths.night == 21600
periods = local_rising_periods(1800)
assert sum(periods) == 21600
assert rising_advance(0, periods[0], periods) == 1800
contact = eclipse_geometry(30, 50, 0, 720)
assert contact.grasp == 30
assert contact.state == 'total'
assert solar_nati(3438, 720)[2] == 49
assert mean_position('sun', 0, 500) == 500
assert visibility_by_kalamsa('jupiter', 660) == 'boundary'
assert water_clock_nadi(60) == 60
assert projection_circles(30, 50) == (49, 40, 15)
assert three_point_circle([(0,1),(1,0),(0,-1)]) == (0,0,1)
```

The accepted body identifiers for `mean_position` are `sun`, `moon`, `mars`, `mercury_mean`, `mercury_sighra`, `jupiter`, `venus_mean`, `venus_sighra`, `saturn`, `moon_apogee`, and `moon_node`. The accepted visibility branches are Venus `larger`/`smaller`, Mercury `retrograde`/`swift`; Jupiter, Mars and Saturn do not require a branch. Unknown body keys for `mean_position` raise KeyError. Invalid geometry or domain arguments raise ValueError. The test suite is internal mathematical verification, not observational certification.

## Acceptance and remaining work

See the [milestone ledger](../data/milestone_status.csv). Do not integrate these bounded routines as a complete calendar, eclipse or planetary engine. The missing epoch, correction sequence and local-contact procedures remain explicit. Manuscript and early-commentary collation are independent historical acceptance gates.


The contextual verse additions (cycle month counts, moving-body अहोरात्र, scope anchors and ring construction) do not add APIs or close any full-domain milestone. The [corpus inventory](../data/verse_inventory.csv) distinguishes electronic source coverage from manuscript evidence.

## Further source-specific explanations

[Research index](../research/RESEARCH_INDEX.md) · [Algorithm register](../research/NATIVE_ALGORITHMS.md) · [Worked examples](../research/NUMERICAL_EXAMPLES.md). In `projection_circles(a,b,scale)`, radius 49 is fixed in अङ्गुल; scale converts only the two diameter-based radii. For inputs (30,50,2), the result is (49,80,30).
