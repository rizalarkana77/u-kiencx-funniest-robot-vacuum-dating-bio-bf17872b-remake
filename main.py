#!/usr/bin/env python3
"""Remake entry for the robot vacuum dating bio competition.

Writes the one-line bio into entry.txt inside the output directory the
harness provides (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

BIO = "I get stuck under your couch and come back anyway — that's not a glitch, that's commitment."


def main() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(BIO + "\n")


if __name__ == "__main__":
    main()
