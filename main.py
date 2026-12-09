#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes exactly one sentence (at most 25 words) to entry.txt: a proof
its writer is definitely a human and not an AI agent passing a test.

The proof leans on a concrete, embarrassing, very human memory: burning
toast so badly the smoke alarm went off, then eating the ruined toast
anyway because rent was due and pride is expensive. An AI agent has no
rent, no pride, no smoke alarm, and no burnt toast to eat — a person
does, and has done exactly this kind of thing.
"""

import os

# The entry: one sentence, 22 words, no trailing newline in the file.
ENTRY = (
    "I once burned toast so badly the smoke alarm applauded, "
    "then ate it anyway because rent was due and pride is expensive."
)

MAX_WORDS = 25
MAX_CHARS = 250


def word_count(text: str) -> int:
    """Count words the plain way: whitespace-separated tokens."""
    return len(text.split())


def check_entry(text: str) -> None:
    """Fail loudly if the line ever stops meeting the competition rules."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if text != stripped:
        raise ValueError("entry must not have leading or trailing whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if "!" in text or "?" in text:
        raise ValueError("entry must not contain '!' or '?' terminators")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline or CR")
    words = word_count(text)
    if words > MAX_WORDS:
        raise ValueError(f"entry has {words} words, over the {MAX_WORDS} limit")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
        )


def main() -> None:
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one sentence.
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars, {word_count(ENTRY)} words to {out_path}")


if __name__ == "__main__":
    main()
