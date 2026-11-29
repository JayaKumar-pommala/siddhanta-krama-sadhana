# Cycle 09 — number-theory experiment

[Full Sanskrit foundations, derivations, exact proof and benchmark](../../../../research/PRIME_NUMBER_RESEARCH.md). [Code](../../../../src/prime_research.py) · [Tests](../../../../tests/test_prime_research.py) · [Reproducible benchmark](../../../../tools/benchmark_prime_research.py). This cycle extends native arithmetic as a derived experiment; no historical gate promoted.

| Method | Seconds | Errors | Composites with proper factor |
|---|---:|---:|---:|
| 30-wheel exact search | 2.746 | 0 | 921,501 |
| Residue + exact fallback (classification) | 3.459 | 0 | 851,564 |
| Residue + exact fallback (factor recovery) | 3.561 | 0 | 921,501 |
| Prepared prime-list division | 1.849 | 0 | 921,501 |
| Prepared common-product classification | 0.829 | 0 | 814,664 |
| Common-product with prefix factor recovery | 1.323 | 0 | 921,501 |
