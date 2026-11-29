# SC-30 — अभेदचक्र: invariant-state direct determination

## Scope and provenance
Siddhanta Derived chart research, based on SC18–29 existing exclusion, direction, power, predecessor, rhythm and order constraints. Established modern order theory, Lucas/Chebyshev trace identities and CRT arithmetic; no historical Sanskrit primality attribution. No added external primality algorithm in the SC determination path; modern controls are explicitly separate. Retain all previous defaults. This is a direct uint64 determination experiment; no recursive certificates. Independent exact verification of passed inputs occurs after timed queries. Status: 0 composite, 1 exact, 2 candidate, 3 invalid. Default B=10000, exact coverage through B²; outside verified exact conditions passing inputs remain candidates.

## Existing-state order information
For every prime divisor p of an odd screened n, the signed power endpoint implies 2^(n−1)=1 mod p. A negative predecessor 2^(odd*2^i)=−1 establishes 2^(i+1)|ord_p(2). A nontrivial triple terminal branch z²±z+1=0, under the appropriate sign, establishes full 3-part of n−1; the candidate has been screened against 2 and 3, so the branches cannot coincide mod p. A positive endpoint alone does not establish a full 2-part. Preserve *partial* known order factors rather than discarding them if they are not the full valuation of n−1.

For a table direction x (2≤x≤8), D=x²−1 is a unit modulo n after small-divisor exclusion. In each residue field or split algebra the norm-one element alpha has order dividing p±1. Trace values 2,−2,−1,1,0 correspond to exact orders 1,2,3,6,4 of alpha^j; V_j²=3 corresponds to order 12 for p>3. Since V_(2j)=V_j²−2, the preceding signed state supplies its exact 2-part at the observed index. At a triple-index branch, the ±1 and square=3 states also certify the full 3-part of n+1. For fivefold and sevenfold terminal polynomials, nontrivial accepted branches establish respectively the full 5- or 7-part, since the polynomial evaluated at the trivial endpoint gives ±5 or ±7, units for these p. These facts are uniform for all prime divisors, not probabilistic inferences. When no table direction exists, use the original fallback and do not infer trace order support. No additional exponentiations in `observed` or `positions` mode.

## Inverse-free intersection
A|n−1 and B|n+1 are established order supports; p=1 mod A and p=±1 mod B. Put M=lcm(A,B,2), including the known oddness of p. gcd(A,B) divides 2. The positive CRT class is p=1 mod M and the negative is p=n mod M because n itself satisfies the negative class. Thus no modular inversion is necessary. Both first allowed integers greater than 1 exceeding floor(sqrt(n)) implies primality. Use squared comparisons to avoid computing a square root. `positions` can explicitly divide n by up to four remaining integer positions across both classes; if any divisor is found return composite, and if all are excluded return exact. If cap exceeded, return candidate. The bound is deliberately conservative: a composite allowed integer may obstruct proof; the procedure never treats prospective unverified supports as established.

For `remaining`, use prospective SC29 smooth supports to gate extra work. Only missing full prime-power factors receive a witness computation from a shared state; retain observed partial 2-parts and other verified parts, upgrading by lcm on success. This differs from the zero-extra-witness observed and positions profiles. The gate is not a proof; actual verified supports are re-intersected before exact status. The SC28 special trace shortcut is retained.

## Reproducible example
n=16903183035824078849, x=2, trace rhythm=3, sign=−1. From existing arithmetic states A=65536, B=1062882. M=34828517376; floor(sqrt(n))=4111348080. First positive divisor position 34828517377, negative 31853510657. Both exceed the square root. Independent bounded prime test passed outside timing. Neither A nor B alone excludes all small divisor positions. No extra witness exponentiation required.

## Modern comparison — reference only
GMP 6.3.0 `mpz_probab_prime_p(n,25)` and `reps=24` (trial division + BPSW stage, no extra MR rounds under this version's documented schedule) are library screening controls; do not label all returns exact. Existing exact MR uses the seven uint64 bases {2,325,9375,28178,450775,9780504,1795265022}. Added modern-only reference entry point uses the *same* SC25 exclusion/bitmap front end and compares GMP MR vs native Montgomery MR and matched GMP25. Modern implementations never run inside SC30 determination. References: [GNU MP manual](https://gmplib.org/manual/Number-Theoretic-Functions), [Forišek and Jančina, Theorem 3](https://ceur-ws.org/Vol-1326/020-Forisek.pdf). These are source links for reference algorithms, not source claims for SC. Same machine, raw native buffers, median five alternating rounds; setup, packing, independent passed-only verification excluded. Known labels are computed by unchanged deterministic MR separately before timing. Inputs are reproducible from the fixed seed, structured sets intentionally favor specified order rhythms, and counts are occurrences rather than cross-dataset unique values. No claim of universal exactness or superiority.

## Benchmarks (milliseconds)
| Dataset | SC27 | SC28 | SC29 shared | SC30 observed | positions | remaining | GMP25 | GMP24 | MR | matched GMP MR | matched native MR | matched GMP25 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 84.972 | 80.906 | 87.787 | 86.900 | 84.913 | 85.401 | 230.086 | 212.319 | 151.759 | 139.150 | 197.978 | 226.183 |
| fresh_odd_u64 | 157.313 | 154.392 | 163.062 | 159.821 | 158.030 | 161.781 | 450.105 | 411.121 | 285.872 | 256.885 | 376.907 | 441.557 |
| prime_only | 25.421 | 24.770 | 26.519 | 24.658 | 25.263 | 26.651 | 150.894 | 128.212 | 76.541 | 74.329 | 107.666 | 150.110 |
| smooth_minus | 6.075 | 6.266 | 8.986 | 6.076 | 6.150 | 8.078 | 16.710 | 14.102 | 9.865 | 9.615 | 14.325 | 15.496 |
| smooth_plus | 6.536 | 6.514 | 8.832 | 6.028 | 5.959 | 8.179 | 22.688 | 19.995 | 15.369 | 9.616 | 13.291 | 21.911 |
| joint_crt_structured | 5.853 | 6.154 | 11.602 | 6.063 | 5.838 | 10.545 | 28.475 | 22.760 | 16.221 | 11.252 | 14.034 | 24.704 |
| mixed_64bit | 2.769 | 2.975 | 3.325 | 2.773 | 2.877 | 3.067 | 9.752 | 11.074 | 8.042 | 6.168 | 5.768 | 8.998 |
| adversarial | 0.244 | 0.242 | 0.256 | 0.226 | 0.242 | 0.232 | 0.718 | 0.733 | 0.251 | 0.199 | 0.242 | 0.746 |
| fresh_carmichael | 0.685 | 0.689 | 0.718 | 0.664 | 0.686 | 0.698 | 1.999 | 2.170 | 0.780 | 0.573 | 0.822 | 2.321 |
| trace_counterexamples | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 |
| rhythm_262144_531441 | 4.579 | 4.271 | 7.578 | 4.171 | 4.375 | 5.120 | 19.249 | 17.701 | 15.027 | 8.282 | 9.647 | 18.904 |
| rhythm_531441_262144 | 3.950 | 4.265 | 7.138 | 4.084 | 4.111 | 4.518 | 10.566 | 9.349 | 7.218 | 7.023 | 10.641 | 10.517 |
| rhythm_262144_390625 | 4.005 | 3.859 | 6.000 | 3.813 | 3.685 | 5.074 | 17.325 | 16.045 | 12.142 | 6.172 | 7.926 | 17.313 |
| rhythm_262144_823543 | 3.278 | 3.461 | 6.106 | 3.275 | 3.463 | 4.649 | 15.033 | 13.739 | 11.481 | 5.712 | 7.396 | 14.801 |

## Exact status counts
| Dataset | Inputs | Prime labels | SC28 | SC29 | SC30 observed | positions | remaining |
|---|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1000000 | 22826 | 0 | 0 | 0 | 0 | 0 |
| fresh_odd_u64 | 1000000 | 46233 | 0 | 0 | 0 | 0 | 0 |
| prime_only | 22826 | 22826 | 0 | 0 | 0 | 0 | 0 |
| smooth_minus | 30000 | 1765 | 0 | 680 | 8 | 11 | 680 |
| smooth_plus | 30000 | 1779 | 0 | 123 | 0 | 0 | 655 |
| joint_crt_structured | 20000 | 1893 | 0 | 1158 | 4 | 19 | 1572 |
| mixed_64bit | 10000 | 2560 | 241 | 293 | 242 | 246 | 304 |
| adversarial | 489 | 0 | 0 | 0 | 0 | 0 | 0 |
| fresh_carmichael | 1181 | 0 | 0 | 0 | 0 | 0 | 0 |
| trace_counterexamples | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| rhythm_262144_531441 | 20000 | 1394 | 0 | 32 | 909 | 926 | 929 |
| rhythm_531441_262144 | 20000 | 1337 | 0 | 923 | 915 | 915 | 923 |
| rhythm_262144_390625 | 20000 | 1135 | 0 | 13 | 170 | 235 | 658 |
| rhythm_262144_823543 | 20000 | 1094 | 0 | 38 | 356 | 367 | 930 |

Total 2,194,499 occurrences; 104,842 prime-pass occurrences; 104,514 distinct within-dataset passed-input validations; zero observed false positives/negatives across all timed profiles. Exact counts: {'sc28': 241, 'sc29': 3260, 'observed': 2604, 'positions': 2719, 'remaining': 6651}. The remaining profile used 32,798 counted extra witness calls (including common state starts) versus 48,915 for SC29 shared, but exact coverage is not identical; this is not an equal-work speed comparison. On the dedicated 80,000 rhythm occurrences, observed established 2,350 exact statuses, positions 2,443, SC29 1,006, remaining 3,440; SC28 none. Ordinary random/odd samples yielded no exact upgrades. The observed profile is slower than SC28 on both random million-input sets, close on prime-only data, and slightly faster on several structured sets. On adversarial and Carmichael sets, matched exact MR is faster. No general speed improvement established. More complete `remaining` exact coverage is a trade-off, not a faster screening path. No >64-bit benchmark in SC30; arbitrary precision still requires existing earlier SC paths. The bounded reference MR guarantee is stronger than candidate screening. No claim that the chart operations are historically attested primality rules. No GitHub commit.

## Reproduction
`make -C native`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `PYTHONPATH=. python tools/benchmark_sc30.py`; `PYTHONPATH=. python tools/benchmark_sc30.py --rhythm-only`. [SC implementation](../../../../src/siddhanta_cakra/abheda.py), [native SC kernel](../../../../native/derived/sc30_abheda.inc), [reference-only kernel](../../../../native/modern/sc30_reference.inc), [modern reference Python API](../../../../src/siddhanta_cakra/abheda_reference.py), [tests](../../../../tests/test_sc30_abheda.py), [benchmark](benchmark.json), [rhythm benchmark](rhythm_benchmark.json), [validation](validation.json).

Final regression: 324 integrated unit tests passed; 45 documentation arithmetic checks passed. All 75 previous src Python files are byte-for-byte preserved.
