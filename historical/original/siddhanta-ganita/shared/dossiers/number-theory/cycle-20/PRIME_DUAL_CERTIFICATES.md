# Cycle 20 — Two-sided order certificates

## Motivation and provenance

Cycle 19 showed that compiled arithmetic cannot close the mathematical gap between divisor coverage and deterministic Miller–Rabin. Bounded MR remains the preferred exact classifier inside its published range. Beyond that range, Cycle 17 could certify four of 18 archived probable-prime candidates. This cycle tests **proof coverage**, not factor recovery or new historical claims.

The algebraic multiplication of pairs is related to the previously investigated भावना and वर्गप्रकृति identities. गुण–वर्ग and शेष motivate repeated modular composition. The primality criterion is a **modern/derived research profile**, not a theorem attributed to a Sanskrit text. The n−1 and n+1 order constraints and their combination are well-established in modern mathematics (Pocklington, Morrison, Brillhart–Lehmer–Selfridge); no historical priority or novelty claim. References: [FLINT primality-proving documentation](https://flintlib.org/doc/algorithms/number-theory/primality-proving.html); Brillhart, Lehmer & Selfridge, *New primality criteria and factorizations of 2^m ± 1*, Mathematics of Computation 29 (1975), 620–647. The simple CRT exclusion used here is not a full implementation of the BLS or Lenstra algorithms, APR-CL or ECPP. Existing historical evidence: [Sanskrit square and cyclic equations](../../../../research/CHAKRAVALA.md), [Cycle 17 modern proofs](../../../../research/PRIME_PROOFS.md), [Cycle 19 same-machine GMP comparison](../../../../research/PRIME_NATIVE_GMP_COMPARISON.md).

## Exact mathematical contract

For odd N > 2 choose one D with gcd(2D,N)=1. Represent x+y√D by (x,y); multiply by (u,v) to obtain (xu+D yv, xv+yu), all coefficients reduced modulo N. Norm is x²−D y². Composition preserves norm multiplicatively. Binary repeated multiplication and squaring evaluates powers without irrational arithmetic. Jacobi(D,N)=−1 is a generator's heuristic for D selection only; the verifier needs the nondegeneracy condition and the explicit norm/order checks.

Let F− divide N−1 and F+ divide N+1, with every prime factor q of both quantities independently certified. Prime powers may be partial, but their product must divide the respective neighbour. For each distinct q in F−, require a^(N−1)=1 mod N and gcd(a^((N−1)/q)−1,N)=1. For each q in F+, choose a norm-one pair g, require g^(N+1)=(1,0) mod N; with (u,v)=g^((N+1)/q), require gcd(u−1,v,N)=1. Witnesses may differ for q, but D must remain the same across the plus-side witnesses. Above-bound q needs a verified recursive n−1 certificate; a probable-prime label alone never suffices.

Proof: for every prime divisor p of N the first group of conditions forces F− | p−1. Reduce the quadratic algebra modulo p. Because p is odd and p does not divide D, it is either a product of two copies of F_p (D is a square modulo p) or F_(p²) (D is nonsquare). In the split case the norm-one group has order p−1: pairs correspond to (a,a^−1). In the nonsplit case the norm is raising to p+1, so the norm-one group has order p+1. The full power and exclusion of the power divided by q ensure the order of each witness contains the required q-adic power of N+1. Hence F+ divides p−1 or p+1, with the same choice of sign for every q since D is fixed. Thus p ≡ 1 (mod F−) and p ≡ ±1 (mod F+). CRT gives at most two residue classes modulo M=lcm(F−,F+). A composite has at least one prime divisor p ≤ floor(sqrt(N)). Enumerate the integers ≥2 in these classes up to this bound (including the endpoint); if none divides N, N is prime. An exhausted candidate budget is inconclusive, not composite. The verifier separately checks every condition and never calls a probable-prime predicate on N. The bounded MR theorem is used for small proof factors, as in Cycle 17.

## Small example: 1009

Take F−=16 | 1008 and F+=10 | 1010. Neither exceeds sqrt(1009). Choose D=11. On the minus side q=2,e=4,a=11. Plus witnesses: q=2,e=1,g=(214,319); q=5,e=1,g=(806,807). The exact order tests are reproduced by `test_combination`. Combining the classes gives p ≡ 1 or 49 modulo 80. Neither residue has an integer representative from 2 through 31. The proof needs zero trial divisions after witness verification. Neither side by itself provides zero-check exclusion with these partial factors.

## 60-digit case previously unresolved in archived sample

N = 456593117208045589813293475767094246896386184435431819278591.

- F− = 173465245112014290
- F+ = 1598466785536
- M = 138639216378207909195198654720
- residues = 1 and 37973190442421346609113280511
- floor(sqrt(N)) = 675716743323743303122861756179

Exactly nine integers are left in the two classes below that bound, and none divides N. All factor and order witnesses are retained in the JSON certificate, so this is a mathematical proof, not a probable-prime assertion. Measured generation 0.503309 s, verification 1.775 ms on this machine, single pass. Cycle 17's fresh n−1 attempt took 0.251475 s and returned inconclusive. The two-sided approach has a larger budget, so this does not isolate the benefit of the mathematical formula from the extra factor preparation. The example does demonstrate that the joint class exclusion succeeds with the particular partial factors shown above.

## Results and reproducibility

| Sample decimal digits | Inputs | Cycle 17 proved | Cycle 20 proved |
|---:|---:|---:|---:|
| 40 | 6 | 4 | 5 |
| 60 | 6 | 0 | 1 |
| 80 | 6 | 0 | 0 |
| Total | 18 | 4 | 6 |

Cycle 20's extra 40-digit proof uses a fully factored N+1; the extra 60-digit proof combines both sides. The sample was originally selected as probable primes, not a random or comprehensive population. Both profiles use trial limit 10000. Cycle 17 uses a shared 100000-step rho budget; the new profile uses 100000 **per side** and separately bounded 20000 steps per child proof call, maximum 64 remaining residue candidates by default. Single timings include preparation and generation, verification separately. No fair matched-total-budget speedup is claimed. The separate unresolved near-10^60 input from Cycle 16 was also reattempted; see JSON. The small scan covered every odd integer 3..9999: 1228 primes certified, zero inconclusive prime cases, zero false prime certificates (sieve comparison). Prime 2 is outside the odd certificate domain. The generator first uses exact bounded MR on these small inputs; that scan is not an independent new classifier speed benchmark. The verifier does not depend on the generator's screen. Tests include pair multiplication/power, norm identity, brute CRT classes, malformed proof rejection, and the partial 1009 example.

Run `python -m tools.benchmark_prime_dual` and `python -m unittest discover -s tests`. [Implementation](../../../../src/prime_dual_certificates.py) · [Tests](../../../../tests/test_prime_dual_certificates.py) · [Benchmark and certificates](../../../../data/prime_dual_certificates_benchmark.json). The JSON is serialized dataclasses, with Python integer values preserved; consumers must parse integers without rounding. To rehydrate a certificate in Python use recursive conversion of `child` dictionaries to `RecursiveCertificate` and rows to tuples before verification. Current verifier accepts typed dataclasses, not raw JSON.

## Operational choice

Keep the existing deterministic bounded C/GMP MR as the default where applicable, and use this optional dual proof as an additional route for previously inconclusive candidates. Do not replace the existing classifier or historical Sanskrit ledger. Cycle 20 is Python only; no new compiled dual implementation, full APR-CL/ECPP or new same-machine MR benchmark. Exactness does not imply universal proof coverage within these finite budgets. All 80-digit sample cases remain unresolved. No live GitHub commit.
