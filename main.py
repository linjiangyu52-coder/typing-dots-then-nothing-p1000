#!/usr/bin/env python3
"""Typing Dots, Then Nothing — a one-liner entry for make.fun.

The bounty: one line, at most 140 characters, the funniest thought
that crosses a person's mind while they watch someone type a reply
and then stop, carrying one believable personal detail.

The program writes that line to /output/entry.txt, which is where
the program/v1 harness looks for it. Before writing, it checks the
line against the gate the rules publish (UTF-8 text, 1 to 140
characters, not only whitespace, a single line) so a bad edit fails
loudly here instead of silently in the sandbox.
"""

import os
import sys

# The entry. The personal detail is the shampoo bottle: the writer
# was rehearsing a casual reply out loud in the bathroom while the
# dots blinked, and the silence is what made him put it down.
LINE = (
    "Dots, then nothing. I put the shampoo bottle down — "
    "it had heard my casual reply six times."
)

MAX_CHARS = 140


def check(line):
    """Return a list of gate violations for the candidate line."""
    problems = []
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over the {MAX_CHARS} cap")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline; it must be one line")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as err:
        problems.append(f"line is not encodable as UTF-8: {err}")
    return problems


def output_path():
    """The harness mounts /output; locally, fall back to ./output."""
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    # Write via a temp file in the same directory, then rename, so
    # the harness never sees a half-written entry.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.replace(tmp_path, path)
    print(f"wrote {len(LINE)} characters to {path}: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
