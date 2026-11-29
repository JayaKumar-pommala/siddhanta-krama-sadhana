"""Optional compiled research backend for two independently labelled profiles.

Cycle 19: build with ``make -C native`` on 64-bit Linux/GCC and GMP headers.
No compilation, external dependency, or modern primality fallback is triggered
implicitly. Cycle14 is the derived grouped polynomial test, while bounded MR
is the modern published algorithm. Both return exact Booleans on their domain.
"""
import ctypes as C
from pathlib import Path

U64_LIMIT = 1 << 64
MR_LIMIT = 3317044064679887385961981


class NativePrimeBackend:
    """Load an explicitly built library, with optional caller-selected path."""
    def __init__(self, path=None):
        if path is None:
            path = Path(__file__).resolve().parents[1] / 'native/libsgprime.so'
        self.lib = C.CDLL(str(path))
        for name in ('sg_cycle14_gmp', 'exact_gmp'):
            f = getattr(self.lib, name)
            f.argtypes = [C.c_char_p]
            f.restype = C.c_int

    def _call(self, n, limit, symbol):
        if type(n) is not int:
            raise TypeError('integer required')
        if n < 2:
            return False
        if n >= limit:
            raise ValueError('outside exact backend domain')
        result = getattr(self.lib, symbol)(str(n).encode('ascii'))
        if result not in (0, 1):
            raise RuntimeError(f'backend returned {result}')
        return bool(result)

    def derived_is_prime(self, n):
        """Cycle 14 with GMP packed polynomial multiplication, n < 2**64."""
        return self._call(n, U64_LIMIT, 'sg_cycle14_gmp')

    def modern_is_prime(self, n):
        """Deterministic bounded MR, n < MR_LIMIT (exclusive)."""
        return self._call(n, MR_LIMIT, 'exact_gmp')
