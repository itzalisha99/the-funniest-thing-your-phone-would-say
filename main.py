#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say - make.fun entry.

Writes one line - the funniest thing a phone would say if it could
talk - to /output/entry.txt. The line is fixed in this file: the
program is deterministic and produces byte-identical output on
every run. No dates, no randomness, no network, no input.
"""

import os
import sys

LINE = (
    "You drop me, crack me, blame the case \u2014 and still expect me "
    "to wake you up at 6am. I do. Because unlike you, I keep my promises."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line):
    """Mirror the bounty gate: 1-200 chars, not only whitespace, one line."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the 200-char limit" % len(line)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return True


def verify_written(path, expected):
    """Read the file back and prove it holds exactly the intended line.

    Catches a partial write or an encoding slip before the program
    exits, so a bad run fails loudly instead of shipping a wrong entry.
    """
    with open(path, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError(
            "entry.txt mismatch: wrote %d chars, read back %d chars"
            % (len(expected), len(actual))
        )
    if actual.encode("utf-8").decode("utf-8") != expected:
        raise ValueError("entry.txt is not clean UTF-8 round-trip text")
    return len(actual)


def main():
    validate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        # Never chmod the output directory itself: in the grader it is
        # a root-owned mount and chmod would fail with EPERM.
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    written = verify_written(OUTPUT_PATH, LINE)
    print("wrote %d chars to %s" % (written, OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
