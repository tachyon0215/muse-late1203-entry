#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Late Line, Big Laugh": one excuse for being late.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Sorry I'm late — my alarm and I are in couples therapy, and this morning it chose silence."
TEXT = LINE + "\n"
MAX_CHARS = 140


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def excuse_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    return {
        "characters": len(body),
        "opens_with_apology": body.startswith("Sorry I'm late"),
        "names_the_alarm": "alarm" in body,
        "twist_is_silence": body.endswith("chose silence."),
    }


def main() -> None:
    validate(TEXT)
    profile = excuse_profile(TEXT)
    if not all(profile[key] for key in ("opens_with_apology", "names_the_alarm", "twist_is_silence")):
        raise ValueError("excuse lost its apology, its alarm, or its silent twist")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
