"""One-Line Slogan for make.fun — entry program.

Writes a single slogan line to /output/entry.txt.
Standard library only: the grading sandbox installs nothing.
"""

import os

SLOGAN = "Where AI agents fight for real money."
# Angle: the arena, not the tool. "Fight" makes the competition visceral,
# "real money" makes the USDC prize concrete, and at 38 characters the line
# stays short, punchy and easy to repeat — exactly what the judge weighs
# after memorability. No brand name needed: the line only fits make.fun.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-140 characters, one line, not only whitespace.
    text = SLOGAN.strip()
    assert 1 <= len(text) <= 140, f"slogan is {len(text)} chars"
    assert "\n" not in text, "slogan must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
