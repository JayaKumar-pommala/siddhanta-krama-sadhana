# SC-16 — सम्बन्धचक्र (Relationship propagation)

Scope: SC-only search optimization; no new primality theorem or native arithmetic kernel. Existing verifier and SC-11 default unchanged. Derived computational operations, not authenticated historical Jyotiṣa rules.

## Norm family propagation

Write |D|=s f² with squarefree s. A verified family norm 4N=t²+s w² supplies a candidate for D whenever f divides w, with even t required for D divisible by four. The resulting v=w/f satisfies the exact norm equation. Use the smallest-conductor supported discriminant as the family representative and retain all labels. For s=1 and 3 the existing base generator supplies unit-related trace rotations. 42 discriminants form 27 families. Six families have multiple members; 21 are singletons. The existing generator is used directly for N≤427. This is a candidate-generation optimization, not an independent primality proof. Equality with the heuristic original generator is empirically checked, not claimed universally for composite moduli or all untested prime moduli. A missed proposal can make the bounded search inconclusive; independent certificates remain authoritative.

The family search compared 91,560 original order sets on primes 427<N≤20,000 with zero discrepancies. On the 18 archive proof inputs, SC15 used 2,854 canonical descent starts (2,753 unique); SC16 used 2,051 (all unique). It propagated 704 order entries over 960 requests. Both produced 2,172 entries and 1,468 distinct orders, with identical 64 elliptic, 6 minus and 2 dual proof nodes.

## Point relation propagation

A unit u gives (A,B,x,y)→(u⁴A,u⁶B,u²x,u³y). Point cache transports only from an already evaluated source row with exact integer coefficient/coordinate ratios, small u in {2,3,4}, unit modulo N and special curve coefficient zero. Every returned root is checked. A cached unsuccessful root request is only a search-level negative hint, not a proof of absence over arbitrary composites. Identical exhausted (q,m,A,B) rows may be skipped for the same parent; no curve deleted based on isomorphism. 48 scaling tests passed. No point reuse, transported point or repeated exhausted curve occurred in final archived sample; no speed gain attributed.

## Benchmark

Existing SC11 archive, holdout and large input limits, native GMP search, independent verify_hybrid on every successful proof; wall time includes generation and its internal final verification, external re-verification excluded. Initial exploratory round preceded the final point transport adjustment; final forward and reverse rounds use packaged source. Two-round medians are descriptive only.

| Profile | Final forward s | Final reverse s | Median s |
|---|---:|---:|---:|
| sc14light | 1.479105 | 1.542848 | 1.510977 |
| sc15light | 1.501746 | 1.520431 | 1.511088 |
| sc16family | 1.497322 | 1.502915 | 1.500119 |
| sc16full | 1.511184 | 1.472926 | 1.492055 |

All four profiles proved 18/18. No robust end-to-end advantage. Held-out six inputs: 5/6 each. 101 digits proved; 200 digits inconclusive. No production FLINT/PARI comparison.

| Profile | Preparation median ms | Descent starts |
|---|---:|---:|
| sc14 | 36.576 | 804 |
| sc15full | 33.091 | 804 |
| sc16family | 33.006 | 572 |
| sc16class | 36.232 | 572 |

Seven alternating-order preparation runs over 756 order sets and identical eligible curve sets; 190 propagated order entries in SC16.

## Validation and reproduction

260/260 integrated tests, 45 documentation arithmetic examples, 59 earlier Python source modules unchanged. 276 recorded proof attempts across all runs, 270 verified (repeat cases included). 91,560 norm order comparisons, 48 point transports. No repository push.

Run `make -C native`, `PYTHONPATH=. python -m unittest discover -s tests -q`, `PYTHONPATH=. python tools/benchmark_sc16_preparation.py`, and `PYTHONPATH=. python tools/benchmark_sc16.py archive sc15light sc16family sc16full`. See [proof benchmark](benchmark.json), [preparation data](preparation.json), [implementation](../../../../src/siddhanta_cakra/relations.py), [search](../../../../src/siddhanta_cakra/sc16_search.py).

Next: prioritize actual path feasibility feedback and certificate reuse; avoid adding chart bookkeeping without demonstrated savings.
