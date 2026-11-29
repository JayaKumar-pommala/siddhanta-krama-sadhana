# SC-04 — सर्वतोभद्र — Multidimensional constraint mapping

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

Each modulus has its own residue plane. Map (a,b) to (a//9,b//9,a%9,b%9). No forced reduction modulo 9. This is a chart display/index layer; no runtime or proof gain asserted.

## Evidence and findings

9×9 tiles tested as lossless display coordinates. Combined SC04/05 check: 23,002 cells, all inverse addresses and both diagonal predicates verified.

## Implementation and verification

`tile_coordinate, untile`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc04_tile9` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
