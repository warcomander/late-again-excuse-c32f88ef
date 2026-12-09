#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — write the excuse to entry.txt.

The excuse, in a single breath: the speaker answered to a stranger's
name at the coffee bar, kept nodding, and walked out with a latte and
a loyalty card — the morning gone to a small social lie nobody can
back out of. The excuse itself is one sentence of 121 characters,
so it fits the gate with room to spare. It is written exactly as-is, one line, no trailing
newline, so the bytes are identical on every run.

The script is deliberately boring: it checks the line against the
competition's gate (1 to 139 characters, one line, not blank), creates
the output folder, and writes the file. It reads nothing, calls no
network, rolls no dice, and needs only the Python standard library.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 the barista called a name that wasn't mine, "
    "I answered anyway, and now I own a latte and a loyalty card."
)

MIN_CHARS = 1
MAX_CHARS = 139


def pick_output_dir(argv):
    """Where entry.txt goes: --out-dir wins, then env, then /output."""
    if "--out-dir" in argv:
        slot = argv.index("--out-dir")
        if slot + 1 < len(argv):
            return argv[slot + 1]
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main(argv):
    line = EXCUSE
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        print(f"entry is {len(line)} characters, allowed {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not line.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry spans more than one line", file=sys.stderr)
        return 1
    folder = Path(pick_output_dir(argv))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    # Read it back: the grader keeps only what the file actually holds,
    # so a write that silently landed wrong must fail loudly here.
    if target.read_text(encoding="utf-8") != line:
        print("entry.txt does not match the approved line", file=sys.stderr)
        return 1
    print(f"saved {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
