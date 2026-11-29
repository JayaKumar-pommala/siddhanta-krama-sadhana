# SC-32 — पूर्णसंयुक्तचक्र — Fully combined direct determination

## Objective and scope
Prioritize speed and precision of SC31 `remaining`. Preserve existing SC01–31 source and APIs. The earlier certificate research stays separate from timed direct determination. Combine compatible SC25–31 operations; mutually exclusive earlier profiles remain optional, rather than running every earlier algorithm serially. No new external primality classifier, recursive certificates, or general exactness claim. Names identify contemporary derived mathematical chart arrangements, not authenticated historical Sanskrit primality algorithms. Native LP64 uint64/uint128 only. `Purna` defaults to `selective`; inherited profiles remain available. Status 0 composite, 1 exact prime, 2 prime candidate, 3 invalid. Exact through existing divisor coverage and verified order exclusion; otherwise candidate.

## Mathematics and optimization

### Resolved factors (त्रिकाल + लय + अभेद)
After the existing signed half-endpoint succeeds, the full 2-part of the relevant exponent E=N−1 or E=N+1 is present in the order exactly when the endpoint is negative. A positive endpoint means the full 2-part cannot be present; preserve any partial 2-part already extracted by predecessor states. For the eligible terminal rhythm r=3,5,7, the existing nontrivial branch establishes the full r-part uniformly modulo each prime divisor. The trivial branch establishes its absence at the full valuation. In the triple trace case the observed ±1 or square=3 branches establish the 3-part, and the other accepted branches rule out the full 3-part. Distinct roots remain distinct because the SC small-divisor exclusion removes primes through 61. This follows directly from the SC23/24 factored endpoint identities and SC30 extracted orders. Thus do not retest those resolved factors. Remaining factors are still checked; do not treat prospective order factors as verified.

### Distinct-prime witness composition (दृष्टि + सम्बन्ध + लय)
For missing prime-power supports, define R as the product of their distinct primes l, not the product of the prime powers. R divides E. In the power direction, z=2^(E/R) and z^(R/l)=2^(E/l) modulo N. In the trace direction, z=V_(E/R)(t), then V_(R/l)(z)=V_(E/l)(t). A single missing factor needs only the common state, since R/l=1. Use a generic binary trace ladder that omits the initial zero and unused final coordinate. Every factor is verified using the same GCD witness as before; a nontrivial GCD is an exact composite rejection. Full support is added by LCM, preserving partial support. The exponentiation call count includes common state starts and nontrivial composed exponents; it is not a count of modular multiplications or equal-cost operations.

### Symmetric exclusion and selection (सममिति + श्रेष्ठपथ)
Retain the verified complementary-factor intervals of SC31. After existing-state extraction, test actual supports first. For prospective support, prune the resolved factors, retaining their established partial or full support, and allow the existing bounded four-position gate. A prospective scan cannot prove prime; if it finds a genuine divisor, that alone proves composite. Any exact upgrade requires the verified support and complete permissible factor interval exclusion. The `selective` profile chooses trace witnesses first when maximum possible trace support together with the existing power support can exclude both factor classes without additional divisor checks. Otherwise power first. Recheck verified support after each direction and stop if sufficient. The optional remaining path may do more than one capped scan. The benchmark counter `position_checks` excludes speculative eligibility scan divisions (these are included in timed execution). No unconditional general minimal-cost theorem.

## Implemented profiles
- `pruned`: remove resolved factors, keep SC30 common-state witness preparation.
- `radical`: remove resolved factors and share distinct-prime witness exponents.
- `selective`: radical preparation plus direction selection and early exact exit; selected as SC32 default based on aggregate structured timing and identical measured exact coverage. Earlier defaults unchanged.

## Benchmark methodology
Five alternating rounds, identical raw uint64 buffers, fixed seed 320071. Fresh 500,000 random and 500,000 odd inputs, repeated prime-only subset, 180,000 deliberately structured inputs (smooth and rhythm), previous difficult/mixed samples, and dense range. Exact labels established before timing by bounded deterministic MR, independently verify only distinct SC-passed inputs after timing with the separate Python bounded checker. Counts include repeats. Modern GMP 6.3.0 probable-prime test, deterministic seven-base MR, and matched GMP MR (same SC25 prefilter) are reference-only. Setup, packing, validation excluded; output allocation and all prospective gate arithmetic included. Exact MR offers a stronger general uint64 guarantee. Cached small-number queries are not a fair comparison with a specialized contiguous-range sieve.

## Measured results (milliseconds)
| Dataset | Count | SC27 | SC31 remaining | SC32 pruned | SC32 radical | SC32 selective | GMP25 | Exact MR | Matched GMP MR | Exact SC31 | Exact SC32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| random | 500,000 | 31.413 | 33.266 | 32.560 | 32.219 | 32.911 | 90.048 | 68.231 | 63.654 | 0 | 0 |
| odd | 500,000 | 61.319 | 62.174 | 63.408 | 63.859 | 62.945 | 173.307 | 129.094 | 119.230 | 1 | 1 |
| prime_only | 11,520 | 10.013 | 10.434 | 10.743 | 10.585 | 10.580 | 59.849 | 40.237 | 39.107 | 0 | 0 |
| smooth_minus | 30,000 | 4.632 | 5.778 | 5.558 | 5.492 | 5.397 | 11.853 | 8.824 | 8.597 | 661 | 730 |
| smooth_plus | 30,000 | 4.610 | 6.111 | 5.707 | 5.490 | 5.549 | 16.246 | 13.356 | 8.577 | 760 | 800 |
| rhythm_262144_531441 | 20,000 | 3.444 | 4.088 | 3.461 | 3.480 | 3.486 | 14.871 | 13.215 | 6.714 | 907 | 907 |
| rhythm_531441_262144 | 20,000 | 3.293 | 3.880 | 3.321 | 3.312 | 3.320 | 8.526 | 6.994 | 6.843 | 957 | 957 |
| rhythm_262144_390625 | 20,000 | 3.150 | 4.172 | 3.690 | 3.626 | 3.555 | 14.014 | 11.207 | 5.764 | 717 | 720 |
| rhythm_262144_823543 | 20,000 | 2.837 | 3.877 | 3.473 | 3.482 | 3.330 | 11.706 | 10.667 | 5.424 | 948 | 948 |
| rhythm_2239488_37515625 | 20,000 | 4.855 | 7.911 | 6.666 | 6.552 | 6.512 | 20.412 | 15.113 | 9.586 | 1,750 | 1,750 |
| rhythm_40000000_15752961 | 20,000 | 4.798 | 7.993 | 6.687 | 6.435 | 6.623 | 19.872 | 14.584 | 9.580 | 1,681 | 1,681 |
| mixed_64bit | 10,000 | 1.952 | 2.152 | 2.201 | 2.228 | 2.220 | 7.564 | 6.824 | 5.156 | 355 | 411 |
| adversarial | 489 | 0.201 | 0.189 | 0.208 | 0.188 | 0.182 | 0.565 | 0.213 | 0.169 | 0 | 0 |
| fresh_carmichael | 1,181 | 0.531 | 0.543 | 0.512 | 0.522 | 0.518 | 1.460 | 0.553 | 0.485 | 0 | 0 |
| trace_counterexamples | 3 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 | 0 | 0 |
| dense_small | 1,000,000 | 1.259 | 1.663 | 1.382 | 1.357 | 1.478 | 85.566 | 124.163 | 2.530 | 78,498 | 78,498 |

## Consolidated results

| Profile | Exact statuses | Additional witness calls | Structured total ms | Lost SC31 exact statuses |
|---|---:|---:|---:|---:|
| sc31_remaining | 87,235 | 43,558 | 43.812 | 0 |
| pruned | 87,403 | 23,563 | 38.564 | 0 |
| radical | 87,403 | 16,351 | 37.868 | 0 |
| selective | 87,403 | 15,344 | 37.771 | 0 |

2,203,193 input occurrences, 139,593 prime-pass occurrences, 138,946 within-dataset distinct passed checks. No observed false positives or negatives. All three new profiles retained every exact classification from SC31 remaining and added 168 exact statuses in this sample. Excluding the dense small bitmap dataset, exact totals 8,737 → 8,905. Witness calls 43,558 → 15,344 (64.77% reduction). Structured 180,000 input sum 43.812 → 37.771 ms (13.79% less time, 1.160x throughput). Sum of dataset medians, not one measured combined batch. On unrelated random inputs performance is close to SC31, sometimes slower than SC27. Matched exact MR remains faster on the difficult composite subsets, and universal exactness above the existing verified bounds is not established.

## Validation and reproduction
330 integrated tests and 45 documentation arithmetic checks passed; three new tests cover resolved-order factors, all profiles against exact reference and SC31 coverage, boundary and buffer behavior. All 78 previous active Python modules unchanged. `make -C native`; `PYTHONPATH=. python -m unittest discover -s tests -q`; `python tools/check_documentation_examples.py`; `PYTHONPATH=. python tools/benchmark_sc32.py`. Source [Purna API](../../../../src/siddhanta_cakra/purna.py), [native kernel](../../../../native/derived/sc32_purna.inc), [tests](../../../../tests/test_sc32_purna.py), [benchmark script](../../../../tools/benchmark_sc32.py), [raw benchmark](benchmark.json), [validation](validation.json). No GitHub commit.

## SC-32-R extension

[Arbitrary Nth-prime rank experiment](rank/README.md). Separate exact counting API; earlier direct determination unchanged.

[SC-32-R2 optimization](rank2/README.md): odd quotient closure and bounded local correction.

[SC-32-R2-V1](rank2-v1/README.md): wheel-compatible exact rank compression, preserving R2.

[SC-32-R2-V10](rank2-v10/README.md): shared quotient corrections and paired high-row contraction.

[SC-32-R2-V11](rank2-v11/README.md): small-rank chart and experimental dense correction stream.

[SC-32-R2-V14](rank2-v14/README.md): fixed small symmetry and early quotient reuse; conservative stable route.
