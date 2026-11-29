# SC-05 — शतपद — Coordinate-based search index

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

Use (a//10,b//10,a%10,b%10) and reverse uniquely. Order identity is (N,m), not tile cell identity. Historical 112-pāda mapping and interpretive vedha remain unresolved; numerical addresses are derived design.

## Evidence and findings

10×10 tiles and full association index verified: 598 source rows become 408 parent/order keys, with each distinct discriminant retained. Duplicate order preparations can be removed without dropping curve alternatives.

## Implementation and verification

`index_entries, tile_coordinate, untile`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc05_tile10_and_preserve_associations` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
