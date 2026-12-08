#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt.

Deterministic: the same fixed line is written on every run.
"""

from pathlib import Path

LINE = "Start small today: one honest step, taken kindly, is enough to begin again."
# One sentence, plain words, actionable today: no journey/chapter cliche,
# just the smallest honest step, taken kindly.

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
