#GDEV & Beluga
import argparse
import json
import sys
from typing import Optional, Sequence

from .capture import capture_environment


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="envcapture",
        description="Capture a privacy-safe developer environment manifest.",
    )
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")
    args = parser.parse_args(argv)
    indent = 2 if args.pretty else None
    json.dump(capture_environment(), sys.stdout, indent=indent, sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
