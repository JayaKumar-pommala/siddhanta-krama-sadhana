# SC-28 — मूलचक्र — Fundamental direct determination

## Scope and provenance
The unchanged control is SC27 `direct`. No external primality classifier, recursive certificate, factor recovery, or cross-input reuse is used in the timed SC28 determination path. This investigation uses existing signed power and quadratic trace states to derive exact order bounds and an algebraically fused evaluator on selected residue positions. These are applications of established multiplicative-order and quadratic-ring mathematics, not claims of historical Sanskrit primality rules or of a new universal primality theorem. The earlier APIs remain unchanged. `Mula` is optional, with `order` as its default. The `power_audit` and `trace_audit` modes intentionally weaken screening and are diagnostic only; their passes must not be used as primality results.

## 1. Single-direction order shortcut
Let n be an eligible odd input. If 2^(d*2^i) = -1 mod n with d odd, then for every prime divisor p of n, the multiplicative order of 2 in F_p has exact 2-part 2^(i+1). Hence 2^(i+1) divides p-1, so p >= 2^(i+1)+1. If (2^(i+1))²>n, no prime factor can be at most sqrt(n), and n is prime. The code evaluates the existing power chain and signed endpoint requirements; only a valid negative predecessor can provide this shortcut. It otherwise returns the ordinary screening result and continues to the trace condition. The gate considers n=1 mod 1024 with sufficiently large 2-part of n-1, a deliberately conservative eligibility filter. Example: 101711873=97*2^20+1.

For the quadratic direction alpha=x+sqrt(x²-1), V_e=alpha^e+alpha^(-e), e=(n+1)/2, with required sign -1 and e even. A passing existing trace chain implies V_e=-2 mod n, including when it uses the polynomial endpoint factors. Reducing modulo any prime p|n, alpha^e=-1 follows from (alpha^e+1)²=0 in a field containing the root. If x²-1=0 mod p, alpha=±1, which cannot produce -1 at even e; so this degenerate case is impossible. Otherwise alpha has order dividing p-1 or p+1 (depending on whether the square root is in F_p or in the quadratic extension, where conjugation inverts alpha). Writing n+1=2^s*d, d odd, its order has 2-part 2^s. Thus p>=2^s-1. If (2^s-1)²>n, n is prime. This permits trace-first exact determination without base-2 power, but only when a known table direction, negative sign, even e and the order bound are present. The implementation uses an extra conservative gate n=-1 mod 1024. Example: 140509183=67*2^21-1. Arithmetic bounds are computed with unsigned double-width integers; no floating point square-root approximation is used. These sufficient conditions are related to classical power-order and Lucas order arguments. They establish exactness for special inputs, not a new general exact bound.

## 2. Ablation — neither direction can be deleted
The ordinary-power-only profile has 81 false positive occurrences on 489 archived adversarial composites, 173 on 1181 archived Carmichael composites, and 38 on the structured minus dataset. The trace-only audit has three newly constructed examples above the default 100-million divisor-support coverage: 124134067=647*191861; 181602691=1187*152993; 178076491=1607*110813. All three fail the power predicate and pass the trace predicate, and the combined engine rejects them. The search script uses small prime-pair order relationships to construct the examples; factorization establishes compositeness. No claim of novelty in the pseudoprime literature. These cases show both directions are indispensable for the current general screening semantics.

## 3. Joint norm/trace evaluation
For n=5 mod 24, x=2, e=(n+1)/2 and j=e/3 odd, let beta=1+sqrt(3), beta^j=a+b sqrt(3). Put A=a², B=b², w=A-3B=(-2)^j mod n. Since beta²/(-2)=-(2+sqrt(3)), the trace V_j= -2(A+3B)/w (w is a unit for odd n). The existing positive triple endpoint condition V_j in {2,-1} is equivalent to A=0 or A+9B=0. The existing negative signed base-2 half-power condition 2^(e-1)=-1 is equivalent to w³=2. Both can therefore be evaluated from the same quadratic power. For x=3, n=5 mod 8 and no selected trace rhythm, beta=2+sqrt(2), beta^e=a+b sqrt(2), w=A-2B=2^e; beta²/2=3+2sqrt(2). The signed power condition is w=-2 and the negative trace condition is A=0, equivalently A=0 and B=1. These identities hold over any eligible odd modulus, not only primes, because the norm is a unit. The square (a+b sqrt(d))² uses two modular products: ab and (a+b)(a+d*b), with the real part obtained by subtracting (d+1)ab, imaginary part 2ab. Multiplication by beta uses additions and doublings. The optional joint path retains the existing SC27 fallback outside those positions. It does not remove a screening predicate.

The joint profile used 26,680 fused evaluations on the random million and 53,248 on the odd million; on the prime-only subset 4,712 of 23,128 inputs used the joint evaluator. It is slower in complete random and prime-only workloads: it performs costly quadratic arithmetic even on composites that the normal power-first path cheaply rejects. Do not enable it by default. Arithmetic fusion is mathematically valid but not a general speed win.

## 4. Benchmarks
`make -C native`; `PYTHONPATH=. python tools/benchmark_sc28.py`; `PYTHONPATH=. python tools/benchmark_sc28_joint.py`; `python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`. Five alternating rounds, identical raw native buffers and seed 280071. SC27 direct is the matched control. Known labels established before timing, and distinct SC-passed inputs independently checked after timing using bounded exact validation. Audit false positives are retained, not hidden. The primary benchmark resumed after its first dataset; the separate joint benchmark repeats the same seed and datasets, not a new independent accuracy sample. Native query includes output allocation but excludes packing, constructor and verification. Different timing runs are not mixed when computing ratios.

Primary benchmark (milliseconds):

| Dataset | Inputs | SC27 direct | SC28 order | GMP | Exact MR | Prime-pass occurrences | New exact occurrences |
|---|---:|---:|---:|---:|---:|---:|---:|
| Random u64 | 1000000 | 78.698 | 78.884 | 218.513 | 139.806 | 23128 | 0 |
| Random odd u64 | 1000000 | 155.684 | 154.911 | 464.433 | 334.274 | 46069 | 0 |
| Prime-only | 23128 | 25.235 | 25.146 | 146.886 | 78.253 | 23128 | 0 |
| Structured minus | 33000 | 5.054 | 4.902 | 10.023 | 8.272 | 1401 | 1099 |
| Structured plus | 33000 | 5.346 | 4.820 | 31.990 | 28.397 | 1490 | 1198 |
| Mixed | 10000 | 2.636 | 2.520 | 9.441 | 7.255 | 2560 | 0 |
| Adversarial | 489 | 0.230 | 0.233 | 0.726 | 0.244 | 0 | 0 |
| Carmichael | 1181 | 0.687 | 0.684 | 1.852 | 0.668 | 0 | 0 |
| Trace-only counterexamples | 3 | 0.003 | 0.003 | 0.003 | 0.003 | 0 | 0 |

Joint repeat (milliseconds):

| Dataset | SC27 direct | SC28 order | SC28 joint | SC28 joint+order |
|---|---:|---:|---:|---:|
| Random u64 | 82.129 | 82.672 | 111.435 | 112.783 |
| Random odd u64 | 154.976 | 156.526 | 231.520 | 225.224 |
| Prime-only | 28.015 | 27.275 | 29.115 | 36.054 |
| Structured minus | 5.177 | 5.096 | 5.109 | 5.006 |
| Structured plus | 5.543 | 4.339 | 5.331 | 4.570 |

Each complete SC profile has zero observed false positives and false negatives over 2,100,801 input occurrences, including 97,776 prime occurrences and overlapping samples. Structured inputs include repeats, so 2,297 new exact classifications are occurrences, not necessarily distinct primes. The exact shortcut has a small workload-specific runtime gain, not a reliable general acceleration. The audit-only paths are unsafe classifiers, with 292 and 3 false positive occurrences respectively. Beyond B² and the explicitly proved order-bound cases, passes remain candidates. 316 integrated tests and 45 documentation arithmetic checks passed. No live GitHub commit or historical evidence-gate promotion. The arbitrary-precision route is unchanged.

## Evidence
[Primary benchmark](benchmark.json) · [Joint benchmark](joint_benchmark.json) · [Validation](validation.json). Implementation `native/derived/sc28_mula.inc`, `src/siddhanta_cakra/mula.py`, tests `tests/test_sc28_mula.py`; reproducible counterexample search `tools/find_sc28_trace_counterexamples.py`.
