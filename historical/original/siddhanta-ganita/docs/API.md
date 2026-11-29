# Native Python API — v1

No runtime dependencies beyond the Python standard library. Run examples from the repository root or install the distribution with `python -m pip install .`. The import package is `src`. See the [complete Sanskrit dossier](../research/SANSKRIT_TRIGONOMETRY.md) for exact verses, witness IDs, source links, derivations and limitations. See [formula register](FORMULAS.md) for the equations. Python functions contain module-level source descriptions and detailed docstrings accessible with `help()`.

## Contracts

- Angular arguments are in कला (arcminutes), unless the CLI explicitly receives `--degrees`. `degrees_to_kala` and `kala_to_degrees` never wrap their input.
- Ordinary inputs accept integers, exact decimal/fraction strings, Decimal and Fraction. Binary floats and booleans are rejected to avoid implicit rounding. Results are `Fraction` except explicitly documented `Decimal` geometry and integer data.
- Radius is 3438 scaled linear units. The full revolution is 21600 angular units. Do not equate the units of an ordinate with an angular argument.
- SS and AB are independent immutable profiles. AB uses the SS interpolation rule as an explicit engineering policy, not an assertion that the AB verse quotes that rule.
- Native functions do not load ephemerides, modern sine or cosine. `validation/` is not part of the installed package.

| Module | Operations | Result and domain |
|---|---|---|
| [units.py](../src/units.py) | rational, degrees_to_kala, kala_to_degrees, normalize_kala | Exact fractions; normalized angle in [0,21600) |
| [numerals.py](../src/numerals.py) | decode_ab_word | Integer; limited अ/इ letter-numeral grammar for selected witness |
| [profiles.py](../src/profiles.py) | SS, AB, TableProfile, accumulate_differences | Immutable 25-node profiles; strict monotonicity and endpoints |
| [jya.py](../src/jya.py) | jya, koti_jya, utkrama_jya | Full-circle fractions; signed sine/cosine ±3438, versed sine 0..6876 |
| jya.py | quadrant_lookup, quadrant_versed_lookup | 0..5400 kala only; explicit endpoint |
| jya.py | inverse_jya | ±3438 ordinate to principal ±5400 kala; no silent clipping |
| [prana.py](../src/prana.py) | sidereal_prana_to_rotation_kala, rotation_kala_to_sidereal_prana, prana_to_time_degrees | Signed unwrapped duration/rotation mapping |
| prana.py | prana_to_seconds, seconds_to_prana | Explicit positive day length required; exact duration, not civil instant |
| [declination.py](../src/declination.py) | declination_ss | Signed kala; equinoctial ecliptic longitude only; no latitude correction |
| [geometry.py](../src/geometry.py) | jya_from_sagitta, sagitta_from_jya, half_angle_jya, geometric_table | Decimal square-root reconstruction; precision ≥16; separate research profile |
| geometry.py | rotate_components | Exact fractions for supplied components, no correction of input errors |
| [recurrence.py](../src/recurrence.py) | recurrence_exact | 2..25 exact cumulative nodes; experimental noncanonical sequence |

## Examples

```python
from fractions import Fraction
from src import jya, inverse_jya, declination_ss, AB
from src.prana import prana_to_seconds
assert jya(1440) == 1397
assert jya(1440, AB) == 1397
assert inverse_jya('698.5') == Fraction(675) + Fraction(225) * Fraction('27.5') / 219
assert declination_ss(5400) == 1440
assert prana_to_seconds(3438, 86400) == 13752
```

Any downstream adapter must carry the input unit, output unit, profile ID, source refs, coordinate frame, time model, and rounding policy. It must not silently fall back to Swiss, Dṛk, modern trig or another witness. The code is a reference library, not a complete calendar or planetary engine.


## Expanded astronomy and Sanskrit cross-reference

See [astronomical API](ASTRONOMICAL_API.md) for the 17 expanded functions and their bounds, and [Sanskrit verses](../research/SANSKRIT_VERSES.md) for the 102 root-text loci with independent translations and explanations.

## Research companions

[Native algorithms](../research/NATIVE_ALGORITHMS.md) · [Proofs](../research/MATHEMATICAL_PROOFS.md) · [Checked numerical examples](../research/NUMERICAL_EXAMPLES.md). The documentation check is `python tools/check_documentation_examples.py`.

## General mathematics extension

[22 public general mathematics functions, detailed API contracts and examples](GENERAL_MATH_API.md). Existing functions remain unchanged.


## Advanced mathematical extension

See [Advanced mathematics API](ADVANCED_MATH_API.md) for कुट्टक, चक्रवाल, करणी, arrangements, prosody, series and geometry.

[Further LIL native mathematical procedures](LILAVATI_API.md).


## Integrated manual-cycle API

See the [complete implementation register](IMPLEMENTATION_REGISTER.md) for exact callable signatures, docstrings, code lines and research dossiers across all root source modules. The [cycle formula register](LILAVATI_CYCLE_FORMULAS.md) includes all added procedures and constraints.
