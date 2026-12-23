#!/usr/bin/env python3
"""Resolution Already Broke: writes one funny line to entry.txt.

The line confesses a New Year's resolution already broken and exactly
how it was broken, landing its twist on the final word: feedback.
It uses only the standard library, so it runs as-is in the grader sandbox.
"""

import os
from pathlib import Path

LINE = (
    "My resolution was to stop texting my ex; I broke it at 12:03 a.m. "
    "by sending 'new year, new me' — to my ex, for feedback."
)


def output_dir() -> Path:
    """Return the grader output directory, honouring its env overrides."""
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    assert 1 <= len(LINE) <= 160, "the entry line must fit the gate"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
