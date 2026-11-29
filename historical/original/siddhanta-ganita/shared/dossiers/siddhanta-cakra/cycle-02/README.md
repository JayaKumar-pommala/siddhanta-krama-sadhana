# SC-02 — वेध — Combined exclusion

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

From 4N=t²−Dv² follows Dv²≡(N−1)² mod ℓ if ℓ divides an order. Remove exceptions 2, ℓ|D, ℓ|N−1 from exclusion. Invalid norm rows add no constraint. Intersection is safe only for identical parent/order keys. This run found no tightening; not the default due to setup cost.

## Evidence and findings

All 408 distinct order residuals match the archived full prime strip through 100,000. Intersecting verified D masks tightened 0 of the archived supports versus the first valid D. Mask setup 2.539 s, cached query 24.451 ms.

## Implementation and verification

`permitted_primes, intersection_support`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc02_intersection_and_exceptions` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
