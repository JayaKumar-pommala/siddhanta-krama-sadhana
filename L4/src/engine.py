from sc_nth_prime.core import RankResult, validate_rank, load_original
from L3.src.engine import determine as determine_exact


def verify_native(rank: int, prime: int) -> dict:
    """Recompute endpoints using recovered native count; not an independent algorithm."""
    validate_rank(rank)
    from sc_nth_prime.core import MAX_X
    if type(prime) is not int or not 2 <= prime <= MAX_X:
        raise ValueError("prime candidate outside supported coordinate domain")
    load_original()
    from src.siddhanta_cakra.rank2_v14 import Rank2V14
    engine = Rank2V14()
    try:
        at, below = engine.count(prime), engine.count(prime - 1)
        return {"pi_p": at, "pi_p_minus_1": below, "valid": at == rank and below == rank - 1,
                "method": "native V14 count replay", "formal_certificate": False}
    finally:
        engine.close()


def determine(n: int, profile: str | None = None) -> RankResult:
    validate_rank(n)
    if profile not in (None, "native-replay"):
        raise ValueError("Only native-replay is available; formal certificate is open")
    result = determine_exact(n, "stable")
    if result.status != "exact":
        return RankResult(n, "L4", "native-replay", "unresolved", reason=result.reason)
    evidence = verify_native(n, result.prime)
    return RankResult(n, "L4", "native-replay", "exact_with_native_evidence" if evidence["valid"] else "unresolved",
                      prime=result.prime if evidence["valid"] else None, evidence=evidence, stats=result.stats,
                      reason="Replay evidence only; independent formal certificate not established")
