# SC-15 — परिवर्तनचक्र (Transformational chart)

Scope: interaction of existing SC strategies only, with no new primality theorem, proof acceptance rule or native kernel. Original SC14 and all SG source modules preserved. These are derived computational operations, not historical assertions about Sanskrit Jyotiṣa. SC11 independent verifier is unchanged.

## 1. दिशा + आवर्त: diagonal basis

For residues (a,b) modulo m, use (u,v)=(a+b,a−b). Original minus diagonal is v=0; plus diagonal is u=0. For odd m, h=(m+1)/2 is the inverse of 2, and (a,b)=(h(u+v),h(u−v)). For even m the transform is not injective: (a+m/2,b+m/2) maps identically; the direct zero tests remain correct. This is an algebraic diagonal-to-axis transformation, not an ordinary Euclidean 45-degree rotation. Transposition preserves the two zero tests and changes the sign of v. Reflection b→−b exchanges the labels. Unit scaling preserves the zero tests; nonunit scaling is rejected. Translation by (h,k) requires moving the target axes by (h+k,h−k). Untracked translations are not invariant. All these identities are tested; these coordinate utilities are not a claimed independent proof speedup.

Elliptic coordinate scaling with a unit w maps (A,B,x,y) to (w⁴A,w⁶B,w²x,w³y) mod n; the equation scales by w⁶ and guarded point addition commutes with the map. This transports points between known isomorphic curves, not arbitrary twists. Small-field scalar-multiplication checks passed. Not used to prune the existing point enumeration because doing so may change the bounded search's coverage.

## 2. भावना + वेध: signed square-class chart

For each fixed norm parameter or quadratic class-polynomial discriminant a, write a=s f², signed squarefree s. Encode the sign and parity of each prime exponent as a binary row; multiplication of classes corresponds to XOR. All 29 class-number-two discriminants satisfy an exact decomposition of their polynomial discriminant a²−4b into a small positive squarefree factor and an integer square. Together with the 39 negative norm parameters this yields 68 fixed parameters, 41 signed square classes and 20 signed-prime basis coordinates. No approximation or factorization of the parent is needed. For instance, D=−15 has polynomial discriminant 5·85995². If r₁²≡−1 and r₂²≡−5 modulo n, then (85995 r₁r₂)²≡5·85995². The root is verified directly before use. The quadratic formula in the existing generator gives the same j-root set when n is prime; the sign of a square root does not matter.

For odd n, the Jacobi symbol of a unit square multiplier is +1. Store a basis character sign and zero mask. Multiply signs using parity of the intersection of the negative mask and the parameter row. Retain zero if the parameter shares a factor with n (including the square multiplier). A negative symbol excludes a root, never proves n composite by itself. 33,932 comparisons against the original Jacobi function across odd moduli 3..999, including composites. Basis character calls are not modular exponentiations.

## 3. दृष्टि + भावना: cross-chart root composition

Maintain independent signed square-class rows together with the set of already verified roots generating each row. For a target signed class s, if the parity row is the XOR of existing rows for s₁…sₖ, then product(sᵢ)=s f² exactly. When gcd(f,n)=1, r=product(rᵢ)·f⁻¹ mod n satisfies r²≡s. Check the equality and modular root; fall back to the inherited root kernel for nonunit denominators or unavailable paths. This generalizes SC13's triple-root rule, including even numbers of negative roots giving positive roots. Norm and class polynomial roots are now in the same chart. For composite probable-prime candidates distinct roots can lead to different proposal sets; no correctness claim rests on finding the same search path. Proof acceptance still uses the unchanged independent verifier.

The class-only mode builds the parity basis lazily when a polynomial root is first requested. Other switches disable cross-chart transfer, character exclusions or basis composition. Cached Euclidean descents use exact (target, canonical root) keys; no claim of equality for unrelated roots. Rotation and all existing SC14 residual operations retained.

## 4. व्यूह + विपरीत: transposed neighbor chart

For a batch of candidate children qᵢ, let Hᵢ=qᵢ²−1, G=gcd(P,product(Hᵢ)). Each child neighbor support is gcd(gcd(G,Hᵢ),qᵢ±1). This merges both neighbor directions across the child chart. Exact for any qᵢ>=2, including duplicates and shared factors. Optional eager ranking control; it may prepare unnecessary plus neighbors. No transfer of factor claims from parent to child without actual divisibility. In archived eager control, 114 separate batch preparation events become 57 transposed batches for 262 children; full timing did not consistently improve.

## 5. Preparation benchmark

Seven runs, alternating configuration order, same 18 archived inputs. Construct all 756 D/order sets and all 269 curve sets for nonempty order sets, compare exactly. Medians: SC14 35.296 ms; SC15 full 31.364 ms; class-only 31.577 ms; no composition 36.197 ms; no character 33.101 ms. SC15 full 11.1% less time than SC14, all proposals identical. SC14 CM kernel calls 486; full 214 including 244 avoided negative-character requests; actual Euclidean descents 804 -> 774 (cache). 147 class-parameter root requests (distinct per cache key), 85 basis compositions, remaining 62 reuse existing signed classes; no class-root native calls in this isolated benchmark. No-composition control required 85 class-root kernel calls. These counters exclude arbitrary point-root calls and do not represent the total proof runtime.

## 6. Complete proof experiments

All configurations proved all 18 archived candidates. First archive run preceded minor parity-basis bookkeeping optimization; final run used release code. Seconds:

| Profile | Initial | Final |
|---|---:|---:|
| SC11 | 1.45602 | 1.41618 |
| SC14 light | 1.49069 | 1.38245 |
| SC15 full transformation | 1.38317 | 1.42295 |
| SC15 class-only composition | — | 1.41888 |
| SC15 no cross-chart | 1.38087 | 1.35916 |
| SC15 no composition | 1.34352 | 1.40657 |
| SC15 no character | 1.38826 | 1.35414 |
| SC14 feedback | 1.40298 | 1.44999 |
| SC15 feedback | 1.47016 | 1.43049 |
| SC14 eager | 1.47627 | 1.43654 |
| SC15 eager | 1.54286 | 1.46333 |
| SC15 transpose | 1.50507 | 1.49704 |

Same configured limits, C/GMP backend and original independent verifier. Support cache cleared per case. All archived light paths have 64 elliptic, 6 minus and 2 dual proof nodes, 1040 point attempts and 486448 rho evaluations. SC15 full vs SC14 light: 1728 -> 779 norm root calls (54.9% fewer including 843 negative-symbol rejections), 2854 canonical descent starts -> 2753 unique descents; 106 norm-root compositions, 28 class-root compositions, 2 class-root kernel calls, 30 class-root requests. SC15 no-composition control requires 30 class-root kernel calls. SC15 feedback: 57 elliptic, 7 minus and 7 dual proof nodes; 681 norm-root kernel calls vs SC14 feedback 777. Maximum composition length 5 in feedback. Kernel counts do not measure full modular exponentiation savings: negative rejections are cheap in the original kernel.

Holdout (six prior, not new samples): SC14 light 0.81136 s; SC15 full 0.80115 s; class-only 0.79829 s; no-character 0.78869 s; SC14 feedback 0.80619 s; SC15 feedback 0.81657 s. All 5/6 proofs. 101-digit case SC14 light 0.27316 s vs SC15 full 0.25905 s; both proved. 200-digit case 1.42648 vs 1.42486 s, both inconclusive. Single holdout and large round, no universal performance claim. Full search timing does not consistently improve despite preparation savings. All 466 attempts contain 454 independently rechecked prime certificates, 12 inconclusive (repeat inputs, not unique primes). No external production benchmark. SC11 default unchanged.

## 7. Reproduction

[Transformations and shared root chart](../../../../src/siddhanta_cakra/transform.py), [search integration](../../../../src/siddhanta_cakra/sc15_search.py), [tests](../../../../tests/test_sc15_transform.py), [proof benchmarks](benchmark.json), [preparation benchmark](preparation.json), [validation](validation.json). Build `make -C native`; `PYTHONPATH=. python tools/benchmark_sc15.py archive_final sc14light sc15light sc15class_only sc15no_compose sc15no_character sc14feedback sc15feedback`; `PYTHONPATH=. python tools/benchmark_sc15_preparation.py`; `python -m unittest discover -s tests -q`. 256 tests and 45 documentation arithmetic checks passed, including 12,600 norm-order sets and 4,200 curve-construction comparisons against the original generator. No newly authenticated historical chart rules. Next: investigate deriving norm trace families without repeatedly descending scaled modular roots, and earlier cross-chart selection of actual usable point orders, rather than adding a new prime test.
