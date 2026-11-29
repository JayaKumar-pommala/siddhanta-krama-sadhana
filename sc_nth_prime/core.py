"""Shared typed contracts; no rank answer tables."""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
import sys

MAX_RANK = 4_118_054_813
MAX_X = 100_000_000_000
ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "historical" / "original" / "siddhanta-ganita"


def validate_rank(n: int) -> None:
    if type(n) is not int or not 1 <= n <= MAX_RANK:
        raise ValueError(f"rank must be an integer in 1..{MAX_RANK}")


def load_original() -> None:
    """Use the preserved repository import layout."""
    location = str(ORIGINAL)
    if location not in sys.path:
        sys.path.insert(0, location)


@dataclass(frozen=True)
class RankResult:
    rank: int
    level: str
    profile: str
    status: str
    prime: int | None = None
    coordinate: int | None = None
    evidence: dict[str, Any] = field(default_factory=dict)
    stats: dict[str, Any] = field(default_factory=dict)
    reason: str | None = None
