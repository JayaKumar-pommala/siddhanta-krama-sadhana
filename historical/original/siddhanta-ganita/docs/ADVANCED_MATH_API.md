# Advanced mathematics API — v1

[Root-text evidence, translations and examples](../research/ADVANCED_MATHEMATICS.md) · [Formula register](FORMULAS.md). Python 3.9+, standard library only. Exact integer and rational arithmetic; no floating-point approximations are required by these kernels. Input contracts are bounded mathematical realizations of the indicated source rules; an error outside a contract does not adjudicate a historical textual rule.

## कुट्टक — `src.kuttaka`

`mutual_divisor(a,b)` requires positive integers, returns final nonzero remainder. `kuttaka(a,b,c)` requires positive integer coefficients and signed integer offset; returns immutable `KuttakaResult` solving `a*multiplier+c=b*quotient`. The multiplier is the least nonnegative solution, quotient may be signed. Steps give the family for any integer parameter. The `quotients` and `ascent` fields preserve arithmetic trace. Incompatible offset raises `ValueError`. [Source and ladder](../research/KUTTAKA.md).

```python
from src.kuttaka import kuttaka
r = kuttaka(221,195,65)
assert (r.multiplier,r.quotient) == (5,6)
assert (r.multiplier_step,r.quotient_step) == (15,17)
```

## वर्गप्रकृति — `src.chakravala`

`State(x,y,k)` represents the exact equation `x*x-D*y*y=k`. `bhavana(D,p,q)` validates both operands and returns their composed state. `chakravala(D,max_steps=1000)` requires integer nonsquare D≥2; returns `CycleResult(solution,states,multipliers,composed_negative_one)`. A native integer root selects the starting square, कुट्टक finds the allowed multiplier residue and the minimum absolute new क्षेप is selected among the adjacent nonnegative candidates. Tie rule is smaller m (engineering choice). Repetition or step limit raises `RuntimeError`; invalid transition raises `ArithmeticError`. Stops at ±1 and composes −1. No general convergence or minimality claim. The textual ±2/±4 shortcuts remain unimplemented. [Source and examples](../research/CHAKRAVALA.md).

```python
from src.chakravala import chakravala
r = chakravala(61)
assert r.solution.x**2-61*r.solution.y**2 == 1
```

## करणी — `src.karani`

`Karani(radicand,sign=1)` holds a nonnegative exact `Fraction` and sign ±1; zero sign normalized. `negated()`, `multiply(other)` and `divide(other)` return exact root quantities, excluding zero divisor. `rational_root(value)` returns `Fraction` if both numerator and denominator are perfect squares, otherwise `None`. `add_roots(a,b)` returns a tuple with one term if the cross root is rational, otherwise two terms. Subtraction uses `negated()`. `square_pair(a,b)` returns a rational part and signed root cross term. `root_of_binomial_square(constant,cross)` reconstructs two rational radicands for a nonnegative result where possible; no general radical simplifier is claimed. [Source and square construction](../research/KARANI.md).

```python
from src.karani import Karani, add_roots
assert add_roots(Karani(2),Karani(8)) == (Karani(18),)
```

## अङ्कपाश — `src.combinatorics`

`product_row(n)` is successive integer multiplication, with empty product one. `arrangement_count(n,r)` is the descending product; `choice_count(n,r)` divides it by the ascending product. Both return zero for r>n; all counts must be nonnegative integers. Choice procedure has a provisional GSS witness and independent prosodic count checks. `fixed_digit_count(digits)` and `fixed_digit_sum(digits)` operate on a nonempty iterable of integer digits 1..9; repeated digits are permitted, zero is excluded to preserve fixed width. `positive_digit_sum_count(total,places)` requires positive places and total<places+9; total<places returns zero; outside upper bound raises `ValueError`. [Source and arrangement examples](../research/COMBINATORICS.md).

```python
from src.combinatorics import fixed_digit_count, fixed_digit_sum
assert fixed_digit_count([3,9,8]) == 6
assert fixed_digit_sum([3,9,8]) == 4440
```

## छन्दोगणित — `src.prosody`

`pattern_count(n)` doubles one n times. `prastara(n)` lazily enumerates G/L rows; all-G first and leftmost place changes fastest. `uddishta(pattern)` returns one-based row index and `nashta(n,row)` reconstructs it by parity and halving; invalid symbols or row bounds raise `ValueError`. `lagakriya(n)` returns counts for 0..n L places by adjacent accumulation (derived layout, not historical facsimile). `adhvayoga(n)` returns the numerical span 2×count−1. Nonnegative integer length, including an explicitly extended empty pattern. Enumeration takes time proportional to row count; rank/recovery do not enumerate rows. Not a Sanskrit linguistic metre recognizer. [Source and pattern table](../research/PROSODY_MATHEMATICS.md).

```python
from src.prosody import prastara, uddishta, nashta
assert list(prastara(3)) == ['GGG','LGG','GLG','LLG','GGL','LGL','GLL','LLL']
assert nashta(3,uddishta('GLG')) == 'GLG'
```

## Additional लीलावती mathematics — `src.lilavati_math`

- `progression_first(total,n,increment)` returns exact initial term for n>0. `progression_increment(total,n,first)` requires n≥2; one term cannot identify the increment.
- `geometric_power(r,n)` performs odd-decrement/even-halving operation recording followed by reversed multiplication/squaring; n nonnegative integer. `geometric_sum(first,r,n)` returns exact sum; r=1 has a separately derived constant-row branch.
- `circle_measures(diameter,profile='sukshma')` returns circumference, plane area, globe surface, globe volume as fractions; nonnegative diameter; profiles `sukshma` (3927/1250) and `sthula` (22/7) remain separate. Invalid profile raises `KeyError`.
- `full_chord(diameter,sagitta)` returns exact nonnegative `Karani`; diameter>0 and 0≤sagitta≤diameter. `diameter_from_chord(chord,sagitta)` returns exact diameter; chord≥0 and sagitta>0.
- `brick_count(area,height,brick_volume)` returns exact quotient, not rounded procurement quantity; area and height nonnegative and brick volume positive. Dimensions must use consistent units.

[Source and worked examples](../research/LILAVATI_ADDITIONAL_MATH.md).

## Validation

Run `python -m unittest discover -s tests -v`. `tests/test_advanced_math.py` includes exhaustive bounded input sets and compares selected counting and arithmetic results against independent standard-library reference routines confined to tests. These checks verify mathematical behavior, not historical manuscript authenticity.
