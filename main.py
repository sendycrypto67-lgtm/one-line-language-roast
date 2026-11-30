#!/usr/bin/env python3
"""Entry generator for the make.fun bounty "One-Line Language Roast".

What this script does, in one sentence: it takes the single sharpest
programming-language roast we could write and saves it, byte for byte,
into a plain text file that the bounty runner can read and score.

There is no network access here, no third-party package, and no
randomness. Running the script twice produces the exact same file, so
the result is easy to check and impossible to dispute.

Why Kotlin: its headline promise is the end of the NullPointerException,
and `lateinit` is the escape hatch every Kotlin developer recognises —
the same null, back on the job in disguise. The joke only works because
the observation is true, which is exactly what the bounty rewards.
"""

from __future__ import annotations

import os
import sys

# The roast itself. One line, one joke, no trailing newline on purpose:
# the bounty counts the line exactly as written, so every character
# below, including the colon and the final full stop, matters.
ROAST = (
    "Kotlin killed the NullPointerException, then invented lateinit: "
    "the same null, now in a trench coat with a fake mustache."
)

# Bounty rules for a valid entry line: at least one character, at most
# one hundred and sixty, and never a trailing newline. The byte count
# is checked too, because the file must land at exactly 121 bytes.
MIN_LENGTH = 1
MAX_LENGTH = 160
EXPECTED_BYTES = 121

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def _check_roast(text: str) -> None:
    """Reject any roast that would break the bounty's length rules."""
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"roast must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {length}"
        )
    if text.endswith("\n"):
        raise ValueError("roast must not end with a newline")


def _output_path() -> str:
    """Resolve where entry.txt should land, honouring the env override."""
    directory = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(directory, ENTRY_FILENAME)


def _write_and_confirm(path: str, text: str) -> int:
    """Write the roast and read it back to prove nothing changed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != text.encode("utf-8"):
        raise AssertionError("entry.txt does not match the roast exactly")
    if len(raw) != EXPECTED_BYTES:
        raise AssertionError(
            f"entry.txt should be {EXPECTED_BYTES} bytes, got {len(raw)}"
        )
    return len(raw)


def run() -> int:
    """Validate the roast, save it, and report how many bytes landed."""
    _check_roast(ROAST)
    path = _output_path()
    byte_count = _write_and_confirm(path, ROAST)
    print(f"Wrote {byte_count} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
