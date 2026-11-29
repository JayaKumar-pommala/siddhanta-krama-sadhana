# SC-31 — सममितिचक्र: complementary-factor symmetry

## Scope
Direct determination; preserve SC01–30 and all earlier APIs. SC01–17 are retained certificate-research paths, not invoked during timing. SC18–30 existing exclusion, rhythm, power, trace and order-support operations are reused. This cycle does not implement a single dispatcher for all historical profiles or force all alternatives to run. Derived mathematical chart using established modular arithmetic, not authenticated historical Jyotisha primality rules. Modern references remain external controls.

## Derivation
Assume odd n and VERIFIED order supports A|n−1, B|n+1, with every prime p|n satisfying p≡1 mod A and p≡±1 mod B. Let M=lcm(A,B,2), r=n mod M. Then r²=1 mod M and r is a unit. Every proper divisor, being a product of prime divisors, belongs to {1,r}. If r≠1, every complementary pair of factors must contain one in each class. If r=1, both classes coincide.

Let a0 and b0 denote the smallest admissible integers in the respective classes exceeding the known divisor floor F. With no previous screen F=2 (odd n); after the existing SC25/SC21 exclusion F=61. Thus a0=F+1+(1−(F+1)) mod M, b0=F+1+(r−(F+1)) mod M. Any proper factorization requires a0*b0≤n. If M≥n, no proper factor in class 1 is possible. If a0*b0>n, n is prime. All comparisons use exact wide integer operations.

If the product bound does not suffice, the admissible class-1 factor interval ends at floor(n/b0), and the class-r interval at floor(n/a0). Select the smaller paired interval and exhaust it when it fits the cap; otherwise use the older floor-aware square-root chart if that fits the cap. When r=1 only the smaller-factor interval through sqrt(n) is needed. A found divisor proves composite. If the entire selected interval contains no divisor, exact prime. Otherwise candidate. The implementation prioritizes a paired interval that fits the cap; it does not guarantee globally minimal checks. A conservative cheap gate skips dense intervals.

`Symmetry` (zero checks) and `positions` (cap 4) add no witness exponentiations. `Remaining` computes prospective smooth supports solely as a gate, then verifies missing order factors via SC30 and repeats the exact exclusion. Prospective supports are never sufficient for an exact label. In the optional remaining mode there can be two scans, each individually capped at four; the standalone positions mode has a single cap of four.

## Actual example
n=5284248931980279809, x=2, power rhythm=0, trace rhythm=3, sign=−1. Verified A=8192, B=1062882; M=4353564672. floor(sqrt(n))=2298749427; a0=4353564673, b0=1378557953, a0*b0=6001641203863994369>n. SC30 observed cannot exclude b0, SC31 excludes the complementary pair. Independently verified by bounded primality check. Zero added witness exponentiations.

## Validation and modern controls
Five alternating rounds, identical native unsigned 64-bit buffers. Setup, packing and independent passed-only validation excluded. Known exact labels established before timing using the inherited seven-base MR control, supplemented by previous labels for archived adversarial sets. GMP25 and GMP24 (documented BPSW-stage reference for GMP 6.3.0), exact seven-base MR and matched GMP MR with same SC exclusion front end reused from SC30. No external classifier runs inside SC31. Structured workloads intentionally favor the selected rhythms. Counts include repeated input occurrences. The algebraic interval tests use hypothetical supports; they are not primality proofs without verified order evidence. The separate actual determination tests use the full SC engine.

## Final benchmark (milliseconds)
| Dataset | SC28 | SC30 observed | SC30 positions | SC30 remaining | SC31 symmetry | SC31 positions | SC31 remaining | GMP25 | exact MR | matched GMP MR | GMP24 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 91.231 | 82.827 | 84.448 | 82.792 | 84.466 | 81.749 | 81.674 | 223.673 | 145.271 | 135.372 | 212.752 |
| fresh_odd_u64 | 167.667 | 165.779 | 166.705 | 155.825 | 152.268 | 150.201 | 154.292 | 430.678 | 277.191 | 251.564 | 390.442 |
| prime_only | 27.449 | 26.237 | 25.744 | 30.351 | 28.649 | 27.098 | 27.883 | 171.258 | 84.953 | 80.369 | 140.589 |
| smooth_minus | 6.133 | 6.404 | 6.170 | 8.346 | 6.217 | 6.523 | 8.283 | 16.556 | 10.701 | 9.657 | 15.248 |
| smooth_plus | 6.007 | 5.762 | 5.838 | 8.724 | 6.709 | 6.197 | 9.039 | 25.078 | 16.005 | 10.712 | 21.944 |
| joint_crt_structured | 6.838 | 6.769 | 5.977 | 11.399 | 6.321 | 6.298 | 10.931 | 36.391 | 16.839 | 11.175 | 24.468 |
| mixed_64bit | 2.740 | 2.891 | 2.829 | 3.238 | 2.834 | 2.728 | 3.030 | 10.040 | 7.731 | 6.149 | 9.641 |
| adversarial | 0.274 | 0.271 | 0.242 | 0.247 | 0.240 | 0.242 | 0.231 | 0.813 | 0.264 | 0.235 | 0.750 |
| fresh_carmichael | 0.756 | 0.729 | 0.707 | 0.721 | 0.713 | 0.697 | 0.758 | 1.901 | 0.675 | 0.625 | 1.989 |
| trace_counterexamples | 0.013 | 0.004 | 0.003 | 0.003 | 0.003 | 0.003 | 0.004 | 0.003 | 0.003 | 0.003 | 0.003 |
| rhythm_262144_531441 | 4.844 | 4.658 | 4.678 | 6.653 | 4.652 | 4.694 | 5.529 | 20.419 | 15.568 | 7.774 | 19.079 |
| rhythm_531441_262144 | 4.404 | 4.985 | 4.335 | 5.155 | 4.886 | 4.680 | 5.388 | 10.886 | 8.190 | 8.272 | 9.648 |
| rhythm_262144_390625 | 4.512 | 4.067 | 4.074 | 5.788 | 4.248 | 4.736 | 5.690 | 21.815 | 15.589 | 7.446 | 17.827 |
| rhythm_262144_823543 | 3.711 | 3.458 | 3.598 | 5.027 | 3.451 | 3.395 | 5.145 | 16.556 | 12.793 | 7.128 | 14.594 |

## Exact classifications (counts)
| Dataset | Inputs | Known primes | SC28 | SC30 observed | SC30 positions | SC30 remaining | SC31 symmetry | SC31 positions | SC31 remaining |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fresh_random_u64 | 1000000 | 23064 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| fresh_odd_u64 | 1000000 | 46531 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| prime_only | 23064 | 23064 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| smooth_minus | 30000 | 1711 | 0 | 5 | 13 | 587 | 5 | 13 | 622 |
| smooth_plus | 30000 | 1714 | 0 | 1 | 2 | 634 | 1 | 2 | 759 |
| joint_crt_structured | 20000 | 1915 | 0 | 0 | 8 | 1607 | 3 | 8 | 1713 |
| mixed_64bit | 10000 | 2560 | 241 | 242 | 246 | 304 | 242 | 246 | 355 |
| adversarial | 489 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| fresh_carmichael | 1181 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| trace_counterexamples | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| rhythm_262144_531441 | 20000 | 1408 | 0 | 899 | 923 | 924 | 903 | 923 | 931 |
| rhythm_531441_262144 | 20000 | 1333 | 1 | 910 | 910 | 916 | 910 | 910 | 924 |
| rhythm_262144_390625 | 20000 | 1157 | 0 | 151 | 208 | 656 | 204 | 208 | 695 |
| rhythm_262144_823543 | 20000 | 1045 | 0 | 322 | 330 | 893 | 323 | 330 | 903 |

Total 2,194,737 occurrences, 105,502 prime passes, 105,184 distinct within-dataset passed-input checks; 0 observed errors. SC31 symmetry adds 61 exact statuses over SC30 observed with zero extra witness exponentiation. SC31 positions retains the same 2,640 exact count with 100 instead of 271 explicit divisor checks. SC31 remaining adds 381 exact statuses, with 32,370 versus 32,562 extra witness calls (unequal exact workloads). Random samples show no symmetry-only exact upgrades. Timings vary across rounds; no general speed improvement established. Exact MR has stronger arbitrary uint64 guarantee and is faster on some difficult inputs. Historical chart authentication unchanged; no GitHub commit.

## Reproduce
`make -C native`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `PYTHONPATH=. python tools/benchmark_sc31.py`; `PYTHONPATH=. python tools/benchmark_sc31.py --rhythm-only`. [Native SC kernel](../../../../native/derived/sc31_sammiti.inc), [API](../../../../src/siddhanta_cakra/sammiti.py), [tests](../../../../tests/test_sc31_sammiti.py), [main benchmark](benchmark.json), [rhythm benchmark](rhythm_benchmark.json), [validation](validation.json).

Final regression: 327 unit tests and 45 documentation example checks passed. All 77 prior active src Python modules are byte-for-byte preserved, as are all 108 earlier Python paths including archives.
