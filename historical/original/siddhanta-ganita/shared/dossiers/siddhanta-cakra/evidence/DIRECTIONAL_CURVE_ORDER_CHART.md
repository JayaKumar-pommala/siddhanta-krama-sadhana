# Directional curve-order chart — Cycle 24 research experiment

## 1. Sanskrit sources and evidence boundary

Reopened the previous Narapati Cakra/Dṛṣṭi/Vedha master ledger and Śatapada orientation audit, and the Sanskrit printed-text electronic pages of Narapatijayacaryā with Jayalakṣmī:
- https://jainqq.org/explore/034565/65 (printed p.56, verses 10–13): upward/downward/side distinctions, and left/front/right vedha. Selected phrase: `वामसम्मुखदक्षिणे`.
- https://jainqq.org/explore/034565/66 (printed p.57, verse 15 and commentary): right with retrograde, left with fast, middle with intermediate motion for the specified five planets; commentary reports disagreement over front-ray targets.
- https://jainqq.org/explore/034565/82 (printed p.73, Śatapada 2–4): transverse and upward lines, eleven of each, one hundred cells.
- https://jainqq.org/explore/034565/83 (printed p.74, Śatapada 8–10): `तिर्यक्` relation with initial letter; 112 pādas and shared cells. Do not interpret every tiryak occurrence as a 45-degree diagonal.

Electronic text readings, not a newly collated diplomatic manuscript; complete historical diagonal and orientation authorization remains unresolved. No astrology prediction or historical planetary positions used. Directional arithmetic below is independently derived; no prime-number theorem attributed to Jyotiṣa. Established ECPP order search and batching are modern techniques (https://flintlib.org/doc/algorithms/number-theory/primality-proving.html).

## 2. Exact directional relationships

Let c=N+1, t be a candidate trace, M-=c-t and M+=c+t. For odd prime l, form a residue grid with row a=c mod l and column b=t mod l. Horizontal row fixes c for a particular parent, vertical column fixes t; rising/falling diagonal conditions b=a and b=-a (mod l) identify l|M- and l|M+ respectively. The anti-diagonal wraps at the residue boundary, and both conditions intersect at (0,0). They are algebraic relations, not adjacency heuristics. Example l=7, N=1009: c mod 7=2, hits b=2 or 5. Straight, diagonal and opposite operations are therefore distinct. Display a grid of any appropriate modulus; forcing 81/100 cells would discard information. No historical chart layout is imposed.

Opposition identity: M-+M+=2c, M-M+=c²-t², gcd(M-,M+)=gcd(M-,2t). With a square-free product P of small primes, g=gcd(M-M+,P) finds the union of their small prime supports. For each member a, repeatedly take gcd(a,g), divide until 1, thereby removing every power of the identified primes. This is exact even when both members share a factor, and does not assume the full product contains only primes.

Quadratic exclusion: from 4N=t²-Dv², if l divides either candidate order then Dv²≡(N-1)² mod l. If l odd, l∤D(N-1), and D is a quadratic nonresidue mod l, neither order is divisible by l. Do not reverse this implication. Handle l=2, l|D and l|N-1 explicitly. Validate the trace equation individually before applying the mask, including special twists. Precompute reusable allowed-prime products for each D, and strip the support of gcd(N-1,P_all) once per parent (exceptions). For an order associated with multiple valid discriminants any one exclusion mask is safe; this run selects the one with smallest summed block bit length. Intersecting masks across valid discriminants is also sound if all exception supports retained, but not benchmarked. Shared gcd information between arbitrary order pairs may be used with gcd(M_i,M_j)=gcd(M_i,t_i-t_j). An arbitrary visually diagonal alignment has no exclusion power without a corresponding congruence.

Recursive/weighted scheduling (not yet executed): horizontal scan for one parent; columns share prime masks across parents; mirror pairs batch factor stripping; intersection of sound masks only; cross-links for repeated order or shared child prime; ring/layer by bit length; backtracking retains alternative valid children. Weights predict work only, cannot prove primality. Exact elliptic certificate verification remains mandatory. The grid must not discard alternative curve constructions for duplicate orders.

## 3. Reproducible experiment

Input: archived Cycle 23 chart CSV from 18 parents, 598 entries, 408 distinct parent/order pairs. Tested 598 trace equations exactly by integer square-root checks; all valid. 204 opposite pairs. 9,592 primes through 100,000, 75 blocks of 128 (final partial). For 5,735,418 odd-prime/entry cells, tested both modular diagonal predicates against divisibility. 2,873,326 cells excluded by quadratic nonresidue condition; zero violations. Each method fully strips every prime through 100,000; all residuals equal archived baseline. Five timings per method, fixed execution order, Python on this environment. Excludes table construction unless noted, includes dictionary outputs. Base GCD counts omit split/strip extra calls.

| Method | Median seconds | Base block GCD calls |
|---|---:|---:|
| Deduplicated straight grouped | 0.081150052 | 30600 |
| Opposite paired grouped | 0.064995052 | 15300 |
| Reusable quadratic exclusion masks | 0.056999932 | 30600 plus exception stripping |

Mask preparation 0.305661265 s (excludes other common setup); not a first-use win. Exception preparation is outside query timing, so reported mask timing is not end-to-end. Opposite pair preparation includes multiplication of the two current residuals; no assertion that pairing must be faster for larger inputs. No change to Cycle 23 code or full recursive proof benchmark. No claim of improved general primality coverage. Code and exact JSON provided; run `python directional_chart.py` from this directory. Prior preliminary README and benchmark are included for provenance.
