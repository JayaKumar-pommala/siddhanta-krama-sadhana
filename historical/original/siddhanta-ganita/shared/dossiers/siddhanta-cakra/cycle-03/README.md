# SC-03 — दृष्टि — Shared multidirectional arithmetic

**Status:** scoped implementation/experiment completed; broader source and performance gates remain open.

## Mathematical rule and design

For a parent, place distinct orders at leaves; internal products share reductions of P. P mod AB reduced again modulo A gives P mod A, even when gcd(A,B)>1. Strip all powers of gcd(P,m). Modern product/remainder tree, not a newly discovered Sanskrit theorem.

## Evidence and findings

Shared primorial remainder tree gives identical residuals for all 408 orders. Median 24.643 ms versus 82.718 ms straight. Verified noncoprime moduli, repeated moduli, zero residues and powers.

## Implementation and verification

`shared_remainders, tree_strip`. See [operations](../../../../src/siddhanta_cakra/operations.py), [search](../../../../src/siddhanta_cakra/search.py), [tests](../../../../tests/test_siddhanta_cakra.py), [benchmark](../data/benchmark.json), and [worker record](worker.json). Worker test `test_sc03_remainder_tree` passed.

## Source boundary

[Source register](../SOURCE_REGISTER.md) and [directional audit](../evidence/DIRECTIONAL_CURVE_ORDER_CHART.md) distinguish original chart geometry from derived numerical design. All prime-proof conditions rely on the unchanged modern SG23 verifier. SC numbering is independent of SG.
