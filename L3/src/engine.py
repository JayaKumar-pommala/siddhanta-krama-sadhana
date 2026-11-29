from sc_nth_prime.core import RankResult, validate_rank, load_original


def determine(n: int, profile: str | None = None) -> RankResult:
    validate_rank(n)
    selected = profile or "stable"
    if selected not in ("stable", "bidirectional_split"):
        raise ValueError("Available profiles: stable (V14), bidirectional_split (V16)")
    load_original()
    from src.siddhanta_cakra.rank2_v16 import Rank2V16
    engine = Rank2V16()
    try:
        prime, stats = engine.nth(n, strategy=selected, stats=True)
        return RankResult(n, "L3", selected, "exact", prime=prime, stats=stats)
    except (ValueError, MemoryError) as exc:
        return RankResult(n, "L3", selected, "unresolved", reason=str(exc))
    finally:
        engine.close()
