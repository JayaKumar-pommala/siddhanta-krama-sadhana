# Cycle 18 — Modern prime algorithm comparison

## Scope and result contract

Baseline: actual Cycle 17 `src/prime_classification.py`, `src/prime_proofs.py`, `data/prime_classification_benchmark.json` and `data/prime_proofs_benchmark.json`. This is a benchmark supplement, not a replacement repository or a new historical Sanskrit theorem. No source modules, ledger statuses or GitHub permissions changed. Primary objective is exact prime classification, not factor recovery. Screening (probable prime), proof generation and certificate verification are separate tasks. A failed valid compositeness screen is conclusive; a pass above a certified bound is not proof. No attempt to enumerate all published algorithm variants; major practical and theoretical families considered.

## Environment and repeatability

Python 3.13.5, SymPy 1.14.0, GMP 6.3.0, NumPy and GCC on x86-64 Linux. The `benchmark.py` script uses `ctypes` to invoke native GMP and checks its integer return value; `benchmark_exact.py` compiles `exact_gmp.c` with `gcc -O3 -shared -fPIC ... -lgmp`. The new comparison-only C function uses precisely the Cycle 16–17 deterministic witness schedule and exclusive bound, including integer conversion and allocation. Run `python benchmark.py /path/to/siddhanta-ganita`, then `python benchmark_exact.py /path/to/siddhanta-ganita` and `python benchmark_sieves.py /path/to/siddhanta-ganita`. Requires Python with SymPy and NumPy, GMP library/headers and GCC on a 64-bit Linux platform (C unsigned long must support the small threshold constants). The existing repository is required, not embedded in this supplement. No binary is distributed. Timing includes Python call overhead and decimal conversion for GMP. Seeded MR and Solovay–Strassen are reproducible experimental screens, not a cryptographic random-number generator or proof. Standalone measurements: medians of 5 batches; sieve counts: medians of 3 runs. Range validation loops include comparison overhead. Tests of certified primes are a small fixed set, not a universal performance ranking.

## Same-input standalone measurements (microseconds)

| Digits | Cycle17 exact | GMP exact | SymPy isprime | Strong BPSW | GMP reps=25 | MR16 seeded | SS8 seeded | Fermat base2 | Existing cert verify |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 12 | 27.11 | 3.06 | 16.69 | 25.18 | 5.05 | 70.20 | 56.50 | 3.35 | — |
| 18 | 42.02 | 4.08 | 43.28 | 38.47 | 7.52 | 109.33 | 91.28 | 5.72 | — |
| 20 | 86.09 | 9.88 | 87.28 | 42.96 | 10.57 | 140.64 | 113.26 | 6.34 | — |
| 24 | 108.50 | 11.98 | 111.91 | 35.43 | 9.46 | 161.33 | 138.25 | 7.30 | — |
| 30 | — | — | 76.88 | 76.52 | 14.46 | 245.38 | 188.72 | 11.71 | 173.48 |
| 40 | — | — | 79.28 | 78.80 | 21.46 | 388.76 | 288.18 | 18.38 | 271.07 |
| 60 | — | — | 155.18 | 160.33 | 42.21 | 823.42 | 543.04 | 40.04 | 336.69 |
| 100 | — | — | 429.80 | 432.84 | 125.95 | 2298.70 | 1461.94 | 119.32 | 525.63 |
| 180 | — | — | 2510.72 | 2456.59 | 472.04 | 10907.48 | 6211.89 | 553.60 | 1353.95 |

The first four inputs use the published exact bounded theorem. Remaining inputs are independently checked against existing recursive certificates, including the structured 60-, 100- and 180-digit primes. Existing certificate verification time excludes proof generation and cannot be treated as a primality-testing time for an arbitrary input. GMP `mpz_probab_prime_p(n,25)` returned 2 (definite) for the 12-digit case and 1 (probable) for all other listed prime inputs. GMP exact uses published deterministic Miller–Rabin bound 3317044064679887385961981 exclusive; returns -1 outside supported range. SymPy documentation is conservative (exact below 2^64), but actual installed 1.14.0 source uses first 12/13 bases within the same stronger limits, before switching to BPSW. Strong BPSW is not an unconditional arbitrary-size proof. Do not conflate timing differences across guarantees. At 18 digits, exact GMP is about 10.3x faster than Cycle17 Python on the measured input. At 24 digits, about 9.1x faster. This is an implementation acceleration of the same theorem, not a novel mathematical criterion.

## Correctness stress tests

Every integer 2..100000 (99,999 values) was compared with the Cycle17 odd sieve. All methods except base-2 Fermat matched (78 false positives). The GMP exact bounded C implementation also matched all cases. Ten known composite challenge inputs include 341, 561, 2047 and strong pseudoprimes at multiple exact thresholds; all base-2 Fermat passes are false positives. GMP exact refuses the exclusive upper bound itself, not a prime assertion. Every other tested screen rejected all ten challenges when supported. Sample results do not prove the general correctness of probable-prime tests. The bounded MR theorem supplies exactness. For random MR with independently uniform bases the theoretical composite acceptance upper bound is 4^-k; this reproducible seeded test does not establish a random-error bound for adversarial inputs.

## Sieve comparisons (count-only, not list export)

| Method | Through 1,000,000 (ms) |
|---|---:|
| Cycle17_full | 1.255 |
| Cycle17_segmented | 2.039 |
| Euler_linear | 134.629 |
| Atkin_simple | 189.466 |
| Sundaram_sliced | 1.742 |

| Method | Through 10 million (s) | Through 100 million (s) |
|---|---:|---:|
| Cycle17_full | 0.013618 | 0.306038 |
| Cycle17_segmented | 0.031466 | 0.612561 |
| NumPy_odd | 0.005415 | 0.169513 |

Counts: 78,498; 664,579; 5,761,455 respectively. Reference implementations of Euler and Atkin are simple Python loops; their timings do not rank optimized native implementations or asymptotic algorithm families. Sundaram uses bytearray slice marking. NumPy uses a full boolean array, not a segmented low-memory scheme. Prior Cycle17 measured full-sieve peak traced allocation 83,333,551 bytes, segmented 135,914 bytes at 100 million; not remeasured here. Native primesieve wheel/segmented/bucket sieve is an important next production benchmark; it was not installed. Prime-counting algorithms such as combinatorial primecount compute π(x) without enumerating every prime; count-only versus enumeration must remain separate.

## Arbitrary-size proof comparison

Cycle17 recursive n-1 proof rerun on the same 18 previously sampled probable-prime candidates: 4/6 certified at 40 digits, 0/6 at 60, 0/6 at 80, 14 inconclusive total. SymPy and GMP probable screening passes do not close these cases. Structured 60/100/180-digit certificates are verified but do not demonstrate general-purpose proof coverage. PARI/GP APR-CL and ECPP, AKS, Pratt/Lucas full n-1 proofs, n+1/BLS methods, Frobenius screens, Proth and Pépin were not executed in this benchmark; these are documented comparisons only. PARI/GP is unavailable in the runtime. ECPP generates verifiable elliptic-curve certificates for general input primes; APR-CL is an exact cyclotomic test. AKS is unconditional polynomial-time but not the practical speed baseline. Specialized Lucas–Lehmer (Mersenne) already exists in Cycle16/17. Factorization algorithms are intentionally excluded from the primality-only benchmark. For full range enumeration use sieve, for exact bounded input use deterministic MR with native arithmetic, for beyond-bound screening use native GMP/BPSW, for rigorous proof use an exact proof engine or a verified certificate; otherwise report inconclusive.

## References

- Sorenson and Webster, *Strong pseudoprimes to twelve prime bases*, https://doi.org/10.1090/mcom/3134
- GMP primality API and result semantics: https://gmplib.org/manual/Number-Theoretic-Functions
- SymPy public docs: https://docs.sympy.org/latest/modules/ntheory.html#sympy.ntheory.primetest.isprime (installed source additionally inspected)
- PARI/GP proof algorithms: https://pari.math.u-bordeaux1.fr/faq.html
- AKS errata/metadata: https://annals.math.princeton.edu/2019/189-1/p06
- primesieve algorithm documentation: https://github.com/kimwalisch/primesieve/blob/master/doc/ALGORITHMS.md
- Raw per-input data and timings: `modern_prime_benchmark.json`.

## Decision

Retain Cycle17's exact classifications, certificates and low-memory generator. Prototype GMP-backed exact bounded MR as the optional fast standalone implementation; validate broader random and boundary inputs before production replacement. Evaluate APR-CL/ECPP for beyond-bound exact proof coverage, and primesieve for high-throughput generation. No universal speed claim, new prime law, new full repository release or live GitHub commit is implied by this benchmark supplement.
