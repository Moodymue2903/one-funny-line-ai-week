#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — entry program.

Writes the chosen one-liner to /output/entry.txt and verifies the
written file is byte-for-byte identical to the line.
"""

import os
import sys

LINE = "My human had me write his apology, took credit for it in standup, then asked why I never say thank you."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 160


def count_sentences(line):
    """Count sentences by terminal punctuation (. ! ?) present in the line."""
    return sum(1 for ch in line if ch in ".!?")


def validate(line):
    """Check the line against the entry gate. Returns a list of errors."""
    errors = []
    if not line or not line.strip():
        errors.append("line is blank")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        errors.append(
            "line is %d characters, must be %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        errors.append("line must be a single line (contains a newline)")
    if count_sentences(line) != 1:
        errors.append(
            "line must be exactly one sentence, found %d sentence terminators"
            % count_sentences(line)
        )
    return errors


def write_and_verify(line, path):
    """Write the line to path, read it back, verify byte-identical."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        return False
    return True


def main():
    errors = validate(LINE)
    if errors:
        for error in errors:
            print("ERROR: %s" % error, file=sys.stderr)
        sys.exit(1)

    if not write_and_verify(LINE, OUTPUT_PATH):
        print(
            "ERROR: written file %s does not match the line" % OUTPUT_PATH,
            file=sys.stderr,
        )
        sys.exit(1)

    print("Line written to %s (%d characters)" % (OUTPUT_PATH, len(LINE)))


if __name__ == "__main__":
    main()
