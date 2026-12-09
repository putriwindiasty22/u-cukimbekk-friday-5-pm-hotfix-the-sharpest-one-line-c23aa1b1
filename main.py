#!/usr/bin/env python3
"""Write the Friday 5 PM hotfix commit message to /output/entry.txt."""

import os

ENTRY = "Fix 5 PM deploy before Friday becomes Monday"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters,
# not only whitespace, and a single line. Fail loudly rather than
# silently writing an invalid entry.
assert 1 <= len(ENTRY) <= 100, f"entry is {len(ENTRY)} chars, must be 1-100"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
