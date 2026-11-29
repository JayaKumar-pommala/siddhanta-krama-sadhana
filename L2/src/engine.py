import ctypes as C
from sc_nth_prime.core import ROOT, RankResult, validate_rank, load_original


def determine(n: int, profile: str | None = None) -> RankResult:
    validate_rank(n)
    if profile not in (None, "v16-single"):
        raise ValueError("L2 profile unavailable")
    load_original()
    from src.siddhanta_cakra.rank2_v16 import StatsV16
    lib = C.CDLL(str(ROOT / "build/liblevels.so"))
    init = lib.sc32_rank2_v8_init
    init.argtypes = [C.c_int]
    init.restype = C.c_void_p
    free = lib.sc32_rank2_v8_free
    free.argtypes = [C.c_void_p]
    free.restype = None
    # Existing physical wheels, same threshold as recovered V16.
    handle = init(6 if n >= 500_000_000 else 5 if n >= 10_000_000 else 4)
    if not handle:
        raise MemoryError("wheel allocation failed")
    try:
        fn = lib.gmlra_l2_single
        fn.argtypes = [C.c_void_p, C.c_uint64, C.POINTER(C.c_uint64), C.POINTER(StatsV16)]
        fn.restype = C.c_int
        out, stats = C.c_uint64(), StatsV16()
        code = fn(handle, n, C.byref(out), C.byref(stats))
        counters = {key: getattr(stats, key) for key, _ in stats._fields_}
        if code == 1:
            return RankResult(n, "L2", "v16-single", "exact", prime=out.value, stats=counters)
        reason = "Local repair insufficient; no fallback at L2" if code == 2 else "Native execution failure"
        return RankResult(n, "L2", "v16-single", "unresolved", stats=counters, reason=reason)
    finally:
        free(handle)
