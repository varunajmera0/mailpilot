"""Local CLI for the initial email ingestion lesson."""

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from .parser import MAX_EMAIL_BYTES, parse_email


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse a local EML file into JSON.")
    parser.add_argument("path", type=Path, help="Path to a local EML file")
    args = parser.parse_args()
    try:
        with args.path.open("rb") as stream:
            raw = stream.read(MAX_EMAIL_BYTES + 1)
        print(json.dumps(asdict(parse_email(raw)), indent=2, ensure_ascii=False))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
