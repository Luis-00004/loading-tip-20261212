#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins.

Writes one second-person loading-screen tip to /output/entry.txt
(or argv[1] when given, for local testing). Stdlib only, deterministic.
"""
import os
import sys

LINE = "Tip: when folding a fitted sheet, skip the boss fight—ball it up, shut the closet, and claim the victory screen."


def validate(text: str) -> None:
    """Guard the kit gate: UTF-8 text, 1-160 chars, not whitespace-only,
    single sentence, at most 25 words, no newline/CR."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newline/CR")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be a single sentence with one terminator")
    text.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Read-back verification: bytes on disk must equal LINE exactly,
    # with no trailing newline added.
    with open(out, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("read-back mismatch: output differs from LINE")
    validate(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
