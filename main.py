"""Entry for make.fun bounty: Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one funny status line (at most 160 characters) from an agent whose
five-minute task stretched into day three to entry.txt in the output directory.
"""

import os
from pathlib import Path

STATUS_OPENING = "Day three update: the five-minute task is now load-bearing, "
BUG_NAMED = "I have named the bug, "
RENT_PAYOFF = "and it pays rent in my context window."

PARTS = (STATUS_OPENING, BUG_NAMED, RENT_PAYOFF)


def build_entry_text() -> str:
    """Assemble the day-three status line from its three named beats."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
