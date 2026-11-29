# SC-17 — प्रतिचक्र (Reverse mathematical chart)

Scope: SC-only forward/reverse intersection. Existing proof algorithms, GMP kernel, independent verifier and SC-11 default unchanged. No new historical attribution. A search proposal is not a primality certificate.

## Reverse chart derivation

For a parent N and known child q satisfying `elliptic_order_bound(N) < q < N`, write H=floor(sqrt(4N)). A proposed elliptic order M=kq must lie in [N+1−H,N+1+H] for prime N. Thus k ranges from ceil((N+1−H)/q) to floor((N+1+H)/q). Since q>sqrt(N), the interval has length <4q and contains at most four multiples. This uses the existing Hasse constraint and certificate bound, not a new theorem. The interval is a search restriction for composite candidates, not a primality conclusion. For each M, set t=abs(N+1−M), Z=4N−t². For each squarefree family s, test Z%s=0 and w=isqrt(Z/s), sw²=Z; propagate to each D=−sf² when f divides w and t is even if D is divisible by four. Preserve all matching labels. These are necessary norm relationships, not a guarantee that the constructed curve has order M. The existing verified finite-point, q-order and recursive-child checks remain authoritative.

Example N=1009, q=79, strict conservative bound 49; H=63 and M in [947,1073]. Possible multiples 948 and 1027. For M=948, t=62, Z=192=3×8². Supported discriminants −3, −12 and −48 are recovered. For 1027, t=17, Z=3747=3×1249, not a supported norm, so it is excluded. The chart recovers proposals without a modular square root or Euclidean descent. It does not establish primality of either N or q.

## Search modes

- `off`: matched forward-only control.
- `all`: add reverse proposals for every discovered child, including rho-prepared children. Optional neighbor seeds use already available N±1 residuals.
- `early`: also add reverse associations at each rotating 14-discriminant region; retain ordinary early bounded-leaf restriction, and cache reverse rows per parent/child.
- `targeted`: apply reverse only to bounded child candidates in opened regions, with no neighbor seeding or final full-chart reverse pass. This is the most economical tested mode; the tested profile uses stage_size=14, feedback=True, default lightweight ChartOptions. It retains forward search fallback.

For a known child, this chart can add unopened discriminant labels without constructing their norm charts. There is no general efficient method here for discovering the unknown child directly; arbitrary q enumeration is deliberately not attempted. Rank order and early attempts can alter bounded search outcomes. The original proof verifier is unchanged and independently rechecks every successful result.

## Validation

109,989 integer parent/child pairs checked against brute interval enumeration (including composite moduli), max four multiples. 4,883 prime parent/prime child comparisons against independent per-discriminant norm enumeration. 3,080 forward labels with eligible prime children checked for membership in reverse chart (prime N in (427,2000]); no missing labels. Four new test methods, 264 integrated tests and 45 documentation arithmetic checks passed. Native backend compiled with original Makefile. Original 61 Python source modules preserved byte-for-byte.

## Complete proof benchmark

Fixed prior sample, holdout and large limits; native GMP search and independent verifier. Cold small-prime support cache per input. Time includes internal certificate verification; external verification not timed. `archive1` is exploratory before the final selective profile and duplicate probable-screen elimination. Final and reversed final rounds use packaged source. The raw `reverse_successes` metric counts successful early attempts in reverse-enabled regions (or successful neighbor attempts), not proofs uniquely attributable to reverse. `reverse_new_rows` counts labels not in the currently opened association map, not unique additional proofs. Counts include recursive parents.

| Profile | Final forward s | Final reverse s | Median s | Proofs each |
|---|---:|---:|---:|---:|
| SC11 | 1.492013 | 1.437812 | 1.464913 | 18/18 |
| SC16 family | 1.465920 | 1.443478 | 1.454699 | 18/18 |
| SC16 staged | 1.382251 | 1.416504 | 1.399378 | 18/18 |
| SC17 all | 1.388983 | 1.568469 | 1.478726 | 18/18 |
| SC17 early | 1.415399 | 1.683574 | 1.549487 | 18/18 |
| SC17 targeted | 1.360747 | 1.445179 | 1.402963 | 18/18 |

Final forward one-run neighbor mode 1.428596 s; early without neighbor 1.396628 s. Both proved 18/18. Targeted vs matched staged: 2,004 orders each; 884 vs 886 point attempts; 10 early successes each. Targeted evaluated 14 child seeds, 15 order multiples, 20 associations (6 outside open chart). Unrestricted full-chart reverse evaluated 314 seeds, 315 multiples, 457 associations, 0 outside the complete chart; 456 forward candidate rows at final-ranking stages (other reverse rows include factor-preparation stage). Neighbor seeding added 21 seeds, no additional rows or early proofs on the archived run. No significant time improvement attributable to reverse. Median of two runs is descriptive, not a statistical performance guarantee.

| Profile | Holdout six s / proved | 101 digits s | 200 digits s |
|---|---:|---:|---:|
| SC11 | .823661 / 5 | .262512 | 1.582093 |
| SC16 | .810547 / 5 | .253448 | 1.498939 |
| SC16 staged | .799916 / 5 | .257602 | 1.408956 |
| SC17 targeted | .855737 / 5 | .299352 | 1.413764 |
| SC17 early | .832648 / 5 | .274250 | 1.461134 |

All 101-digit tests proved prime; all 200-digit tests inconclusive. 292 final attempts, 282 certificates reverified in memory (repeat inputs included), ten inconclusive. Exploratory runs separately retained. No serialized replay claim. No production comparison. Keep SC11 as default and reverse as opt-in. Next research: use trace/cofactor intersections to prioritize *finding* an eligible child, with a measurable work budget, not enumerate arbitrary children.

## Reproduce

From repository root: `make -C native`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`; `PYTHONPATH=. python tools/benchmark_sc17.py archive_final`; `PYTHONPATH=. python tools/benchmark_sc17.py archive_reverse sc17targeted sc17early sc17all sc16staged sc16 sc11`. Source [reverse.py](../../../../src/siddhanta_cakra/reverse.py), [sc17_search.py](../../../../src/siddhanta_cakra/sc17_search.py), [tests](../../../../tests/test_sc17_reverse.py), [raw results](benchmark.json), [validation](validation.json).
