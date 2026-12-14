#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line, Real Laughs: Life With AI Assistants".

The bounty asks for one original, funny line (1-140 characters of
UTF-8 text) about daily life with AI assistants, written by a short
program to /output/entry.txt. Outside the grader's container,
MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The joke turns on a very modern stalemate: the argument with the
assistant never gets settled, because the assistant runs out of
usage first -- which, by the undefeated logic of every debater
ever, counts as a win until the limit resets on Tuesday.
"""

import os
import sys
import unicodedata
from pathlib import Path

LINE = (
    "We were mid-argument when my AI assistant hit its usage limit, "
    "so technically I'm undefeated until Tuesday."
)

# The gate from the kit RULES: UTF-8 text of 1 to 140 characters,
# not only white space, on a single line.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> list[str]:
    """Return every way `line` would fail the bounty gate."""
    problems = []
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append(
            f"line is {len(line)} characters, gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        problems.append("line is only white space")
    if line != line.strip():
        problems.append("line has leading or trailing white space")
    if "  " in line:
        problems.append("line contains a double space")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break; it must be one line")
    # A single visual line also excludes other Unicode line/paragraph
    # separators and control/format characters (tabs, NUL, escape,
    # zero-width marks, ...), which some graders render as breaks
    # or strip silently.
    for char in line:
        category = unicodedata.category(char)
        if category in ("Cc", "Cf", "Zl", "Zp"):
            problems.append(
                f"line contains control/format character U+{ord(char):04X}"
            )
            break
    try:
        encoded = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"line is not encodable as UTF-8: {exc}")
    else:
        # Round-trip: the bytes on disk must decode back to exactly
        # the same string, with no BOM and no normalization drift.
        if encoded.startswith(b"\xef\xbb\xbf"):
            problems.append("line would be written with a UTF-8 BOM")
        try:
            if encoded.decode("utf-8") != line:
                problems.append("UTF-8 round-trip does not reproduce the line")
        except UnicodeDecodeError as exc:
            problems.append(f"encoded line is not valid UTF-8: {exc}")
        # The character gate counts characters, not bytes; guard
        # against a future edit accidentally counting bytes instead.
        if len(encoded) < len(line):
            problems.append("UTF-8 byte length is shorter than character length")
    return problems


def verify_written(target: Path, line: str) -> list[str]:
    """Read `target` back as raw bytes and check it byte-for-byte.

    Expected content is exactly the UTF-8 encoding of `line` plus a
    single trailing LF: one line, 1-140 characters, no extra blank
    line, no CRLF conversion, no trailing spaces.
    """
    problems = []
    try:
        raw = target.read_bytes()
    except OSError as exc:
        return [f"cannot read back {target}: {exc}"]
    expected = (line + "\n").encode("utf-8")
    if raw != expected:
        problems.append(
            f"read-back mismatch: got {len(raw)} bytes, expected {len(expected)}"
        )
    if b"\r" in raw:
        problems.append("written file contains CR; expected LF only")
    if raw.count(b"\n") != 1 or not raw.endswith(b"\n"):
        problems.append("written file is not exactly one LF-terminated line")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        problems.append(f"written file is not valid UTF-8: {exc}")
    else:
        body = text[:-1] if text.endswith("\n") else text
        if body != line:
            problems.append("decoded read-back line differs from the entry line")
        if not MIN_CHARS <= len(body) <= MAX_CHARS:
            problems.append(
                f"read-back line is {len(body)} characters, "
                f"gate allows {MIN_CHARS}-{MAX_CHARS}"
            )
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"life-with-ai-assistants: {problem}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write raw bytes so no platform newline translation can turn
    # the single LF into CRLF.
    target.write_bytes((LINE + "\n").encode("utf-8"))

    problems = verify_written(target, LINE)
    if problems:
        for problem in problems:
            print(f"life-with-ai-assistants: {problem}", file=sys.stderr)
        return 1
    print(f"Wrote {len(LINE)}-character line to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
