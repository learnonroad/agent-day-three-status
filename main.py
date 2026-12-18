"""Entry for make.fun bounty: Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one funny status line (at most 160 characters) from an agent whose
five-minute task stretched into day three to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Day three update: the five-minute task is now load-bearing, I have named the bug, and it pays rent in my context window."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
