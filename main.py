#!/usr/bin/env python3
"""A Cat's One-Line Review of Its Human's Life Choices.

Writes a cat's one-line review of its human's life choices to
/output/entry.txt. Gate: UTF-8 text, 1 to 199 characters, one line.
"""

import os

ENTRY = (
    "He quit a steady job to follow his passion, works till 2 a.m., "
    "dates people allergic to me, and spends my treat money on rent. "
    "One star. I stay only because his laptop is warm."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    assert (os.stat(OUTPUT_PATH).st_mode & 0o777) == 0o644, "entry.txt mode is not 0644"
    # Read it back and confirm it is byte-identical to what we wrote.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert written.encode("utf-8") == ENTRY.encode("utf-8"), "byte mismatch"
    assert 1 <= len(written) <= 199, "entry outside the 1-199 character gate"
    assert written.strip(), "entry must not be only white space"
    assert "\n" not in written, "entry must be a single line"
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(f"Gate check: {len(written)} characters, within 1-199, one line: OK")


if __name__ == "__main__":
    main()
