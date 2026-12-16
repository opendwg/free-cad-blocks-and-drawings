#!/usr/bin/env python3
"""Read only the first 6 bytes of a local .dwg file and report its AutoCAD release."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(os.path.dirname(HERE), "expected-headers.json")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/check_dwg_header.py <drawing.dwg>", file=sys.stderr)
        sys.exit(1)
    with open(TABLE, "r", encoding="utf-8") as f:
        sigs = {item["code"]: item for item in json.load(f)["signatures"]}
    with open(sys.argv[1], "rb") as f:
        header = f.read(6).decode("ascii", errors="replace")
    info = sigs.get(header)
    print(json.dumps({"file": sys.argv[1], "signature": header, "match": info}, indent=2))


if __name__ == "__main__":
    main()
