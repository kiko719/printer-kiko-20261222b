#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes exactly one line of English (<=160 chars), in the printer's own
first-person voice, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only.
"""
import os
import sys

LINE = (
    "I ate page 17 of your thesis at 11:59 p.m. because you shook my "
    "toner cartridge like a maraca all semester and tonight I finally shook back."
)
MAX_CHARS = 160


def main() -> int:
    if len(LINE) > MAX_CHARS:
        print(f"line too long: {len(LINE)} > {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be exactly one line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line must not have leading/trailing whitespace", file=sys.stderr)
        return 1
    if LINE[:1] in ('"', "'") and LINE[-1:] == LINE[:1]:
        print("line must not be wrapped in quotation marks", file=sys.stderr)
        return 1
    if not LINE.startswith("I "):
        print("line must be in the printer's first-person voice", file=sys.stderr)
        return 1
    if not LINE.isascii() or not LINE.isprintable():
        print("line must be printable ASCII English", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
