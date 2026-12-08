"""A system prompt line for make.fun's "One Sentence That Fixes Coding
Agents" bounty.

The line targets the broken verification loop: a coding agent that
declares its work done without ever running the project's tests, so a
silent regression ships as finished work. The fix is a closed loop
stated as a direct instruction — run the full test suite before
saying done, and report what the run actually produced, or name
exactly what could not be verified. It is written to paste unchanged
into a system prompt or CLAUDE.md.

The wording "quote the result" is deliberate: it covers a passing run
and a failing run alike. The earlier draft said "paste the failing
output", which wrongly assumed the test run fails — when the tests
pass there is no failing output to paste, so the instruction was
imprecise. Quoting the result is the correct form either way.

Line (110 characters):
    Before you say done, run the full test suite and quote the
    result — or name exactly what you could not verify.

Usage:
    python3 main.py

Writes the line (plus a trailing newline) to the path in the
ENTRY_OUTPUT environment variable, or /output/entry.txt by default,
creating parent directories as needed. Standard library only, no
network access. The gate requires UTF-8 text of 1 to 200 characters,
not only white space.
"""

import os
import sys

# The line: one system prompt instruction for AI coding agents that
# closes the broken verification loop — run the tests before
# declaring done, and state what could not be confirmed. "Quote the
# result" (not "paste the failing output") because it covers a
# passing run and a failing run alike: when the tests pass there is
# no failing output to paste.
LINE = (
    "Before you say done, run the full test suite "
    "and quote the result "
    "— or name exactly what you could not verify."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 200


def validate_line(line: str) -> None:
    """Validate the line against the bounty gate.

    The line must be 1-200 characters and a single line. The gate
    measures the file, so the file (line + trailing newline) must
    fit the cap too, not just the line on its own.
    """
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not carry surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no newlines")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_LENGTH} limit"
        )
    # The gate measures the file, not the constant: the file carries
    # one trailing newline, so the whole file (line + newline) must
    # fit the cap too, not just the line on its own.
    if len(line) + 1 > MAX_LENGTH:
        raise ValueError(
            f"file would be {len(line) + 1} characters with its "
            f"trailing newline, over the {MAX_LENGTH} limit"
        )


def main() -> int:
    validate_line(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back what was written: the gate judges the file, not the
    # constant, so a stray encoding or newline slip must fail loudly
    # here instead of silently shipping a different line.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("written file does not match the line exactly")
    # The gate caps the file at 200 characters: assert it on what was
    # actually written, trailing newline included, not just on the
    # constant that was validated before the write.
    if not 1 <= len(written) <= MAX_LENGTH:
        raise ValueError(
            f"written file is {len(written)} characters, "
            f"outside the 1-{MAX_LENGTH} gate"
        )
    if len(written.splitlines()) != 1:
        raise ValueError(
            f"written file must contain exactly one line, "
            f"found {len(written.splitlines())}"
        )
    print(f"Wrote {len(LINE)}-character line to {output_path}")
    print(f"Line: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
