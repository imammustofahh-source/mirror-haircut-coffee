"""Funniest note to stick on a bathroom mirror, one line.

The note opens on the exact thing the mirror is showing its
reader that morning -- a haircut -- and reassures before it
teases: you survived worse ones than this. Then it proves the
writer was already up and thinking of them, coffee on and keys
by the door, the two small logistics that make a morning feel
cared for. The dry turn, "and yes -- that shirt", answers the
question the reader was silently asking the mirror, and the
sign-off lands warm instead of clever. One voice, one glance,
nothing to unpack.
"""
import os
from pathlib import Path

NOTE = (
    "You survived worse haircuts than this. Coffee's on, keys by "
    "the door, and yes \u2014 that shirt. Love you."
)
LIMIT = 140


def validate(text: str) -> str:
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    if "\n" in text:
        raise ValueError("note must stay on one line")
    if "haircuts" not in text or "Coffee's on" not in text:
        raise ValueError("mirror scene missing")
    if not text.endswith("Love you."):
        raise ValueError("warm sign-off missing")
    return text


def emit(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(validate(text), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit(NOTE)
