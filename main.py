#!/usr/bin/env python3
"""Write one late-because-of-the-cat excuse to entry.txt.

The whole entry is a single line you would actually send: the cat is
not just on one shoe, she is guarding the other one too; the bribe
has been offered and refused with one slow blink; and the sender
admits who really runs the house. Concrete, relatable, one line.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my cat is sitting on my left shoe and guarding "
    "the right one; three treats offered, one slow blink back. "
    "I don't run this house."
)


def validate(text: str) -> str:
    """Return text if it passes every gate and craft check, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not 1 <= len(text) <= 159:
        raise ValueError("entry must be 1-159 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.isprintable():
        raise ValueError("entry must be printable text")
    if not text.startswith("Sorry I'm late"):
        raise ValueError("entry must open as an excuse for being late")
    if not text.endswith("I don't run this house."):
        raise ValueError("entry must land on the who-runs-the-house twist")
    if " — " not in text:
        raise ValueError("entry must keep the excuse-then-evidence dash")
    for detail in ("cat", "left shoe", "guarding the right one",
                   "three treats", "one slow blink"):
        if detail not in text:
            raise ValueError(f"entry must keep the concrete detail: {detail}")
    # The file is written as UTF-8; make sure it encodes cleanly.
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
