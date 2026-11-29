# SC-14 — चलचक्र (Dynamic chart)

**Scope:** SC-only interaction and rotation; no new proof theorem, modern primality method, native kernel, historical attribution or SG cycle. SC11's mixed certificate verifier is unchanged. SC13 is the baseline for full chart operation; SC11 is the lighter speed control. This is a bounded experiment, not a universal performance result.

## 1. आवर्त + दिशा: canonical root orientation

For target T>4 and 0<r<T, let s=min(r,T-r). The Euclidean descent starting from T-s first takes remainder s (unless r=s=T/2, which is already its own representative). Since T-s>=T/2>sqrt(T), it cannot be a terminating small remainder. Both orientations reach the same first remainder b with b²<=T. The norm equation and all trace signs are unchanged. The symmetry applies to roots of n and lifted roots of 4n; do not discard different non-opposite lifts. Root 0 and any target boundary remain handled by the inherited generator. Every 42-D order set for the first 300 primes >=7 through 2000 was checked against the unchanged native generator: 12,600 comparisons. The archived full dynamic configuration reduced Euclidean descents 5,150 -> 2,575; light configuration 5,708 -> 2,854. This halves descent starts, not all proof arithmetic.

## 2. दृष्टि + विपरीत + वेध: hit-driven chart

Set c=n+1, P=product of the primes through the configured trial limit. Represent both present opposite orders as H=c²-t²; if only one exists, H is that actual order. First compute G=gcd(P,product(H_i)). For each orbit use g_i=gcd(G,H_i), then strip each actual order m by repeated gcd(m,g_i). For any prime p|P, p divides an order iff p divides its corresponding hit support and that order. Thus the residual is identical to independent stripping; no full matrix or unused masks need be built. This is a specialization of the existing SC13 paired profile, not a new primality theorem. Optional audit enumerates each actual hit, rotates the modular coordinates by a quarter turn according to residue magnitude, restores diagonal labels, and checks every individually valid norm's exclusion rule. An audit violation raises rather than silently deleting a factor. Invalid norms confer no exclusion. Audit is slower and is not the light default. The 9×9 and 10×10 coordinate views remain inherited SC13 APIs, not required arithmetic passes. Rotation of a plotted tile does not itself give a new number-theoretic condition.

## 3. Opposition across recursive neighbors

Use one large gcd for q−1 and q+1: G_q=gcd(P,q²−1), followed by gcd(G_q,q−1) and gcd(G_q,q+1). Only when both neighbors are uncached. The existing support tree recovers multiplicities and bounded exact residual factors. No assumption q is prime. This may prepare q+1 earlier than necessary; ablation is included. Neighbor certificate construction and verification remain the original SC11 methods.

## 4. पद्म + व्यूह + श्रेष्ठपथ: incremental and feedback regions

Rotate the list of discriminant blocks by parent residue modulo number of blocks (deterministic heuristic, no theorem of preferred orientation). Before a feedback run, retain zero and positive Jacobi symbols, and skip D only if Jacobi(-d,n)=-1, with d=-D/4 when divisible by 4, else -D. A square modulo an odd n cannot have Jacobi -1; this is a necessary condition, never a prime proof. This moves the same necessary screen used in the inherited native root kernel up to the chart layer. It reduces kernel requests, not necessarily modular exponentiations. For each newly opened block, preserve every D association but prepare residuals only for new orders. Attempt exact bounded leaf paths before expanding further; all remaining candidates are ranked together if no early certificate succeeds. Existing global depth/node/rho caps still apply; search order can affect bounded coverage. Feedback42 opens all admissible D in one block; feedback7/14 are progressive. Optional explicit audit does not re-audit old associations when a later stage adds another D to an already prepared order; exact residual is unaffected. All certificate nodes are verified by SC11's independent arithmetic.

## 5. Measured chart preparation

Seven runs with alternating configuration order, all 598 entries (408 distinct orders, 204 orbits); support product prebuilt outside timing. Median ms: SC13 active 41.437; SC13 paired 24.017; SC14 hit-driven 23.879; explicit audit 64.342. All residuals match archived CSV exactly. The hit-driven profile is ~1.74x faster than active SC13, effectively tied with paired SC13. Audit performs 941 actual-hit diagonal and 1,382 norm-constraint checks and is slower. It is not an all-operations speed improvement.

## 6. Complete proof results

Same archived 18 candidates, same compiled backend, same limits; support cache cleared before each case. Independent verifier called inside the measured generator and again outside timing. Archive runs (seconds, all 18/18):

| Profile | First | Reverse | Feedback round |
|---|---:|---:|---:|
| SC11 | 1.50598 | 1.46656 | 1.4333 |
| SC13 lazy active | 1.64113 | 1.50627 | — |
| SC14 dynamic with lookahead | 1.50038 | 1.42601 | — |
| SC14 light | 1.41696 | 1.38614 | 1.3609 |
| SC14 explicit audit | 1.60622 | — | — |
| SC14 stage7 | 1.46926 | — | — |
| SC14 stage14 | 1.44826 | 1.45818 | — |
| SC14 feedback14 | — | 1.43159 | 1.4219 |
| SC14 feedback42 | — | — | 1.6454 |

Three-round medians SC11 1.46656 s and light 1.38614 s (~5.5% less time); first two rounds SC13 lazy active 1.57370 s and SC14 dynamic 1.46320 s (~7.0% less time). Feedback14 versus SC11 in the last two rounds ~1.6% less time. Timings are modest, machine-specific and may be noise at the margins. No external modern engine comparison in this cycle.

SC13 lazy active -> feedback14 (archived reverse run): 2,223 -> 1,140 CM root requests, 1,539 -> 777 kernel calls including rejected requests, 1,992 -> 1,912 order entries, 1,336 -> 1,292 distinct orders, 1,018 -> 888 point attempts, 57 -> 57 elliptic proof nodes. 1,125 negative Jacobi discriminant requests avoided; 234 distinct stage-reuse events; four early proof nodes (not four top-level primes). Equal rho evaluations 486,448. SC11 had 64 elliptic nodes and 1,040 point attempts. Stage7 without feedback reused 610 order occurrences across stages. No new cache hits in archived set.

Holdout: same six prior holdout candidates, all configurations 5/6. SC11 runs 0.8170, 0.9717, 0.8683 s; light 0.8620, 0.8441, 0.8192 s. Mixed direction of difference across runs, no universal speed claim. Feedback14 0.8312 and 0.8121 s in the two corresponding rounds; this is not a new independent dataset. Large single run: 101-digit example SC11 0.3702 s, SC13 0.3306 s, light 0.4132 s, feedback14 0.3628 s, all prime. 200-digit example SC11 1.9955 s, SC13 2.0371 s, light 2.3590 s, feedback14 1.7991 s, all inconclusive. No extra modern algorithms or changed proof acceptance criteria. All 476 recorded cases: 454 prime certificates verified again, 22 inconclusive (repeated inputs, not unique primes).

## 7. Reproduction and status

- [Dynamic arithmetic and canonical orientation](../../../../src/siddhanta_cakra/dynamic.py)
- [Dynamic search](../../../../src/siddhanta_cakra/sc14_search.py)
- [Unit tests](../../../../tests/test_sc14_dynamic.py)
- [Proof benchmark](benchmark.json), [preparation benchmark](preparation.json), [validation](validation.json)
- Build `make -C native`; run `PYTHONPATH=. python tools/benchmark_sc14.py archive sc11 sc13 dynamic audit light light_no_pair light_no_orientation stage7 stage14`; run `PYTHONPATH=. python tools/benchmark_sc14_preparation.py`; run `python -m unittest discover -s tests -q`.

SC11 remains the existing default; SC14 light is a candidate speed profile, feedback14 a richer operation-reduction profile, audit an explicit diagnostic profile. Historical Jyotiṣa rotation rules remain uncollated; names are research labels, not historical claims. Further work should seek an orientation rule with predictive power rather than arbitrary parent-residue starting offsets, and optimize repeated point construction. Production ECPP superiority and the general 200-digit proof remain unresolved.
