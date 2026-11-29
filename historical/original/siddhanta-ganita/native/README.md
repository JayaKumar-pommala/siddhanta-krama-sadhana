# Optional compiled prime backends (Cycle 19)

`native/` denotes compiled code, not the Sanskrit source-profile label.

- `derived/cycle14_gmp.c`: Cycle 14 grouped square-block polynomial criterion. Uses exact monic polynomial remainders, carry-free integer packing and GMP multiplication. Classification only. The current compiled profile accepts unsigned 64-bit integers; `N<2` is not prime. It neither calls Miller–Rabin nor uses a prime table.
- `modern/exact_gmp.c`: the original Cycle 18 C prototype of published deterministic Miller–Rabin. Exact below 3317044064679887385961981 (exclusive), including the seven-witness 64-bit range. GMP provides modular exponentiation and arithmetic, not the primality decision itself.

Build on 64-bit Linux (LP64) with GCC or compatible compiler supporting `unsigned __int128` and GMP development headers. No GMP dependency is added to the ordinary Python package. A compiled binary is not bundled.

```sh
make -C native
python -m unittest discover -s tests -p test_prime_native_backend.py -v
python -m tools.benchmark_native_prime all
```

```python
from src.prime_native_backend import NativePrimeBackend
backend = NativePrimeBackend()
assert backend.derived_is_prime(347)
assert backend.modern_is_prime(347)
assert not backend.derived_is_prime(341)
```

Both Python wrapper methods enforce their respective exactness domain and reject unsupported large numbers, rather than converting an unsupported or invalid response into a prime result. The backend is explicitly selected; existing Python production routines are unchanged. The C research evaluator uses process-aborting allocation failure handling; it is not a hardened, resource-limited network service. There is no constant-time or arbitrary-size performance guarantee.

[Research dossier and benchmark](../research/PRIME_NATIVE_GMP_COMPARISON.md) · [Raw timings](../data/prime_native_backend_benchmark.json).

## Cycle 21 — Optional GMP trace witnesses

`modern/dual_trace_gmp.c` adds `sg_quadratic_trace`, `sg_pair_trace` (full quadratic pair control) and `sg_plus_order`. The explicit `NativeTraceBackend` in [prime_trace_certificates.py](../src/prime_trace_certificates.py) wraps them; these check arithmetic and witness conditions, not primality alone. Existing native entry points remain unchanged. [Proof](../research/PRIME_TRACE_CERTIFICATES.md) · [Tests](../tests/test_prime_trace_certificates.py).


## Cycle 23

`modern/elliptic_projective_gmp.c` supplies projective and affine scalar kernels through `ProjectiveBackend`. Generation only; the exact original affine verifier remains authoritative. [Research dossier](../research/PRIME_EXPANDED_ELLIPTIC.md).

## SC-11 — native curve search

`modern/sc11_sqrt_gmp.c` adds the optional bounded modular-square-root kernel. It verifies every returned square; no primality conclusion follows from a root. See [hybrid dossier](../shared/dossiers/siddhanta-cakra/cycle-11/README.md).

SC19: `derived/sc19_determination.c` implements split-wheel direct classification and shortened signed-trace predecessor checks. Optional Montgomery arithmetic is modern arithmetic, not a new primality algorithm. Existing SC18 API unchanged.

SC21 (`derived/sc21_gati.inc`) extends the SC20 translation unit with a separate `sc21_*` API. Supports LP64 uint64/uint128; no new dependency. Use `src.siddhanta_cakra.gati.Gati`. See [cycle dossier](../shared/dossiers/siddhanta-cakra/cycle-21/README.md).

SC-30: `src.siddhanta_cakra.abheda.Abheda`; optional LP64/uint128 observed, positions, remaining. `abheda_reference.Reference` calls a separate modern comparison entry point, not used during determination.

SC-32-R2-V1: optional wheel-compatible rank counting and exact local correction, compiled into `libscrank.so`; reference library remains separate.
