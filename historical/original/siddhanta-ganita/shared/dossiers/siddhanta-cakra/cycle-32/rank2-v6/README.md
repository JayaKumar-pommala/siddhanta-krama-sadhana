# SC-32-R2-V6 — पूर्णसंयुक्तचक्र: live-column retirement and exact word arithmetic

## Scope
Exact arbitrary positive-index nth prime, independently queried; no preceding prime enumeration or precomputed nth-prime table. Preserve V5's 27-coefficient empirical scheduler and exact bounded local correction. The coefficients are scheduling only. All old Python source files are unchanged; the common native wheel struct grows its internal prime array from five to seven entries to allow the optional extended wheels. Earlier native algorithms and public wheel modes remain unchanged. Modern primecount is reference only and unavailable locally; native Lehmer is the measured independent reference, not a proxy for all modern implementations. Wilson, earlier loose bounds and binary-search experiments are excluded. Stronger bounds are preserved in the V5 reference dossier only. This cycle adds no modern primality or prime-counting engine to the SC path.

## 1. अभेद + दृष्टि: last-use high-chart retirement
Write H[d] for the high cell at wheel-compatible denominator d, representing the current exclusion count at floor(x/d). At prime row p, a high source is H[dp] when dp<=floor(sqrt(x)); otherwise the source is in the low chart. Thus any later row q>p can read a high cell at d only if q divides d. If d<=p, no later row reads that cell. A stronger criterion is largest prime factor of d <= p. Keep H[1] and H[v_1] (the second denominator, for V4/V5 fallback) fully updated. For all other cells, once their last possible reader has passed, stop updating them. Ascending high-row evaluation preserves the previous state for the current row's larger-denominator sources. Retired cells stay allocated and are not exposed as final count anchors. Low rows remain unchanged and retain their exact basis for local repair.

`retire` and `early_group` implement the cheap prefix rule, with different grouping thresholds. `last_reader` and `last_reader_early` construct the largest-prime-factor map within sqrt(x) using existing wheel positions and divisor multiplication; then compact the ordered active list. They eliminate more updates but introduce marking, memory and indirection costs. This is not a full predecessor enumeration, and the map is temporary within a query.

## 2. संक्षेप + परिवर्तन: exact reciprocal quotient
For odd wheel denominator d>1 define u=floor(2^64/d)=UINT64_MAX/d. For 0<=z<2^64 compute q0=floor(z*u/2^64). Since u is the floor of the reciprocal scale, q0 is the exact quotient or one below. Return q0 + [z-q0*d>=d]. Denominator 1 is handled directly. This substitutes one double-width product and exact integer correction for repeated variable division. No floating-point approximation. Build one reciprocal per wheel coordinate for the current complete chart. All calculations remain exact; 40,064 diagnostic comparisons include full-width numerator boundaries.

## 3. सममिति + अभेद: 32-bit high count residues
The high recurrence is addition/subtraction only, with no branching on its intermediate count values. Evaluating it modulo 2^32 is therefore algebraically equivalent modulo 2^32. For this fixed domain x<=10^11, the exact upper count pi(10^11)=4,118,054,813 < 2^32 (independently established in the earlier rank dossier and rechecked here). All required final high counts, including the retained anchor, lift uniquely to ordinary integers. Initial intermediate high values can exceed 2^32, but their wrap does not alter the final result. The low chart remains exact throughout and supplies all primality/basis decisions. The implementation uses a 32-bit view of the inherited high allocation, then restores only the two final 64-bit values needed by V5. It does NOT reduce the actual inherited allocation size. Do not extend LIMIT without rechecking or widening this representation. Modes `word`, `word_reciprocal`, `word_retire`, `word_all` respectively combine this with reciprocal and retirement options.

## 4. आवर्त + वेध: extended wheel choices
The additional optional wheel periods are 30,030 (adds 13, phi=5,760) and 510,510 (adds 17, phi=92,160). The surviving denominators remain closed under multiplication by subsequent divisor rows. Restore all initial wheel primes separately. Initialize the wheel prefix by marking multiples and counting survivors, not by testing every number against every prime. Larger wheels reduce counting cells but incur extra initialization and memory. V6 default `auto` was fixed before the independent holdout: use unchanged V5 tight for N<100,000 (unless explicit extended wheel); otherwise word_all with wheel 2310, changing to 30030 at N>=500,000,000. Explicit wheel and strategy overrides available. 510510 and full last-reader remain experimental. The decision is empirical from exploratory timings and not an asserted universal optimum.

## 5. Measured results
Five alternating rounds, same indices, independent reference endpoint checks after timing. Native chart allocation, construction, local correction and Python call overhead included. Lehmer setup excluded from timed warm queries and recorded in JSON. Seeds 3202672/3202673; 91 exploratory and 91 fresh holdout occurrences, V5 calibration ranks excluded. The two fixed small exploratory examples and the existing predictor are not independent calibration samples. No earlier engine modified to make the benchmark easier.

| Group | Queries | V5 tight (ms) | V6 auto (ms) | Native Lehmer (ms) |
|---|---:|---:|---:|---:|
| small | 30 | 0.140 | 0.150 | 0.044 |
| medium | 30 | 0.707 | 0.551 | 1.337 |
| large | 16 | 3.854 | 3.011 | 23.642 |
| very_large | 8 | 9.067 | 7.594 | 144.561 |
| extended | 4 | 15.232 | 12.177 | 426.530 |
| upper | 3 | 46.988 | 37.125 | 2722.242 |

| Metric | V5 | V6 auto |
|---|---:|---:|
| ms | 75.988 | 60.608 |
| calls | 91 | 91 |
| updates | 46,509,529 | 41,473,001 |
| retired_updates | 0 | 2,250,315 |
| local_marks | 372,513 | 372,513 |
| local_span | 171,680 | 171,680 |
| single_count_actual | 91 | 91 |
| peak_bytes | 1,433,553 | 1,654,208 |

Holdout aggregate (sum of group medians): 75.988 ms to 60.608 ms; 1.254x throughput; 20.24% less time. Counting updates reduced by 5,036,528 (10.83%), including 2,250,315 explicit dead-cell skips; remaining savings come from the larger wheel. V5 and V6 each used one complete chart for all 91 fresh queries; same local correction span and mark count. The small groups use the same V5 kernel, so apparent timing differences are not algorithmic gains. Reciprocal/retirement implementation and additional wheel improve larger queries. Peak counted array and temp memory increased: 1,433,553 to 1,654,208 bytes, excluding wheel prefix; including the prefix the measured per-query peak estimates are 1,442,797 and 1,774,332 bytes. Not process RSS. Reciprocal allocation and chart initialization overhead remain. The exploratory full last-reader profile saved 6,614,515 updates but took 79.693 ms versus V5 70.107 ms; not selected. The 510510 wheel was slower overall over the tested large groups despite fewer counting cells.

## 6. Validation
182 benchmark rank occurrences across two sets, all outputs matched independent Lehmer. 364 benchmark endpoint checks pi(p)=N, pi(p-1)=N-1. Four new V6 methods, 3,552 independent bounded count comparisons, 2,664 bounded rank comparisons against V5, 24 large-rank endpoint checks, five maximum-count wheel checks, and 40,064 reciprocal comparisons. 26/26 rank-family tests passed and 45/45 documentation examples passed. Maximum configured rank P(4,118,054,813)=99,999,999,977 remains exact. Full integrated repository suite was not rerun. 87 previous Python source modules preserved byte-for-byte. The 32-bit representation relies on the fixed domain bound, so no extension beyond 10^11. Complete high-chart differential reuse is not implemented. No GitHub commit.

## Reproduce
`make -C native rank rank-reference`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v6.py`; `PYTHONPATH=. python tools/benchmark_sc32_rank2_v6.py --holdout`; `PYTHONPATH=. python -m unittest discover -s tests -p 'test_sc32_rank*.py' -q`; `python tools/check_documentation_examples.py`. Source: `native/derived/sc32_rank2_v6.inc`, `src/siddhanta_cakra/rank2_v6.py`; tests `tests/test_sc32_rank2_v6.py`. [Exploratory](benchmark.json) · [Holdout](holdout.json) · [Validation](validation.json).
