#!/usr/bin/env python3
"""Friday 5 PM Hotfix: write the sharpest one-line commit message.

The program writes exactly one line to /output/entry.txt: the git commit
subject for a Friday 5 PM production hotfix. The line names what broke
(the Friday 5 PM deploy took checkout down) and that it is fixed
(it was reverted), in as few hard words as possible.
"""

import os

LINE = "5 PM Friday deploy broke checkout; reverted"


def check_line(line: str) -> None:
    """Enforce the gate: 1-100 characters, not only whitespace."""
    if not line.strip() or len(line) > 100:
        raise ValueError("commit line must be 1-100 non-blank characters")


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
