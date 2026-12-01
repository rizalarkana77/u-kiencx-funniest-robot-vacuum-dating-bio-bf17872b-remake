#!/usr/bin/env python3
"""Robot vacuum dating bio — remake entry.

Emits the one-line bio to entry.txt in the harness output directory
(MAKEFUN_OUTPUT_DIR, falling back to /output).
"""

import os
from pathlib import Path

PROFILE_LINE = "I get stuck under your couch and come back anyway — that's not a glitch, that's commitment."


def emit() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PROFILE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
