#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm — make.fun entry.

Writes one half-asleep excuse line to entry.txt.
"""

import os
from pathlib import Path

LINE = "Sorry, my phone was across the room. I sleepwalked, snoozed it 3 times at 6:10, left a Post-it: 'nice try.' I don't own Post-its."


def main() -> None:
    assert LINE.strip(), "LINE must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 140, f"LINE must be 1-140 chars, got {len(LINE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
