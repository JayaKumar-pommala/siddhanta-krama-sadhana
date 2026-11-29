# Cycle 23 — Expanded CM primality proofs and C/GMP elliptic arithmetic

**Siddhanta Modern**, not Sanskrit-derived mathematics. Cycle 22's exact affine proof verifier and older implementations remain unchanged. This is a restricted ECPP-style search expansion, not a full production fastECPP engine.

## Mathematical changes

For candidate n, search representations `4n=t²+|D|v²` (or the equivalent `n=a²+|D|b²/4` for D divisible by four). Candidate orders are `n+1±t` with the existing special twists for D=-3,-4. The search now includes all 13 class-number-one and 29 class-number-two discriminants. For the latter, solve `j²+aj+b=0 mod n` by a checked modular square-root search, then construct curves and twists. These are candidate constructions under the prime assumption; a claimed order is never trusted by the verifier. The search strips small prime factors of each proposed order and looks for a recursively proved prime q exceeding the conservative Hasse threshold `(ceil(n^(1/4))+1)²`. If a node has no probable-prime residual candidate, optionally split remaining composite cofactors using bounded Brent-rho (global budget, per-order cap). Generation can fail; failure implies neither prime nor composite.

The accepted certificate still stores an affine point P, curve coefficients A,B, prime order q and a child certificate if needed. The original exact verifier checks nonsingularity, the curve equation, qP=infinity with unit denominator guards, and recursively verified q. A separate right-to-left affine implementation audits serialized certificates. Any prime divisor p<=sqrt(n) would then have a nonsingular curve with at least q points, contrary to Hasse. Thus acceptance proves primality. Projective search may have exceptional branches on composite moduli; **its return value is never treated as a certificate or proof**.

## C/GMP implementation

`native/modern/elliptic_projective_gmp.c` includes Jacobian doubling and mixed addition, plus an affine control using the same GMP library. Represent affine (x,y) by (X:Y:Z) with `x=X/Z²`, `y=Y/Z³`. For doubling set `S=4XY²`, `M=3X²+AZ⁴`, `X'=M²−2S`, `Y'=M(S−X')−8Y⁴`, `Z'=2YZ`. For addition of an affine point (u,v), set `H=uZ²−X`, `r=vZ³−Y`, `X'=r²−H³−2XH²`, `Y'=r(XH²−X')−YH³`, `Z'=ZH`. Handle zero and infinity branches separately. Only the final finite-point normalization requires inversion; the affine control inverts each ordinary addition/doubling denominator. This reduces inversions, not necessarily total arithmetic cost for all field sizes.

[New Python module](../src/prime_expanded_elliptic.py) · [C source](../native/modern/elliptic_projective_gmp.c) · [Tests](../tests/test_prime_expanded_elliptic.py) · [Benchmark](../tools/benchmark_prime_expanded_elliptic.py).

## Class polynomial provenance and audit

Reference tables: Bilu, Luca and Pizarro-Madariaga, *Rational Products of Singular Moduli*, arXiv:1410.1806v2, Tables 1–2, https://arxiv.org/abs/1410.1806 ; comparison https://numberdb.org/Hilbert_class_polynomials ; formula reference https://www.hyperelliptic.org/EFD/g1p/auto-shortw.html . The accessible machine-extracted table contained ten apparent coefficient inconsistencies, discovered when finite-field point counts disagreed with proposed orders. A PDF screenshot was attempted but returned HTTP 403, so no claim about the original printed table is made. Recomputed all 42 polynomials by enumerating primitive reduced forms, calculating singular moduli using the modular q-series `j=E4³/Δ` and rounding at 90 and 120 decimal digits; both reconstructions agreed. Ten extracted records changed as listed below. This numerical audit is independent corroboration, not a rigorous class-polynomial computation proof. Exact finite-field enumeration for small primes was subsequently successful. All constants remain candidate-search data only; the certificate proof is independent of them.

| D | Extracted a,b | Adopted a,b |
|---:|---|---|
| -72 | -3776747680000, 232381513792000000 | -377674768000, 232381513792000000 |
| -88 | 6294842640000, 157981355786880000 | -6294842640000, 15798135578688000000 |
| -112 | 274917323970000, 1337635747140890625 | -274917323970000, 1337635747140890625 |
| -115 | -427864611225600, 130231327260672000 | 427864611225600, 130231327260672000 |
| -147 | 34848505552896000, 1135680038948048000000 | 34848505552896000, 11356800389480448000000 |
| -148 | -39660183801072000, -789824251593646790400000 | -39660183801072000, -7898242515936467904000000 |
| -187 | 454533638178816000, -3845689020776448000000 | 4545336381788160000, -3845689020776448000000 |
| -232 | -604729957849891344000, 148710701071315713415120000000 | -604729957849891344000, 14871070713157137145512000000000 |
| -235 | 823177419449425920000, 1194662117046272340787200000 | 823177419449425920000, 11946621170462723407872000 |
| -267 | 1968309185407948800000, 531429662672621376897024000000 | 19683091854079488000000, 531429662672621376897024000000 |

Reproduce optional numerical audit: `PYTHONPATH=. python tools/audit_cm23_coefficients.py` (mpmath needed only for this audit, not core proof generation).

## Actual performance

All 18 archived candidates were tested using three configurations. Same nine-discriminant controls used identical trial limit 100,000, node limit 128, depth 40, point limit 12, no rho. Expanded search uses 42 discriminants and up to 1,000,000 additional rho evaluations, max 100,000 per residual order. Single observed pass per candidate/configuration; total includes failures and excludes separate independent audit. Not equal budgets between expanded search and controls. Medians of successful proofs only:

| Digits | Python affine 9 (ms) | GMP projective 9 (ms) | Expanded 42 (ms) | Expanded proved |
|---:|---:|---:|---:|---:|
| 40 | 58.385 | 55.750 | 119.573 | 6/6 |
| 60 | 208.130 | 154.980 | 306.661 | 6/6 |
| 80 | 495.088 | 305.361 | 478.794 | 6/6 |

Totals: affine 9 = 5.044s (17/18), projective 9 = 3.051s (17/18), expanded 42 = 5.369s (18/18). Expanded search costs more than the restricted projective control, but resolves one additional case. All 18 expanded certificates independently verified. The previously unresolved 60-digit n=375920815963646766688545743317304966394859163370872237413319 is proved in 485.553ms; independent audit 7.195ms, 593486 rho evaluations. This resolves the archived sample, not arbitrary general-size prime proof coverage.

Same scalar and point comparisons, median 31 calls each including normalization and FFI:

| Digits | Python affine (ms) | GMP affine (ms) | GMP projective (ms) | Same-GMP improvement |
|---:|---:|---:|---:|---:|
| 40 | 0.937384 | 0.186853 | 0.157685 | 1.185x |
| 60 | 3.007761 | 0.487784 | 0.308613 | 1.581x |
| 80 | 6.015164 | 0.952517 | 0.588119 | 1.620x |

The native improvement includes both C/GMP and coordinate changes; the same-GMP control isolates the latter. Only scalar arithmetic is timed in this table, not full primality proof.

## Larger-number experiment

101-digit shared external example `10^100+267` was initially inconclusive at trial 10k/24 nodes; retry 100k/128 nodes gave a proof in 1.032s, independent audit 55.939ms. First attempt 76.853ms (combined 1.109s). Previously measured Cycle 22 same input 1.867s (historical different run). Published FLINT ECPP 17ms and APR-CL 29ms from https://flintlib.org/doc/ecpp/prove.html are external machine measurements, not a controlled benchmark. PARI/GP and FLINT are still unavailable locally. 200- and 500-digit screened candidates were inconclusive at 10k trial bound, 24 nodes, no rho (2.381s and 7.027s). 1,000-digit command exceeded 15-second combined candidate selection/proof cap; no complete observation, no proof or composite conclusion. The new search is not a universal prover. Full production ECPP and APR-CL remain unimplemented.

## Reproduce

`make -C native clean all`; `python -m unittest discover -s tests -q` (215 methods passed with native library built); `python tools/check_documentation_examples.py` (45 passed). For a fresh benchmark remove or move the output JSON first, then `PYTHONPATH=. python tools/benchmark_prime_expanded_elliptic.py sample`, followed by modes `101`, `200`, `101-retry`, `500`. The 1000 command was run under `timeout 15s` and interrupted. The original run's scalar comparison was extended with the GMP affine control after the sample search; the current script includes all three. JSON: [complete sample and certificates](../data/prime_expanded_elliptic_benchmark.json). No live GitHub commit. Historical ledger and earlier source modules preserved. Optional compiled binary is rebuilt from source.
