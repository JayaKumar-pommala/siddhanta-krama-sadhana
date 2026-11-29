# SC-09 — संयुक्तचक्र — Combined chart proof engine

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

Pipeline: norm/order candidates → unique order chart preserving D → shared prime-product remainders → exact small-power stripping → candidate screening → unchanged projective search → recursively verified affine certificate. Only accepted certificate proves prime. Failed search is inconclusive.

## Evidence and findings

All 18 parents proved under matched configured limits. SG23 5.182 s, SC09 2.191 s; repeat 5.147 s vs 2.188 s. Same scheduler paired-control 2.310 s. 101-digit example 0.505 s, proved.

## Implementation and verification

`chart_certificate`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc09_exact_certificate_and_corruption` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
