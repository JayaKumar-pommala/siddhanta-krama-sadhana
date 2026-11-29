"""Independently selectable native Nth-prime research levels."""
from .core import RankResult, MAX_RANK, validate_rank


def determine(n: int, level: str = "L3", profile: str | None = None) -> RankResult:
    """Execute only the selected contract. No external reference fallback."""
    validate_rank(n)
    if level == "L1":
        from L1.src.engine import determine as run
    elif level == "L2":
        from L2.src.engine import determine as run
    elif level == "L3":
        from L3.src.engine import determine as run
    elif level == "L4":
        from L4.src.engine import determine as run
    else:
        raise ValueError("level must be L1, L2, L3 or L4")
    return run(n, profile)
