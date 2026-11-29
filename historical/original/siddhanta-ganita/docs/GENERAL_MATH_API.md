# General mathematics API — v1

[Source corpus](../research/GENERAL_MATHEMATICS.md) · [Roadmap](../research/MATHEMATICS_ROADMAP.md). These 22 public functions extend the original mathematical library; no prior astronomical or trigonometric function is modified. Modules retain detailed source and representation notes in their docstrings.

| Import module | Functions | Return and domain |
|---|---|---|
| `src.arithmetic` | `place_value(digits)`, `square(n)`, `cube(n)` | integer positional value, products |
| `src.arithmetic` | `fraction_add(left,right,subtract=False)`, `fraction_multiply(left,right)`, `fraction_divide(left,right)` | raw unreduced integer pair, positive denominator; division by zero rejected |
| `src.arithmetic` | `signed_operation(a,b,op)` | integer/Fraction; op `+ - * /`; nonzero divisor |
| `src.roots` | `square_root(n)`, `cube_root(n)` | `RootResult(root,remainder,steps)` for nonnegative integers; immutable `RootStep` entries |
| `src.series` | `progression_sum(first,increment,n)`, `square_sum(n)`, `cube_sum(n)`, `pair_product_sum(values)` | exact rational/integer, nonnegative integer counts |
| `src.plane_geometry` | `diagonal_squared(a,b)`, `double_square_side(side)`, `joined_square_side_squared(a,b)`, `triangle_area_squared(a,b,c)`, `cyclic_quadrilateral_area_squared(a,b,c,d,*,cyclic)` | exact rational, positive lengths, triangle inequalities; caller confirms cyclicity |
| `src.algebra` | `rule_of_three(pramana,phala,iccha)`, `sum_difference(total,difference)`, `product_difference(product,difference)`, `linear_equal(a,b,c,d)` | exact rational values or ordered pairs; rational roots only for product/difference; equal coefficients raise classified exception |

Use integer or `Fraction` inputs for exact quantities (avoid binary floating point inputs). All root routines use digit extraction, not a modern root routine. For a nonperfect power the leftover is returned, not silently discarded. Geometry APIs return squared magnitudes rather than pretending every root is rational. The explicit `cyclic` argument is a mathematical domain restriction, not a silently interpolated word of BSS 12.21. Historical zero-divisor clauses of BSS 18.34–35 are separately preserved in the corpus; the executable ordinary rational profile rejects such operations by design. Modern representations are software choices, not textual evidence.

```python
from src.arithmetic import fraction_add
from src.roots import square_root, cube_root
from src.series import progression_sum
from src.plane_geometry import double_square_side
from src.algebra import product_difference

assert fraction_add((1,3),(1,4)) == (7,12)
assert square_root(15625).root == 125
assert cube_root(1953125).root == 125
assert progression_sum(3,4,5) == 55
assert double_square_side(408) == 577
assert product_difference(48,2) == (8,6)
```

Run `python -m unittest discover -s tests -v`; this covers the older native library and new domain tests. Reproduce the new figures with `python tools/build_general_math_diagrams.py`. No third-party runtime dependency.
