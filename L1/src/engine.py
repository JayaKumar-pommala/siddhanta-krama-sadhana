import ctypes as C
from sc_nth_prime.core import ROOT, RankResult, validate_rank


def determine(n: int, profile: str | None = None) -> RankResult:
    validate_rank(n)
    if profile not in (None, "v5-proposal"):
        raise ValueError("L1 profile unavailable")
    lib = C.CDLL(str(ROOT / "build/liblevels.so"))
    propose = lib.gmlra_l1_coordinate
    propose.argtypes = [C.c_uint64]
    propose.restype = C.c_uint64
    return RankResult(n, "L1", "v5-proposal", "approximate", coordinate=propose(n),
                      reason="Empirical anchor only; not a proven rank interval")
