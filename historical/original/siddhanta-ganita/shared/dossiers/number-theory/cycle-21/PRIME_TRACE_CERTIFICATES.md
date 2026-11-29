# Cycle 21 — Norm-one trace certificates and equal-budget comparison

**Standing:** Siddhanta Modern / derived experimental proof engineering. भावना and गुण–वर्ग are the earlier source-led arithmetic context, not an assertion that the original Sanskrit texts state the modern order-certificate theorem. The earlier source rules and the historical Līlāvatī ledger are unchanged. This cycle targets exact primality, not factorization of N. Factor preparation of N−1 and N+1 is only a means to obtain proof evidence. The published bounded Miller–Rabin profile remains the ordinary fast classifier within its proven domain.

[Previous dual certificate proof](../../../../research/PRIME_DUAL_CERTIFICATES.md) · [Python implementation](../../../../src/prime_trace_certificates.py) · [C/GMP source](../../../../native/modern/dual_trace_gmp.c) · [Tests](../../../../tests/test_prime_trace_certificates.py) · [Reproducible benchmark](../../../../tools/benchmark_prime_trace.py) · [Raw records and certificates](../../../../data/prime_trace_certificates_benchmark.json).

## 1. Mathematical simplification

Work in the quadratic algebra `(Z/NZ)[T]/(T²−D)`, with N odd and gcd(D,N)=1. A norm-one pair `(x,y)` obeys `x²−D y²=1 mod N`. Write `alpha=x+yT`; its inverse is `x−yT`. The previous Cycle 20 implementation raises alpha to powers, carrying both coordinates at each multiplication. Instead, let

```
t = 2x mod N
V_k = alpha^k + alpha^(−k) = 2 times the first coordinate of alpha^k
V_0 = 2 mod N
V_1 = t
V_(k+1) = t V_k − V_(k−1) mod N
```

The conjugate terms cancel in the sum. Multiplying `V_i V_j` gives `V_(i+j)+V_(i−j)`, with `V_(−k)=V_k`. Thus:

```
V_(2k)   = V_k² − 2
V_(2k+1) = V_k V_(k+1) − t
V_(2k+2) = V_(k+1)² − 2
```

Reduce every expression modulo N. Read exponent bits from most significant to least significant: maintain `(V_k,V_(k+1))`; select the even or odd successor. Two modular products per bit suffice. This is the familiar Lucas/Chebyshev trace doubling relation, obtained here from the norm-one composition identity. No historical priority or mathematical novelty claim. The quadratic pair implementation remains available. Both algorithms are logarithmic in the exponent in number of ring-operation steps, and GMP accelerates the multiplications.

### Proof of the trace witness condition

Let p be any prime divisor of N. Then p is odd and D is nonzero in the field of residues modulo p. For a norm-one pair `(a,b)` representing any power of alpha, `V_k=2 mod p` implies `a=1 mod p`. The norm equation gives `D b²=0 mod p`, so `b=0 mod p`. Conversely `(a,b)=(1,0)` implies trace 2. Therefore the following two trace checks are sufficient for the same order argument modulo every p:

```
V_(N+1) = 2 mod N
gcd(V_((N+1)/q) − 2, N) = 1
```

Here q must be a verified prime and its multiplicity in the selected factor product must divide N+1; the certificate still verifies that independently. The first condition gives alpha^(N+1)=1 **modulo each prime p dividing N**, not necessarily as a pair modulo N. The second condition ensures the shorter exponent does not give the identity for any such p. Consequently the order modulo p contains the full q-adic exponent of N+1. If D is a square mod p the norm-one group has order p−1, otherwise p+1. Combining all verified q with the same D gives `p ≡ ±1 mod Fplus`. The existing verified `Fminus` conditions give `p≡1 mod Fminus`. Excluding both CRT classes through floor sqrt(N) proves prime. A trace witness alone is not a primality proof. For generated certificates we additionally run the original full-pair verifier (all proof nodes and residue classes) before return. The trace verifier uses original recursive certificates for large child factors.

No division by a possibly nonunit quantity is used in the trace recurrence. The witness construction uses an inverse only after checking its denominator is coprime to N. Composite moduli, negative trace representatives and exponent zero are included in tests. Proof failure is inconclusive, never automatically composite or prime.

## 2. Preparation: fairer comparison of single-sided and two-sided proofs

Cycle 20 had unequal rho preparation budgets between single-sided and dual proofs. This cycle gives **all four controls at most 300,000 rho polynomial evaluations total per candidate**, including all recursive child preparation. Floyd uses three evaluations per iteration. Brent batches the differences into a modular product and takes a gcd per batch of at most 64; an all-zero/nonunit batch is localized by individual gcd checks as needed. Both use the same deterministic starting seeds and polynomial constants, separate trial bound 10,000 per node, witness search through 64, recursion depth 16, at most 64 residual divisor checks. The dual route initially reserves 150,000 evaluations for N+1; unused N−1 capacity is returned to the shared budget. When a valid single proof is already obtained, the second side is not needed. Trial divisions, witness arithmetic, and child proof verification are not included in the rho count; trial checks are separately recorded. Hence this is an equal **rho-evaluation cap**, not equal total arithmetic cost or a wall-clock limit.

## 3. Benchmark results

Same archived 18 probable-prime inputs (six at each of 40, 60 and 80 digits). Single pass per generation control, sequential rerun after the control port was built; raw times are local measurements including internal proof verification. All returned certificates rechecked against the original verifier.

| Method | Proofs | Total seconds | Rho evaluations | Rho gcd calls | Trial checks |
|---|---:|---:|---:|---:|---:|
| single_floyd | 4/18 | 3.439754 | 4,297,101 | 1,432,367 | 30,297 |
| dual_floyd | 6/18 | 3.439554 | 4,170,273 | 1,390,091 | 53,648 |
| single_brent | 4/18 | 2.293101 | 4,280,112 | 29,156 | 30,297 |
| dual_brent | 6/18 | 2.283651 | 4,138,812 | 28,616 | 53,648 |

Proof coverage by digits: both single-sided methods 4/6, 0/6, 0/6; both dual methods 5/6, 1/6, 0/6. No additional unique candidate beyond the six previously proved by Cycle 20. The benefit is that the coverage advantage survives an equal global rho-evaluation cap, and batch gcd lowers measured preparation cost. The additional trial work of the two-sided route is visible in the table.

60-digit reproof: `456593117208045589813293475767094246896386184435431819278591`. Floyd dual 219.143 ms; Brent dual 143.651 ms. The separate previously unresolved near-10^60 candidate remains inconclusive. All six 80-digit candidates remain inconclusive.

## 4. Arithmetic and complete certificate verification

Synthetic norm-one pairs and equal bit-length exponents, using moduli 2^b−1 (not asserted prime). Compare equivalent output 2 times first coordinate; native full-pair and native trace share GMP, compiler and decimal-string boundary. Each timing is the median of seven groups of 20 calls.

| Bits | Python pair µs | Python trace µs | C/GMP pair µs | C/GMP trace µs |
|---:|---:|---:|---:|---:|
| 64 | 34.851 | 20.015 | 13.376 | 9.837 |
| 128 | 104.432 | 50.172 | 30.537 | 17.047 |
| 256 | 428.396 | 210.188 | 95.853 | 52.019 |
| 512 | 2408.252 | 1215.520 | 383.039 | 207.305 |
| 1024 | 13280.862 | 7079.645 | 2056.167 | 1105.658 |

The native pair control is a straightforward port of the original pair algorithm, not a claim of fastest possible Lucas arithmetic. Trace-only operation timings do not represent complete proof times.

All six archived Cycle 20 certificates verified in each of three paths, including every child and final residue exclusion. Median of seven groups of ten verification calls, no generation included. GMP accelerates only the plus-witness checks; minus witnesses and children remain Python.

| Input (prefix) | Digits | Original pair ms | Python trace ms | GMP trace ms |
|---|---:|---:|---:|---:|
| 356470905776… | 40 | 1.3326 | 0.9396 | 0.6559 |
| 688067611185… | 40 | 1.2526 | 0.9604 | 0.8439 |
| 802819841866… | 40 | 2.7597 | 1.6571 | 1.0727 |
| 634523319197… | 40 | 1.3767 | 0.9706 | 0.7281 |
| 875674483395… | 40 | 2.1407 | 1.2753 | 0.8873 |
| 456593117208… | 60 | 1.7040 | 1.2609 | 0.9961 |

## 5. Validation and scope

203/203 integrated unit tests with optional GMP backend built; 45/45 documentation arithmetic checks. Seven new test methods: 18,240 trace recurrence comparisons; norm-one pair checks including composite moduli; 120 GMP trace comparisons and 120 native full-pair comparisons; archived certificates and malformed proof checks; bounded rho counters; small certificate generation and composite guards. In the 4,999 odd-number scan from 3 through 9,999, all 1,228 odd primes certified; zero false certificates or unresolved primes. Candidate screening below the deterministic bound uses existing exact MR; this is proof-generation validation, not a competitive small-integer classifier benchmark.

## 6. Reproduce

```sh
make -C native
python -m unittest discover -s tests -v
python tools/check_documentation_examples.py
python -m tools.benchmark_prime_trace
```

No compiled binary bundled. `NativeTraceBackend` explicitly loads the optional compiled library. Pure Python trace verification remains available. This remains a research prototype with bounded preparation, not a hardened proof engine. GMP is an external arithmetic library; Lucas traces, Brent rho and the order proof are established modern mathematics. APR-CL/ECPP were not executed: no GP executable or PARI library is present in the environment. No claim of superiority to them. No new prime-discovery theorem or historical attribution. No live GitHub commit.
