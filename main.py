"""Placard from 3026 — a museum label for a 2026 TV remote control.

Written for make.fun's "Placard from 3026: Explain a 2026 Household
Object to Future Archaeologists" bounty. The program holds one line of
museum-placard copy — how people in the year 3026 might describe the
humble remote control — and can either print it for a quick look
(--check) or write it verbatim to entry.txt for the competition.
No third-party packages are used; the standard library is enough.

Usage:
    python3 main.py --check        # validate and print the line
    python3 main.py                # write entry.txt into $MAKEFUN_OUTPUT_DIR
"""

import os
import sys

# The placard copy itself. One line, no trailing newline in the file.
PLACARD = (
    "This is a remote control, a sacred wand humans pointed at a glowing "
    "box while shouting, and somehow it still never worked when they "
    "needed it most."
)

MAX_LENGTH = 200


def problems_with(line):
    """Return a list of every rule the line breaks (empty means it passes)."""
    found = []
    if not line.strip():
        found.append("line is blank")
    if line != line.strip():
        found.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        found.append("line spans more than one line")
    if len(line) > MAX_LENGTH:
        found.append("line is longer than 200 characters")
    if "  " in line:
        found.append("line contains a double space")
    if not line.endswith("."):
        found.append("line does not end with a full stop")
    return found


def check_line(line):
    """Print the outcome of validating `line`; exit non-zero on failure."""
    issues = problems_with(line)
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}", file=sys.stderr)
        return 1
    print("OK: placard line is valid")
    print(line)
    return 0


def output_path():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, or /output by default."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def write_entry():
    """Validate the placard, then write it byte-for-byte to entry.txt."""
    issues = problems_with(PLACARD)
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}", file=sys.stderr)
        return 1
    destination = output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(PLACARD)
    print(f"Wrote {destination}")
    return 0


def main(argv):
    if "--check" in argv[1:]:
        return check_line(PLACARD)
    return write_entry()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
