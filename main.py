"""Write the alarm clock's one-line excuse to <output>/entry.txt.

The single source of truth is entry.txt sitting next to this script. The
program is deterministic: it reads those bytes and writes the same text on
every run, with no timestamps, randomness, or environment-dependent content.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def get_line():
    """Return the excuse, trimming only a trailing newline from the source."""
    with open(os.path.join(HERE, "entry.txt"), "r", encoding="utf-8") as f:
        return f.read().strip("\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    line = get_line()
    # Honor the gate: 1-160 characters of non-whitespace UTF-8 text.
    assert line.strip(), "entry must not be empty or whitespace only"
    assert len(line) <= 160, "entry must be at most 160 characters"

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
