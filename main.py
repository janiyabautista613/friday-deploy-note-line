#!/usr/bin/env python3
"""Write the funniest single-sentence Friday 4:59 PM deploy note.

The program writes one PR description to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when that variable is set).
Standard library only.
"""

import os

LINE = (
    "Ships Friday at 4:59 PM, fixes the bug nobody has reported yet, "
    "and if prod goes down tonight my laptop is already closed and "
    "my phone is on Do Not Disturb."
)


def main() -> None:
    # The gate caps the text at 240 characters; refuse to write an
    # over-long line rather than ship an entry that cannot be judged.
    if not 1 <= len(LINE) <= 240:
        raise SystemExit(f"entry is {len(LINE)} characters, must be 1-240")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
