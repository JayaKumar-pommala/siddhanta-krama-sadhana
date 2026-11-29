# SC-32-R2-V13 — पूर्णसंयुक्तचक्र: symmetric late-row contraction

## Scope
Exact arbitrary Nth-prime rank determination, not preceding-prime enumeration or a precomputed answer table. Preserves V5 scheduling and V11 small-rank paths; V13 default uses V11 below 100,000, symmetric primary-only counting otherwise. Existing wheel selection and virtual rows unchanged. Optional `symmetric_paired` combines V10 paired early rows with the new tail; it reduces writes but is not the default. Modern algorithms are reference-only. These are derived counting relationships, not claims of historical Sanskrit primality algorithms. Numerical position limit remains 10^11, maximum rank 4,118,054,813. No domain expansion: the existing 32-bit modular high-count storage must be revalidated or widened before that.

## Derivation — सममिति + बहुचक्र + अभेद
Let r=floor(sqrt(x)). Let the low chart finish through divisor rows <=cut, with cut at least floor(sqrt(r)). Let `ps` be the ordered primes outside the wheel through r, `j` their zero-based ranks, and `start` the first index after cut. For a retained high source denominator p in the late rows, the old tail corrects its early state by the sum of C(floor(x/(p*q))) - index(q) over cut<q<p and q²p<=x. All arguments are <=r because p*q>=r+1 and x<(r+1)^2. This counts triples with cut<q<p, q<=k, p*q*k<=x. Interchanging the finite sum fixes q. Separate k=q: its contribution is max(0,C(min(r,floor(x/q²)))-index(q)-1). For k>q and p>q the admissible (p,k) region is symmetric. Count the half p<=k twice, subtract the diagonal once. For fixed q, sum over q<p<=min(r,floor(sqrt(x/q))) of 2*(C(floor(x/(q*p)))-index(p))-1. Thus one shorter triangular traversal plus boundary counts yields precisely the former triple correction. The base late source sum is unchanged. Accumulate modulo 2^32 for retained high state; final count lifts uniquely within the unchanged domain. The low divisor basis and repair remain exact. No new prime-counting algorithm is called inside SC. This is a finite combinatorial rearrangement of the existing SC recurrence, akin to ordered factor-product counting. It does not establish a new asymptotic complexity bound.

## Fresh holdout
111 arbitrary ranks, seed 321391, three alternating rounds. Warm immutable wheel/reference setup outside timing, all counting and local rank correction included. Independent Lehmer endpoint checks outside timing. Matched Lehmer uses same V5 prediction with independent count/repair. Meissel/Legendre matched only tested in small and medium groups. Exact same ranks, all results agree. Default symmetric route was selected before this holdout; paired is a comparison. Sum of group median times, not the median of one aggregate run. All times ms.

| Group | Queries | V11 | V12 | V12 primary | V13 symmetric | V13 paired | Matched Lehmer | Lehmer |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| small | 30 | 0.029167 | 0.036199 | 0.075304 | 0.036134 | 0.034123 | 0.050103 | 0.042886 |
| medium | 50 | 0.301511 | 0.288684 | 0.615765 | 0.300380 | 0.278800 | 0.519442 | 1.959178 |
| large | 16 | 2.616784 | 2.809584 | 2.731475 | 2.137325 | 2.026942 | 5.044925 | 32.512841 |
| very_large | 8 | 5.307215 | 5.085683 | 5.507730 | 4.460754 | 4.328318 | 28.169116 | 151.846092 |
| extended | 4 | 8.495421 | 7.645519 | 7.045522 | 6.073316 | 6.290195 | 68.343969 | 339.278558 |
| upper | 3 | 23.126175 | 24.771832 | 22.653047 | 19.280417 | 22.613990 | 525.025027 | 2639.915663 |
| Total | 111 | 39.876273 | 40.637501 | 38.628843 | 32.288326 | 35.572368 | 627.152582 | 3165.555218 |

## Operation totals
| Operation | V12 primary | V13 symmetric | V13 paired |
|---|---:|---:|---:|
| calls | 119 | 111 | 111 |
| one_chart | 109 | 111 | 111 |
| updates | 27739775 | 23114024 | 16555290 |
| tail_terms | 5537189 | 877675 | 877675 |
| tail_sources | 135194 | 128565 | 128565 |
| symmetric_terms | 0 | 877675 | 877675 |
| boundary_groups | 0 | 3945 | 3945 |
| fallback_calls | 8 | 0 | 0 |

Late terms count low-count lookups in the tail; boundary groups and other overhead are separate. V12 primary includes fallback probes on two small ranks; for a clean tail-only example P(4,118,054,813)=99,999,999,977, 2,025,525 old tail terms vs 280,738 new symmetric terms with same wheel and no fallback. V13 default uses the V11 route for small ranks; no claimed new small-rank speedup. Peak counted per-query memory for holdout remains 1,838,292 bytes (excludes persistent wheels and total process RSS). Fully paired profile reduces destination updates further but is slower overall.

## Independent count-only diagnostic
| x | pi(x) | V12 | V13 symmetric | V13 fixed | Lehmer | Meissel | Legendre | SymPy |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 271849 | 23792 | 0.031224 | 0.007223 | 0.004675 | 0.002156 | 0.001974 | 0.001165 | 0.732797 |
| 1934789 | 144448 | 0.016194 | 0.011423 | 0.009604 | 0.011023 | 0.004222 | 0.003769 | 1.764610 |
| 7931759 | 535489 | 0.030129 | 0.023208 | — | 0.016965 | 0.009792 | 0.009955 | 4.530775 |
| 83492761 | 4861227 | 0.146228 | 0.119477 | — | 0.256213 | 0.036839 | — | 22.002587 |
| 932547131 | 47586796 | 0.645350 | 0.616980 | — | 3.272410 | — | — | — |
| 7164382591 | 331052359 | 2.624542 | 1.809672 | — | 24.728493 | — | — | — |
| 91822715133 | 3794665700 | 10.874843 | 8.465259 | — | 297.285253 | — | — | — |

Three warm runs, same positions as V12 count diagnostic, SymPy cache cleared. Fixed chart is inherited V11 stack count exposed explicitly, not a new algorithm. Meissel and Legendre remain faster on smaller tested positions; larger symmetric counts improve. Actual primecount and primesieve still missing. `curl` attempt to GitHub failed DNS resolution. No timings for LMO, Deleglise–Rivat, Gourdon or optimized library nth-prime. Reference harness retained and updated to use exactly V13 holdout ranks; only real installed library timings are recorded.

## Validation and reproducibility
Five new test methods passed; 3,096 bounded count comparisons, 624 bounded rank comparisons, six explicit triple-symmetry examples, 72 larger-count comparisons, boundary and actual fallback checks. 222 holdout endpoint checks. 45 documentation checks passed. Broader rank family timed out after 25 seconds; no full-suite pass claimed. All 95 earlier src Python files unchanged. No GitHub commit.

`make -C native rank rank-reference rank-v12-reference`

`PYTHONPATH=. python -m unittest discover -s tests -p test_sc32_rank2_v13.py -q`

`PYTHONPATH=. python tools/benchmark_sc32_rank2_v13.py`

`PYTHONPATH=. python tools/benchmark_sc32_rank2_v13_counts.py`

`PYTHONPATH=. python tools/benchmark_sc32_rank2_v13_external.py --threads 1`

[Benchmark](benchmark.json) · [Count benchmark](count_benchmark.json) · [External status](external.json) · [Validation](validation.json).
