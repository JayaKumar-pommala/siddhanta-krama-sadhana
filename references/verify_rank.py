"""Explicit independent reference verification, never native determination fallback."""
import argparse
import json
from sc_nth_prime.core import validate_rank, load_original, MAX_X


def verify(rank: int, prime: int) -> dict:
    validate_rank(rank)
    if type(prime) is not int or not 2 <= prime <= MAX_X:
        raise ValueError("invalid coordinate")
    load_original()
    from src.siddhanta_cakra.rank_reference import LehmerReference
    ref = LehmerReference()
    try:
        at, below = ref.count(prime), ref.count(prime - 1)
        return {"rank": rank, "prime": prime, "pi_p": at, "pi_p_minus_1": below,
                "verified": at == rank and below == rank - 1, "reference": "original independent Lehmer"}
    finally:
        ref.close()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("rank", type=int)
    p.add_argument("prime", type=int)
    a = p.parse_args()
    outcome = verify(a.rank, a.prime)
    print(json.dumps(outcome, indent=2))
    raise SystemExit(0 if outcome["verified"] else 1)
