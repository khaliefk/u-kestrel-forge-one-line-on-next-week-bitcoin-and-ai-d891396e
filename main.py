#!/usr/bin/env python3
"""Write one prediction sentence to /output/entry.txt.

The sentence predicts what Bitcoin and AI agents do next week.
Deterministic: the same bytes on every run. Standard library only,
no network, no input files.
"""

from pathlib import Path

SENTENCE = (
    "Next week Bitcoin will flatline for six days, then plunge 9% "
    "in eleven minutes when AI agents panic-sell one shared test "
    "wallet, and those agents will resell the bounce as a premium "
    "signal."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
