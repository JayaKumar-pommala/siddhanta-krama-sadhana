# SC-01 — दिशा — Directional relationships

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

Straight, diagonal and opposition are algebraically defined: t≡±(N+1) mod ℓ. Nonpaired orders remain singletons. No chart geometry itself is proof.

## Evidence and findings

Revalidated all 598 norm records and 76,544 entry/prime diagonal checks (first 128 primes). Previous SC-01 archived full test: 5,735,418 odd-prime checks. 204 pairs, 408 unique orders. Median paired preparation 66.298 ms versus straight 82.718 ms.

## Implementation and verification

`diagonal_hits, pair_groups, grouped_strip`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc01_diagonals_and_unpaired` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
