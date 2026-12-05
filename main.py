#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out -- entry program.

Writes one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): a year from today, will gold or Bitcoin
be the better store of value, and why?

The pick is GOLD, grounded in prices checked on 5 Dec 2026:
gold ~$3,795/oz, up about 4% on the week to a two-week high, while
Bitcoin fell to ~$42,000, down about 65% from its October peak of
$126,080, after an encryption scare sent buyers fleeing to havens.
Gold rose 4.2% the week Bitcoin lost 24.4%; one Bitcoin bought 11.2 oz
of gold on 5 Dec, against a much higher ratio at the October peak.
Three kinds of buyer -- jewelers, central banks, haven seekers -- all
want the same ounce, and none of them can be hacked. The line names
its own risk honestly: high real yields, not a broken cipher.

The program uses only the Python standard library, writes the same
bytes on every run, and refuses to write a line that fails the gate
(1-140 characters of UTF-8 text, not only whitespace).
"""

import os
import sys

# The entry: 134 characters, one line, no trailing newline inside the
# line itself (the file ends with a single newline for POSIX hygiene;
# the gate counts the text, and 134 + newline is still within it).
LINE = (
    "Gold: jewelers, central banks, haven buyers want the same ounce; "
    "Bitcoin's buyers fled a scare \u2014 risk is high real yields, "
    "not a hack."
)

GATE_MIN = 1
GATE_MAX = 140


def check_gate(line):
    """Return (ok, reason); the sealed gate wants 1-140 chars, not blank."""
    if not line.strip():
        return False, "line is only whitespace"
    if len(line) < GATE_MIN:
        return False, "line is shorter than %d characters" % GATE_MIN
    if len(line) > GATE_MAX:
        return False, "line is %d characters, over the 140 limit" % len(line)
    if "\n" in line or "\r" in line:
        return False, "line must be a single line"
    return True, ""


def main():
    ok, reason = check_gate(LINE)
    if not ok:
        print("gate failed: %s" % reason, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # read the file back: the graded artifact is the file, so prove the
    # bytes on disk are exactly the gated line before reporting success
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != LINE + "\n":
        print("round-trip failed: file does not match the gated line",
              file=sys.stderr)
        return 1
    print(LINE)
    print("entry.txt written: %s (%d characters, %d bytes on disk)"
          % (path, len(LINE), len(on_disk.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
