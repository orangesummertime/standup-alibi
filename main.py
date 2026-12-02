#!/usr/bin/env python3
"""Standup Alibi Sprint — a one-line excuse for missing the morning standup.

Writes exactly one line of text to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``). The line is a
single sentence, 1-180 characters, with no trailing newline, so it can be
read aloud in one breath at the morning standup.
"""

import os

LINE = "My smart lock updated overnight, decided my fingerprint was a stranger, and refused to let me out until it finished its own morning standup."

MAX_LENGTH = 180
MIN_LENGTH = 1


def validate(line: str) -> None:
    """Validate the entry line; raise ValueError on any violation."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with a period")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    line.encode("utf-8")  # raises UnicodeEncodeError on invalid characters


def main() -> None:
    os.umask(0o022)
    validate(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    os.chmod(out_path, 0o644)

    # Read back and re-check: the file on disk must be exactly the line.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("written entry does not match LINE")
    validate(written)


if __name__ == "__main__":
    main()
