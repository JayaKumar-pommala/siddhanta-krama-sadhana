# Cycle 22 — Restricted CM elliptic-curve certificates

**Profile: Siddhanta Modern.** Earlier research in भावना, वर्गप्रकृति, गुण–वर्ग, शेष and अपवर्तन motivates comparing exact arithmetic relations. Elliptic curve groups, complex multiplication (CM), Hasse's theorem and the primality certificate are established modern theory, not Sanskrit source rules. No earlier implementation or Sanskrit research gate is replaced. This is a limited research implementation, not complete ECPP, fastECPP, APR-CL or PARI/GP.

[Source implementation](../../../../src/prime_elliptic_certificates.py) · [Tests](../../../../tests/test_prime_elliptic_certificates.py) · [Benchmark and independent audit](../../../../tools/benchmark_prime_elliptic.py) · [Raw certificates](../../../../data/prime_elliptic_certificates_benchmark.json) · [Previous trace certificates](../../../../research/PRIME_TRACE_CERTIFICATES.md).

## 1. Exact theorem and verifier

Use a short Weierstrass curve `E: y²=x³+Ax+B (mod N)`, `N≥5`, coprime to 6, with `gcd(4A³+27B²,N)=1`. A finite affine point P has canonical coordinates modulo N and satisfies the equation. Find a certified prime q<N satisfying

`q > (N^(1/4)+1)²`, and `qP=O`.

The implementation uses the conservative exact integer bound `q>(ceil(N^(1/4))+1)²` (two integer square roots and a fourth-power comparison). For every prime divisor p of N, nonsingularity survives reduction. Every affine addition/doubling accepted by the verifier has a unit denominator modulo N or is an exact identity/inverse branch; hence each operation commutes with reduction modulo every p. P stays finite at every p. Its order mod p divides q, and since q is prime and P is nonidentity its order equals q. If N were composite, some prime divisor p<=sqrt(N) would exist. Hasse gives `q <= #E(F_p) <= (sqrt(p)+1)² <= (N^(1/4)+1)²`, a contradiction. The certificate proves N prime. Nonunit denominators reject the proof; the verifier never treats a composite ring as a field without checking inverses.

The certificate stores `(N,A,B,x,y,q,child)`, not a purported full curve order. q is checked with the published deterministic Miller–Rabin leaf bound or a recursively verified elliptic certificate, always with strictly smaller q. The verifier does not depend on the CM discriminant, the curve-order search or the unverified cofactor. No unsupported probable prime becomes a leaf. Search failure means inconclusive, not composite. An independent serialized verifier uses right-to-left scalar multiplication, whereas the production verifier uses left-to-right multiplication. Both use the same published exact leaf theorem.

For example N=101, A=1, B=3, P=(4,24), q=29. The curve equation holds (both sides reduce to 71 modulo 101), gcd(4+243,101)=1, the conservative Hasse bound is 25, and [29]P is infinity. Since 29 is certified prime, 101 is prime. This is a modern proof example.

## 2. Obtaining candidate orders without factoring N±1

For presumed prime N, try the nine fundamental imaginary quadratic discriminants of class number one:

| D | j |
|---:|---:|
| -3 | 0 |
| -4 | 1728 |
| -7 | -3375 |
| -8 | 8000 |
| -11 | -32768 |
| -19 | -884736 |
| -43 | -884736000 |
| -67 | -147197952000 |
| -163 | -262537412640768000 |

Compute a checked modular square root of -d (d=|D| except for the even cases d=|D|/4), and use Euclidean remainder reduction (Cornacchia) to obtain `4N=t²+|D|v²` for odd D. For D=-4 or -8 solve `N=a²+(|D|/4)b²` and set t=2a. The generic order candidates are `N+1±t`; D=-4 and -3 have extra unit twists, included in the code. The -3 trace candidates also use `(t±3v)/2`, with both signs; -4 uses ±2b. Every norm equation is explicitly checked. Roots use bounded Tonelli–Shanks and are squared to verify the result; this is a search aid, not proof.

For each candidate m strip small prime factors by trial division. If the remaining q passes a strong screening test and `bound<q<N`, try an appropriate curve/twist and point. For j other than 0 and 1728 use `k=j/(1728−j)`, `A=3k`, `B=2k`, with an invertible denominator; try a quadratic twist. For the special j values try small coefficients in the appropriate curve family. Compute `Q=[m/q]P`; if finite and `[q]Q=O`, recursively prove q. Only then output an exact certificate for N. No Pollard rho is used in this new curve-order search; the prepared sieve supplies small trial factors, not a full factor list of N±1. There may be no suitable curve or factor within these limited choices, even for a prime.

## 3. Actual benchmark (same 18 archived candidates)

| Size | Cycle 21 rerun | CM limit 10,000 | CM staged 10k/100k/1m |
|---|---:|---:|---:|
| 40 digits | 5/6 | 6/6 | 6/6 |
| 60 digits | 1/6 | 4/6 | 5/6 |
| 80 digits | 0/6 | 3/6 | 6/6 |
| Total | 6/18 | 13/18 | 17/18 |

Single measured pass per input and method on this environment. Cycle 21 receives its existing 300,000 rho-evaluation cap and trial limit 10,000. CM attempts use 48 nodes at trial limit 10k; failures are retried at 100k with 96 nodes, then 1m with 96 nodes for the final unresolved input. Max depth 40 and point-x candidates 12 per curve. The measured total including retries is 6.809 s versus 2.577 s for Cycle 21. These are different budgets and different proof coverages, not an equal-work performance victory. All 17 serialized successes passed the separate arithmetic audit. Raw JSON preserves counters, actual timings, all inputs and certificate chains.

Example newly proved 80-digit integer:
`75855720611594487212182916235652713386436214745583852883877392008445094917504433`.
Eight elliptic certificate steps, generation about 0.312 s and independent verification about 0.030 s. See exact serialized points and leaf in JSON. The remaining unresolved 60-digit integer is `375920815963646766688545743317304966394859163370872237413319`; the restricted search found no acceptable order even at 1m trial limit. No compositeness conclusion.

## 4. Validation and limitations

7 new test methods include direct point counting for small prime curves against candidate orders; modular-square-root checks, exact integer bounds, nonunit denominators, malformed proofs, an adversarial enumeration of more than 5,000 small composite point/order records, and a large recursive proof. 210/210 repository tests pass with the optional C/GMP backend compiled, and 45 documentation arithmetic checks pass. Existing source files and ledger preserved. This implementation is Python, affine (not optimized projective coordinates), limited to nine fundamental discriminants, bounded and not a full ECPP implementation. No native ECPP/APR-CL executable was benchmarked. It does not replace fast bounded MR for small numbers or sieves for ranges. Next: extend CM discriminants and class-polynomial support, improve order selection and compare exact certificates against a real ECPP engine if available.

## 5. Modern mathematical sources (separate from Sanskrit authority)

- [FLINT primality proving: APRCL and ECPP](https://flintlib.org/doc/algorithms/number-theory/primality-proving.html): Hasse-based certificate, CM norm/order search, recursive chains, fastECPP context.
- [FLINT certificate proving documentation](https://flintlib.org/doc/ecpp/prove.html): order and point conditions, practical chain construction. Published performance is not used as our measured result.
- [SageMath CM reference](https://doc-gitlab.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/cm.html): rational class-number-one j values. This cycle uses only the nine fundamental discriminants, not all thirteen class-number-one orders.
- [Waldschmidt, Complex multiplication](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ComplexMultiplicationEC.pdf): integer j table (bibliographic corroboration). No full PDF collation claimed.
