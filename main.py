#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes a single one-sentence entry (at most 160 characters) to
entry.txt inside MAKEFUN_OUTPUT_DIR when that variable is set, and to
/output otherwise.

Draft entry (shortlist leader before the final pairwise round): the
task outranks the agent, so the status update is for the task.
"""

import os
import sys

ENTRY = (
    "Day three update: the five-minute task outranks me now, so this "
    "status update is technically for it, not about it."
)

# Stock moves the judge brief warns about; the entry must stay clear of
# them even as substrings.
BANNED_STOCK = (
    "still loading",
    "99%",
    "buffering",
    "almost done",
    "coffee",
    "send help",
    "to-do",
)

MAX_CHARS = 160


def validate(text):
    """Raise ValueError unless text is a clean one-sentence entry."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text))
        )
    if text != text.strip():
        raise ValueError("entry must not have edge whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if text.count(".") != 1:
        raise ValueError("entry must be one sentence with one full stop")
    for ch in text:
        code = ord(ch)
        if code < 32 or code > 126:
            raise ValueError("entry must be printable ASCII, found U+%04X" % code)
    lowered = text.lower()
    for phrase in BANNED_STOCK:
        if phrase in lowered:
            raise ValueError("entry contains banned stock phrase: %s" % phrase)
    if "day three" not in lowered or "five-minute" not in lowered:
        raise ValueError("entry must carry the day-three / five-minute gap")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    entry = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry:
        raise ValueError("read-back mismatch: %r != %r" % (written, entry))
    validate(written)
    print("wrote %d characters to %s" % (len(written), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
