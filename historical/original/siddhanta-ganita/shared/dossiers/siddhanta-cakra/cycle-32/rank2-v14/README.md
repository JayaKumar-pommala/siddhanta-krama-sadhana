# SC-32-R2-V14 — पूर्णसंयुक्तचक्र

## Scope and release decision
Exact arbitrary scalar Nth prime; same V5 predictor, same exact local correction and fallback. No prior-prime enumeration or stored prime answers in SC. No expansion beyond x=100,000,000,000, maximum rank 4,118,054,813. Modern algorithms are independent references only. Derived mathematical arrangements, not claims of historical Sanskrit algorithms. V14 auto is experimental; recommended strategy="stable" uses the new small chart through rank 100,000 and V13 above that. No GitHub changes.

## Mathematical relationships

### अभेद + दृष्टि — sparse early high-state retirement
The high recurrence reads state d*p for destination d at row p. In the reverse dependency expansion from final primary denominator 1 and late prime denominators, each added divisor row is earlier than the already-selected rows. Consequently, a needed denominator cannot contain a prime from a row that has already completed, except the terminal retained prime denominator (which belongs to a later row). At the start of row p, retain only d>p with lo[i]!=lo[i-1], plus the primary state. This low difference identifies coordinates not excluded by preceding rows. The source d*p for a retained destination is still live in the preceding row, and the primary source p is retained until used. The implementation compacts the active index array, leaving current-row composites until the next row. Tested sparse route reduces updates but is slower due to the additional reads and compaction; optional only.

### सम्बन्ध + संक्षेप — reuse seed quotient
Let Q[d]=floor(x/d). Then floor(x/(d*p))=floor(Q[d]/p), exactly. In the low-source region, d>r/p where r=floor(sqrt(x)), hence Q[d] < p*(r+1); p<=max(floor(sqrt(r)), first eligible prime). In the configured domain this is below 2^32. Store 32-bit seed quotients and use a shared row-wide reciprocal plus integer correction, rather than rereading a reciprocal per coordinate. Values for other regions are truncated but never consumed by this low-source loop. The cached values are per query and are freed after early rows. The grouped endpoint still uses original reciprocal arithmetic.

### सममिति + सन्धि — low row range updates and fixed small symmetry
The contiguous equal-correction low-row range can be traversed forward, because the source index lies below the first destination and the delta has already been captured. This permits compiler vectorization but no specific vector ISA is required. The optional group2 profile changes the grouped high-row cutoff from 4 sqrt(x/p) to 2 sqrt(x/p). V14 small uses the existing V11 immutable coprimality coordinates through root 2048, applies V13 finite symmetric triple-tail contraction, and repairs locally with the V11 stack marking routine. No prime ranks or counts are precomputed. The small chart count domain is x<=4,194,304. The small rank domain is N<=100,000.

## Fresh experimental auto holdout
231 arbitrary ranks, seed 32141971, five alternating rounds, group median sums in ms. Wheel/reference initialization and independent endpoint verification outside timing. Public Python calls, not isolated native-kernel timing. Reference uses matching predictor.
| Group | Queries | V13 | V14 | Lehmer_matched | Meissel_matched | Legendre_matched | sparse | vector | quotient_cache |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| small | 50 | 0.055901 | 0.048284 | 0.087061 | 0.083649 | 0.088036 | — | — | — |
| medium | 150 | 0.820090 | 0.602557 | 1.351868 | 0.662833 | 0.680399 | — | — | — |
| large | 16 | 2.083491 | 1.944252 | 5.011438 | — | — | 2.368878 | 1.800285 | 2.008600 |
| very_large | 8 | 4.874400 | 4.872852 | 37.119415 | — | — | 6.381045 | 5.172094 | 5.080402 |
| extended | 4 | 6.996732 | 8.336109 | 85.255023 | — | — | 9.800527 | 7.305558 | 7.367759 |
| upper | 3 | 18.395737 | 17.648245 | 455.181502 | — | — | 25.528669 | 17.969581 | 16.946671 |

V13 total 33.226351 ms; V14 auto 33.452299 ms (0.68% slower); matched Lehmer 584.006307 ms. All 231 ranks exact, one chart each. Small/medium improved, extended regressed. Sparse larger-rank updates 19,091,007 vs V13 23,588,630 (19.07% fewer), but slower in all four large groups. 99,199 coordinates retired. Auto updates 23,736,514 vs 23,790,209, only 53,695 fewer. Peak counted upper query storage 2,087,168 vs 1,899,488 bytes. Counts exclude total process allocation.

## Conservative stable route: independent confirmation
231 further random ranks, seed 32149173. The stable route was selected after the first holdout, before this second sample; larger ranks call the same V13 kernel, so timing differences in those groups are noise rather than an algorithmic gain.
| Group | Queries | V13 | V14_stable |
|---|---:|---:|---:|
| small | 50 | 0.060258 | 0.052025 |
| medium | 150 | 0.889001 | 0.657749 |
| large | 16 | 1.360282 | 1.250581 |
| very_large | 8 | 4.032962 | 3.708002 |
| extended | 4 | 7.584477 | 7.309449 |
| upper | 3 | 21.431541 | 21.967283 |

Total 35.358521 vs 34.945089 ms (1.17% reduction; not strong evidence of whole-workload acceleration). All 231 one-chart, independent endpoints exact. Medium group ~26% reduction in each holdout.

## Count-only diagnostic
Public API/reference wrapper timing, not a pure native kernel comparison. The independent reference uses a prepared small prime-count prefix and phi table (through 316,228 and 64 rows respectively); its results should not be interpreted as universal modern algorithm bounds.
| x | π(x) | V13 | V14 | V13 fixed | Lehmer | Meissel | Legendre |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 271849 | 23792 | 0.004499 | 0.002117 | 0.002556 | 0.008562 | 0.008197 | 0.008769 |
| 1934789 | 144448 | 0.009992 | 0.005024 | 0.007685 | 0.017616 | 0.010097 | 0.010062 |
| 4194304 | 295947 | 0.015020 | 0.008850 | 0.014164 | 0.020451 | 0.011872 | 0.012273 |
| 7931759 | 535489 | 0.021438 | 0.020267 | — | 0.026590 | 0.016209 | 0.016264 |
| 83492761 | 4861227 | 0.111288 | 0.084095 | — | 0.286409 | 0.046996 | — |
| 932547131 | 47586796 | 0.473301 | 0.450129 | — | 3.329495 | — | — |
| 7164382591 | 331052359 | 1.723200 | 1.629410 | — | 23.128123 | — | — |
| 91822715133 | 3794665700 | 8.164219 | 8.555034 | — | 285.070770 | — | — |

Meissel still faster at 7,931,759 and 83,492,761. Primecount/primesieve library and CLI not found; actual external harness executed and recorded missing status. LMO, Deléglise–Rivat and Gourdon pending. No surrogate figures.

## Validation
462 fresh rank occurrences; 924 exact independent Lehmer endpoint checks, all one chart. 100,000 exhaustive small ranks against independent sieve; 1,212 fixed small count comparisons, 5,760 bounded count comparisons, 60 larger count comparisons against V13, 12 additional independent endpoint checks. Five new test methods passed. Full rank-family regression log records 59/59 passed (before addition of conservative stable routing; new test suite and stable holdout passed after routing). 45 documentation checks passed. Full integrated repository suite not rerun. Earlier modules preserved.

## Open work
Retain V13 large chart as stable baseline; pursue more substantial early complexity reduction, e.g. reverse dependency contraction without sparse compaction overhead, and cheaper count-only operations at intermediate x. Domain extension must widen or revalidate 32-bit modular arithmetic and seed quotient limits. Actual primecount comparison remains blocked by missing libraries; harness supplied.
