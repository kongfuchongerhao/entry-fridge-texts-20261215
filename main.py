"""The Fridge Texts at 3AM: one text from the fridge to its owner.

Voice: dry, slightly needy, oddly observant. The fridge has watched
the 3am visits, knows they are never really about hunger, and has
kept one witness: the spinach nobody ever eats.
"""

import os
from pathlib import Path

LINE = (
    "u up? you only visit at 3am for cheese and closure. "
    "the spinach saw everything. so did i."
)

MAX_CHARS = 160  # gate: entry.txt must be 1..160 characters


def check(line: str) -> str:
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1..{MAX_CHARS}")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"wrote {target} ({len(line)} chars, {len(line.encode())} bytes)")


if __name__ == "__main__":
    main()
