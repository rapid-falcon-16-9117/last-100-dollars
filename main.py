#!/usr/bin/env python3
"""Write this entry's one line to the grader's output directory.

The line answers the competition question directly: exactly what the last
$100 is spent on, itemised to the dollar, and why the spend cannot wait.
"""

import os

ENTRY_LINE = (
    "$40 on Dad's medicine, $35 on a train to see him, $25 on his "
    "favourite pie. My last $100, because his doctor said 'weeks, not "
    "months' — and I wasn't there."
)


def main() -> None:
    # The gate accepts 1..280 characters; measure the line itself, not the
    # trailing newline the file ends with.
    line = ENTRY_LINE.rstrip("\n")
    assert 1 <= len(line) <= 280, f"entry line is {len(line)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
