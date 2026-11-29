# SC-08 — पद्म — Radial and hierarchical grouping

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

A ring is a bit-length-gain category, not an astronomical diagram. Score is heuristic and does not change admissibility. Benchmark variant also enables retry; cannot isolate ranking alone. Default remains smallest-child rank.

## Evidence and findings

Radial score uses parent/child bit-length difference with class-number-one tie preference; 18/18 proofs, 2.211 s with retry enabled versus 2.191 s default. No measured win.

## Implementation and verification

`radial_layer, rank_candidates`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc08_radial_layer` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
