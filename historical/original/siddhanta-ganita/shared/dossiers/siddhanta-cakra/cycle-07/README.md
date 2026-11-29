# SC-07 — व्यूह — Alternative proof paths

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

Rank heuristics cannot exclude a mathematically admissible candidate. Keep alternate curves and child paths, no unsupported failure caching. Extra branch exploration can cost time; no coverage improvement over SG23 on these inputs.

## Evidence and findings

Retain every (q,m,D) branch; optional retry after failed candidates. All 18 archived candidates proved in both default and radial/extended retry profiles. Archived default: zero backtracks; 200-digit bounded trial: 12 backtracks, no proof.

## Implementation and verification

`rank_candidates, chart_certificate: retry_pending`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc07_alternative_order_retention` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
