# SC-19 — महाचक्र: direct determination by combined rotational charts

## Scope

User-directed direct identification and speed only. No recursive certificates, factor recovery, new MR/BPSW algorithm or elliptic search in the timed SC19 path. Existing SC18 remains unchanged. The `Maha` API defaults to `split_wheel`; alternative profiles retained. The output contract is 0 composite, 1 exact divisor-coverage prime, 2 surviving candidate, 3 invalid. Default B=10,000: exact bound inclusive B²=100,000,000. For larger inputs successful screening is not a proof. The C constructor assumes a trusted complete prime basis, as in SC18. This is derived research, not historical Jyotiṣa primality evidence. Modern arithmetic representation is explicitly identified below.

## 1. दिशा + वेध + आवर्त: factorized rotational exclusion

Previous SC18 first wheel W=30030 and a scalar gcd with S=6678671=17·19·23·29·31. Split S into A=7429=17·19·23 and C=899=29·31. Then gcd(n,S)=1 iff gcd(n,A)=gcd(n,C)=1, because S=AC. For each odd modulus M, store the canonical coordinate min(r,M−r), r=n mod M. Reflection preserves gcd. The resulting two additional tables have 3715+450=4165 bytes, instead of a hypothetical single half-table of 3,339,336 bytes. Total three wheel tables 19,181 bytes. A 64-bit input uses constant-modulus native remainder operations; larger inputs reduce once by S and then separate. This is an equivalent exclusion rule, not a stronger primality criterion. All 6,678,671 residues in the second support chart are checked in the test suite. Outer coverage products and perfect square rejection unchanged. One-time Python+native setup recorded separately (SC18 3.986 ms, SC19 4.345 ms on final benchmark).

## 2. वर्ग + आवर्त + सन्धि: signed trace predecessor propagation

SC18 uses T=2x, V0=2, V1=T, V2j=Vj²−2, V2j+1=Vj Vj+1−T. The selected signed condition at odd prime p is V_k = 2ε mod p, with k=(p−χ)/2, χ=(x²−1/p), ε=(2(x+1)/p), nonzero characters. Refer to the complete SC18 derivation. SC19 uses the same adaptive selection, exact support and ordinary base-2 power screen. No separate modern probable-prime test is called by SC19.

Write k=2^s d, d odd. Calculate V_d only, then propagate the doubling recurrence. If a prime has V_(2j)=2 then V_j²=4, hence V_j=±2; if V_(2j)=−2 then V_j²=0, hence V_j=0. The three states obey 0→−2→2→2; ±2→2. Thus a signed endpoint may be determined early once a special value occurs, and if the last predecessor is not one of these three values, it cannot have the required endpoint over a prime field. This rejects nontrivial square roots of 4 and nonzero square roots of 0 on a composite modulus. Illustrative relation: modulo 15, V1=7, V2=47≡2 but V1 is neither ±2, so endpoint alone passes and predecessor test rejects. This is a test of the trace relation, not a full-classifier counterexample (15 is already excluded by the wheel). For s=0 no strengthening is possible. No full SC18 false-positive example was found in the measured samples, so no empirical accuracy superiority is claimed. The operation is related to established strong Lucas-type conditions; see Baillie, Fiori, Wagstaff, *Strengthening the Baillie–PSW primality test*, DOI 10.1090/mcom/3616. No claim of novelty or direct Sanskrit source.

## 3. दृष्टि + श्रेष्ठपथ: eliminate redundant coordinates

Initialize at (V1,V2) and omit the unneeded final coordinate. For b-bit positive index, the old two-coordinate loop performs 2b modular products. The shorter ladder performs 2b−2 for b≥2 (zero for b=1). The odd-index decomposition reduces the remaining trailing-zero steps to a single square per step, with further early-stop opportunities. The 24 archived prime trace paths, independently counted with the reference recurrence, require 9,762 original vs 9,662 shortened/propagated products (100 fewer). This is a trace-only count, not all classifier arithmetic. Arithmetic probes compare 2,100 random recurrence cases ×3 implementations, including composite moduli and 64-bit boundaries. Separate unit tests establish prime necessity on small primes and native profile equivalence on selected inputs.

## 4. Shared arithmetic representation (optional, not preferred)

Tested ordinary 128-bit remainder arithmetic, short GMP ladder, Montgomery multiplication and a fused base-2 power/trace context with the same modulus; also reversed evaluation order and a second trace direction. Montgomery is a modern arithmetic representation (Peter L. Montgomery, *Modular Multiplication Without Trial Division*, Math. Comp. 44 (1985), 519–521), not a new primality algorithm. These options did not produce a consistent speed advantage. The default split_wheel uses ordinary machine-word remainder arithmetic and predecessor propagation; it does not use the optional Montgomery context. Trace-first ordering is slower on most mixed inputs. All modes retain candidate status above B².

## 5. Benchmark methodology

Initial ablation: [benchmark.json](benchmark.json), measured before final split-wheel and minor representation cleanup. Final matched execution: [final_benchmark.json](final_benchmark.json), [trace_counts.json](trace_counts.json). Five alternating order rounds; median native batch times; identical decimal parsing and input buffers, setup/encoding/validation excluded. Small batches averaged three runs per round (initial ablation up to ten); million-input batches one per round. The 2 million newly generated 64-bit values use Random(19019) and getrandbits(64), second sample forced odd; input SHA256 saved. Exact native bounded MR labels established before timing; independent Python bounded MR checked only the union of survivors, outside timing. Both implementations use the inherited deterministic witness schedule. Prior certified large primes are checked by the existing independent certificate verifier only after passing; structured 190/350/500/900-digit survivors validated from their independently constructed Pocklington witnesses. Known composites are pre-labelled from existing data or explicit factors. 1,500 fresh Chernick Carmichael numbers use (6k+1)(12k+1)(18k+1), all factors exact bounded primes, recorded. No exact proof construction during determination. The additional archive-only row repeats 24 primes from the large-product row; not double-counted in totals. Unknown 200-digit candidate kept separate, independently SymPy-screened after passing, still not exactly proven.

| Dataset | Count | Known primes | SC18 ms | SC19 split wheel ms | GMP ms |
|---|---:|---:|---:|---:|---:|
| dense_1m | 999,999 | 78,498 | 81.924 | 58.382 | 200.776 |
| mixed_64bit | 10,000 | 2,560 | 4.737 | 3.525 | 9.516 |
| adversarial | 491 | 0 | 0.864 | 0.718 | 0.730 |
| large_certified_and_products | 120 | 24 | 2.613 | 2.484 | 3.775 |
| archive_primes | 24 | 24 | 1.347 | 1.277 | 1.515 |
| large_structured | 16 | 4 | 50.711 | 51.116 | 109.853 |
| fresh_carmichael | 1,500 | 0 | 5.260 | 4.943 | 2.899 |
| random_u64 | 1,000,000 | 22,995 | 182.394 | 153.833 | 273.196 |
| random_odd_u64 | 1,000,000 | 45,996 | 289.367 | 242.779 | 477.175 |

All final profiles have zero observed false positives, false negatives and false exact classifications. Excluding the repeated archive-only row, 3,012,126 labelled input occurrences and 150,077 prime passes. The fresh random samples have 68,991 prime passes. These finite tests do not prove universal correctness. SC19 is substantially faster than SC18 on the dense/mixed/random batches; GMP remains faster on fresh Carmichael inputs; 190–900 digit structured inputs show nearly identical SC18/SC19 runtime. Deterministic MR has stronger guarantees on arbitrary 64-bit inputs. Existing contiguous-range sieve remains a better choice for bulk dense generation. Python encoding measured 0.615–0.990 s for the million-value random batches, much longer than the timed native search; interface optimization is a future task, not a claimed end-to-end speed gain.

## 6. Reproduce

From repository root: `make -C native`; `PYTHONPATH=. python tools/benchmark_sc19_final.py`; `PYTHONPATH=. python -m unittest discover -s tests -q`. Source: [native implementation](../../../../native/derived/sc19_determination.c), [Python API](../../../../src/siddhanta_cakra/maha.py), [tests](../../../../tests/test_sc19.py). Initial ablation script retained, final script is the current reproducible profile. No live GitHub push.

## 7. Next investigation

The fastest gain came from a low-cost chart factorization rather than adding more trace checks. Future work: compressed direct native numeric batch interface, adaptive grouping of rotational support charts and harder composite discovery, without replacing the SC classifier with a modern test. Preserve pass-only independent validation and exact/candidate distinction.

Validation: 277/277 integrated tests; 45/45 documentation example checks. All 64 earlier Python source modules are preserved byte-for-byte.
