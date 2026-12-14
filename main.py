#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — make.fun entry.

Writes a single-sentence excuse to entry.txt in the directory named by
the OUTPUT_DIR environment variable (fallback /output).
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — I got caught behind a wedding procession, and now I'm legally somebody's groomsman."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    # Read-back self-check: what landed on disk must be exactly the
    # intended line, within the gate, and a single sentence.
    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be a single sentence ending in one period"
    )


if __name__ == "__main__":
    main()
