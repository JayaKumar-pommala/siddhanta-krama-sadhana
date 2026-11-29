# SC-10 — तुलना — Benchmark against other implementations

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

Same configured budgets are not identical actual work. Times include preparation and internal verification, exclude external validation and serialization. No native FLINT/PARI available. FLINT public 101-digit timings (17 ms ECPP, 29 ms APR-CL) are different-machine references, not controlled comparators. Not a global performance record.

## Evidence and findings

215 inherited + 10 new = 225 unit tests; 45 documentation checks. Same 18 archived inputs, same GMP backend, trial 100,000, nodes 128, depth 40, points 12, rho 1,000,000 per parent search, 100,000 per order. SC09 uses 486,448 actual rho evaluations versus 593,486 for SG23. 200-digit same-budget trial remains inconclusive: SG23 2.317s, SC09 4.246s.

## Implementation and verification

`benchmark_siddhanta_cakra.py, benchmark_sc_followup.py`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc10_refusal_and_public_contract` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
