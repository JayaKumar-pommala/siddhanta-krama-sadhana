"""Local command-line interface."""
import argparse
import json
from dataclasses import asdict
from . import determine


def main():
    parser = argparse.ArgumentParser(description="Native arbitrary Nth-prime determination")
    parser.add_argument("rank", type=int)
    parser.add_argument("--level", choices=("L1", "L2", "L3", "L4"), default="L3")
    parser.add_argument("--profile")
    args = parser.parse_args()
    result = determine(args.rank, args.level, args.profile)
    print(json.dumps(asdict(result), indent=2))


if __name__ == "__main__":
    main()
