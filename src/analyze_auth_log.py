#!/usr/bin/env python3
"""Summarize SSH authentication outcomes from a local Linux auth log."""

import argparse
import re
from collections import Counter
from pathlib import Path

FAILED = re.compile(r"Failed password for (?:invalid user )?\S+ from (\S+)")
ACCEPTED = re.compile(r"Accepted \S+ for (?:invalid user )?\S+ from (\S+)")


def analyze(lines):
    """Return event totals and per-source counters for recognized SSH lines."""
    outcomes = Counter()
    sources = {"failed": Counter(), "accepted": Counter()}
    for line in lines:
        for outcome, pattern in (("failed", FAILED), ("accepted", ACCEPTED)):
            match = pattern.search(line)
            if match:
                outcomes[outcome] += 1
                sources[outcome][match.group(1)] += 1
                break
    return outcomes, sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logfile", type=Path, help="path to an authorized auth.log/secure copy")
    args = parser.parse_args()
    if not args.logfile.is_file():
        parser.error(f"not a readable file: {args.logfile}")
    with args.logfile.open(encoding="utf-8", errors="replace") as handle:
        outcomes, sources = analyze(handle)
    total = sum(outcomes.values())
    print(f"Authentication events: {total}")
    print(f"Failed SSH logins: {outcomes['failed']}")
    print(f"Successful SSH logins: {outcomes['accepted']}")
    print("Failed attempts by source:")
    for address, count in sorted(sources["failed"].items(), key=lambda item: (-item[1], item[0])):
        print(f"  {address}: {count}")


if __name__ == "__main__":
    main()
