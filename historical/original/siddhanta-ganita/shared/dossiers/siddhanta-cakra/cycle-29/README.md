# SC-29 — व्यापकचक्र: generalized order intersection

## Scope and provenance
Direct determination, not recursive certificate generation. Source lineage is SC-18–28 derived chart strategies: दिशा, वेध, दृष्टि, आवर्त, लय, सम्बन्ध, सन्धि, मूल. The mathematics is established order theory, congruence intersection, and composition of Lucas-type traces. No new historical Sanskrit theorem is claimed. All earlier algorithms and defaults remain unchanged. The SC-29 API is optional, intended for investigation of exact coverage rather than speed on arbitrary inputs.

## Exact rule
For odd n surviving the existing exclusion conditions, the power endpoint implies 2^(n−1)=1 mod n. If l^a is the full l-part of n−1 and gcd(2^((n−1)/l)−1,n)=1, every prime p|n has l^a|ord_p(2)|p−1. Accumulate only verified parts in A.

For a chart direction x with gcd(x²−1,n)=1, put alpha=x+sqrt(x²−1), norm 1. V_j=alpha^j+alpha^(−j). The signed trace endpoint at (n+1)/2 implies V_(n+1)=2. Modulo each p|n the norm-one quantity belongs to the split group of size p−1 or nonsplit group of size p+1. In either case V_j=2 implies alpha^j=1 (the equation (alpha^j−1)^2=0 in a field; for the split algebra apply it in both components). Thus gcd(V_((n+1)/l)−2,n)=1 verifies the full l-adic part of n+1 in the order mod every p. Accumulate in B. If a signed half-endpoint is negative, the corresponding full 2-adic part is already verified. Nonzero discriminant is explicitly checked for the generalized trace path. No assumption of primality is used to justify an exact classification.

Every p|n must satisfy p=1 mod A and p=±1 mod B. Let L=floor(sqrt(n)), g=gcd(A,B), M=lcm(A,B). The plus class has first integer >1 equal to 1+M. The minus class has no solution if g does not divide 2; otherwise solve (A/g) k = −2/g mod (B/g), with p=1+A*k. The least nonnegative k gives the first candidate >1 unless k=0, in which case the next is 1+M. If neither class contains any integer in [2,L], n is prime. This criterion is conservative: even impossible composite residue positions can prevent an exact result. A and B are verified orders, not just factors of n±1.

## Shared witness computation
For smooth potential S|n−1 compute z=2^((n−1)/S), then z^(S/l) supplies the existing witness. For R|n+1 compute w=V_((n+1)/R), then V_(R/l)(w) supplies the existing trace witness by V_(ij)(t)=V_j(V_i(t)). The shared profile uses the already verified negative signed endpoint for the 2-part. All arithmetic is mod n. The smooth gate uses the product upper bound, then the exact CRT test on the maximum prospective support; it never upgrades status without actual witnesses. The power shortcut can terminate before trace. No new factor recovery, modern classifier, or recursive certificate is called.

## Example
n=8044808979129781249, x=6, A=28431, B=75031250; floor sqrt(n)=2836337247. The plus class starts at 2133213468751; minus at 214364281249. Both exceed floor sqrt(n), even though neither individual order constraint excludes all small divisor positions. Independently checked by bounded exact primality outside timing. See benchmark.json and benchmark script for reproducible inputs.

## Profiles
- `baseline`: unchanged SC-28 order profile.
- `smooth`: independent witness exponents with early power-only exact exit.
- `post`: independent witnesses after both endpoint screens (eligibility may be computed before trace).
- `shared`: shorter starting states, composed witnesses, signed 2-part reuse and early power exit.
Return statuses 0 composite, 1 exact prime, 2 candidate, 3 invalid. On failed exact eligibility or insufficient support, preserve candidate screening; do not falsely upgrade. uint64 only; default coverage bound B²=100 million unchanged. Shared is recommended only as an optional exact-coverage experiment; prior speed defaults retained.

## Benchmark
Five alternating rounds on matched native buffers, input packing, chart setup and independent validation excluded. Pre-established deterministic MR labels used for false negatives; independent Python bounded check only on distinct passed inputs within each dataset. Seed 290071; two million fresh random/odd values, structured sets intentionally selected for smooth n±1, archived hard inputs and a repeated prime subset. Counts include occurrences, not unique cross-dataset inputs. No observed errors across all profiles. Final run after optimizing constant divisor extraction and implementing shared witnesses; initial run retained separately.

| Dataset | SC28 ms | SC29 independent ms | SC29 shared ms | New exact |
|---|---:|---:|---:|---:|
| random million |94.189|97.966|94.794|0|
| odd million |152.854|158.120|158.409|0|
| prime-only |25.070|27.242|26.385|0|
| smooth minus 30000 |6.135|9.457|8.414|651|
| smooth plus 30000 |6.339|9.901|8.884|120|
| joint CRT 20000 |5.987|13.745|11.410|1196|
| mixed 10000 |2.590|3.145|3.428|52|

2,114,737 occurrences; 100,250 prime passes; 99,925 distinct within-dataset passed-input validations; 2,019 additional exact upgrades (122 power-only, 730 trace-only, 1,167 joint). Neither random dataset yields an upgrade. Shared witnesses reduce the structured joint runtime by ~17% vs independent witnesses, but remain slower than SC28 screening. No universal speed or exactness advantage. GMP probable-prime and bounded deterministic MR comparisons in benchmark.json are external controls only, with different guarantee levels. No fresh 200+ digit test: SC29 uint64 only. No historic gate change.

## Reproduce
`make -C native`; `PYTHONPATH=. python -m unittest tests.test_sc29_vyapaka`; `PYTHONPATH=. python tools/benchmark_sc29.py`. [Implementation](../../../../src/siddhanta_cakra/vyapaka.py), [native kernel](../../../../native/derived/sc29_vyapaka.inc), [tests](../../../../tests/test_sc29_vyapaka.py), [final benchmark](benchmark.json), [first benchmark](first_benchmark.json), [validation](validation.json).
