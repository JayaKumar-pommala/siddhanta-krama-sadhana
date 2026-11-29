# SC-06 — आवर्त — Recursive transformations

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

Each child q must satisfy Hasse-bound < q < parent, so recursion strictly descends. A failed bounded attempt is not a theorem and is not globally memoized. No claim that a cache closes arbitrary-prime proofs.

## Evidence and findings

Recursive proof search uses a single global node/rho cap and memoizes only independently verified certificates. On the 18-input default run it used 74 nodes, with zero cache hits; no measured cache speedup. Guard tests passed.

## Implementation and verification

`chart_certificate: success memo`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc06_recursive_budget_guard` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
