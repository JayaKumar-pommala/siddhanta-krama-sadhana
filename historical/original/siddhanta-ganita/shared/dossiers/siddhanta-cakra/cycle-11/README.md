# SC-11 — श्रेष्ठपथ संयुक्तचक्र (Hybrid proof-path selection)

**Status: implemented, tested, benchmarked; external performance leadership not established.** Independent series on the SG-23 / SC-01–10 foundation. Original Sanskrit chart geometry is inspiration for indexing, exclusion, opposition and scheduling, not authority for modern primality theorems. This cycle is an engineering combination of chart operations and established modern arithmetic and proof conditions. It does not claim historical or mathematical priority.

## Objective and architecture

Prime identification is primary; no factor of the input is required. The result is `prime`, `composite`, `neither` (integers below two) or `inconclusive`. Below the exclusive published bound 3317044064679887385961981 use deterministic Miller–Rabin (GMP optional). Above it, use exact special-form tests when applicable (Lucas–Lehmer, bounded to exponent 10000, or Proth witness). A failed necessary strong probable-prime screen proves compositeness. Passing the screen alone never establishes primality. General candidates enter the chart proof search.

At each node, cheaply prepare verified prime factors of n-1 and n+1 using one reusable small-prime support tree. A GCD with the product identifies supported primes; descend only its nonunit intersections and strip all multiplicities. A sufficiently large verified product of n-1 is used for Pocklington or the existing cubic-bound refinement. When both sides together eliminate all divisor classes within the stated cap, use the existing dual order-witness proof. Otherwise use SC-09's lossless curve-order index and shared remainder-tree preparation. Try prime children in increasing size with deterministic curve tie-breaks; bounded Brent-rho preparation is available if needed. A global rho-evaluation cap and node/depth caps bound search, not wall time. Verified children may be reused. Optional one-step lookahead estimates whether a child has a cheap neighbor proof; its overhead exceeded its savings on the archived sample, so the default is disabled.

A mixed certificate can have elliptic nodes with neighbor-proof children. Independent verifier checks child identity and strict size descent, every factor exponent and power congruence, all norm/order conditions, and guarded affine point multiplication. For elliptic nodes the point is finite on a nonsingular curve modulo every prime divisor; its certified prime order q exceeds the conservative Hasse bound (ceil(n^(1/4))+1)^2. Candidate curve-order estimates and search scores are never proof evidence. The final mixed chain is verified once, avoiding repeated verification of every accumulated subtree during construction; local witnesses are still checked. Search failure is not compositeness.

## Native accelerator

Optional `NativeCurveSearch` uses GMP Jacobi screening, modular powering and bounded Tonelli–Shanks with explicit root verification. Reuses roots and nonresidue information. Cornacchia norm and curve construction follow SG22/23, with the same 42 discriminants. No external primality test called by the square-root kernel. Tested 12,600 CM order sets (300 primes from 7 through 2000 times 42), no differences versus original generator. Verified native roots also over composite moduli: any returned root must square to the input residue. The final verifier is independent of the native search. The default native configuration uses `native_search=True, lookahead=False`, after an explicit build.

## Results

18 archived probable-prime candidates, 6 each at 40,60,80 digits. All routes proved all 18. Same configured limits: 42 discriminants, 100000 trial cutoff, 128 nodes, depth 40, 12 point attempts per curve, 1 million rho evaluations per parent search including recursion, 100000 per order. Actual work is not identical; times include preparation and internal verification, exclude extra external validation. For each proof the support cache is cleared. Timing samples are single per candidate per configuration, not population guarantees.

| Route | Seconds total | Proved |
|---|---:|---:|
| SG23 control | 5.220218 | 18/18 |
| SC09 first | 2.158807 | 18/18 |
| SC11 elliptic only | 1.969159 | 18/18 |
| SC11 mixed without lookahead | 1.856086 | 18/18 |
| SC11 mixed with lookahead | 1.973889 | 18/18 |
| SC09 repeat | 2.195324 | 18/18 |
| SC11 mixed without lookahead repeat | 1.930080 | 18/18 |
| SC11 native mixed | 1.373337 | 18/18 |

Native mixed: 6 minus nodes, 2 dual nodes, 64 elliptic nodes; 1040 point attempts, 486448 rho evaluations; SC09 repeat 74 elliptic nodes, same total rho evaluations. Across the eight archived configurations, 144/144 generated certificates reverified. Native mixed ~1.60x faster than repeated SC09, ~1.41x faster than repeated nonnative hybrid. Lookahead uses 388 additional checks in its configuration; despite more cheap terminal nodes it is slower. No claim of universal speedup.

| Input | SC09 | SC11 native | Result |
|---|---:|---:|---|
| 10^100+267 (101 digits) | 541.385 ms | 260.985 ms | Both exact prime |
| archived 200-digit candidate | 4.241 s | 1.432 s | Both inconclusive |
| six fresh candidates, two each 40/60/80 digits | 1.091724 s | 0.759923 s | Both 5/6 proved |

The 200-digit comparison uses the original restricted settings: trial cutoff 10000, 24 nodes, zero rho. Fresh sample selected by seeded `Random(112026)` and SymPy nextprime (generation outside timing; above-bound SymPy candidates not assumed proven); verified proofs only. All archive and fresh cases in benchmark.json. Native 101-digit independent mixed verification 53.594 ms. Median verification across 18 native proofs ~7.091 ms.

Bounded test comparison uses the same exact C/GMP routine with/without dispatcher. Selected primes near 10^10 through 10^18: direct 2.837–4.922 microseconds, hybrid dispatch 5.090–7.212 microseconds, plus a composite control near 10^20. The dispatcher adds overhead: use direct exact backend where classification alone suffices. Full sieve comparison 99,999 integers through 100000, 9592 primes, zero errors. Special-form dispatch subsequently added and tested on 39-, 157-, 386-, 1332-digit known Mersenne primes; direct Lucas–Lehmer is the correct control, not general ECPP. 157-digit hybrid ~0.681 ms; 1332-digit ~194.59 ms. These are modern specialized methods, not a new chart theorem or arbitrary-size proof benchmark.

## Modern comparison and open work

FLINT's documentation describes an existing hybrid with n±1 tests, APRCL/ECPP selection, batched orders, class-field techniques and cost-per-bit selection. Published example 10^100+267: ECPP 17 ms, APRCL 29 ms on its machine. Our 261 ms is slower in this same-input cross-machine comparison; no locally controlled FLINT/PARI comparison (libraries unavailable). Source: https://flintlib.org/doc/ecpp/prove.html and https://flintlib.org/doc/algorithms/number-theory/primality-proving.html . The numerical chart does not by itself create a new primality theorem. Actual performance leadership requires a production proof control, diverse fresh candidates, equal proof semantics and resource budgets, larger discriminant families, faster CM square-root reuse and candidate-order factoring. No historical gate promotions or live GitHub writes.

## Reproduce

From repository root `make -C native`; `python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`; `PYTHONPATH=. python tools/benchmark_sc11.py` (benchmark writes JSON; retain archived results before rerunning). Additional repeat and holdout commands in [followup](../../../../tools/benchmark_sc11_followup.py). Native source requires GMP development headers. Full suite 233 passed (8 new), 45 documentation checks. The proof verifier does not require the compiled library. Optional native tests skip if library not built. No schedules or independent background agents.

[Hybrid search and verifier](../../../../src/siddhanta_cakra/hybrid.py) · [Native search](../../../../src/siddhanta_cakra/native_search.py) · [C kernel](../../../../native/modern/sc11_sqrt_gmp.c) · [Tests](../../../../tests/test_sc11_hybrid.py) · [Benchmark and certificates](benchmark.json) · [Source register](../SOURCE_REGISTER.md).
