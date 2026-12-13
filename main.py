#!/usr/bin/env python3
"""Write one unsendable line to the boss.

The trick is not saying "you steal credit" in the abstract. It is pinning
the theft to a file name, a slide number, and the exact phrase used to
launder the idea in front of everyone -- then landing on what changed
afterwards. Specifics are the receipt; the last clause is the sting.
"""

import os
from pathlib import Path

# One line, one exact moment: the renamed deck, slide 7, all-hands.
LINE = (
    "After you renamed my deck final_v9_REAL at 11:47pm and pitched "
    "my slide 7 in all-hands as your 'overnight breakthrough,' I "
    "stopped bringing ideas and started keeping timestamped receipts."
)


def main() -> None:
    # Self-check against the gate: 1-200 characters, not only whitespace.
    assert LINE.strip(), "line must not be blank"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE, "entry must be a single line"

    # The harness reads /output/entry.txt; fall back locally if unwritable.
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")

    print(LINE)
    print(f"({len(LINE)} characters, written to {out})")


if __name__ == "__main__":
    main()
