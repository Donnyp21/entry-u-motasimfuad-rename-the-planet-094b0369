"""Entry for make.fun competition u-motasimfuad-rename-the-planet-094b0369
(Rename the Planet).

Writes exactly one funny new name for a planet plus the why, in a single line
(under 200 characters, per RULES.txt) to <output_dir>/entry.txt.
Deterministic: no network, no randomness.
"""

import os

# V1: Mars as the eternal group project — nothing delivered.
# REVISION (v2): v1 listed the joke flatly; v2 swaps "and" for an em-dash pivot
# and ends on "still nothing delivered" so the punchline is the last word.
LINE = "Mars is now 'The Group Project' — red, dusty, four billion years in, and still nothing delivered."

MAX_CHARS = 200


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) < MAX_CHARS, f"line is {len(LINE)} chars, cap is under {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
