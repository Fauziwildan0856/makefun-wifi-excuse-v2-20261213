#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse entry for the make.fun bounty.

The entry is spoken in the router's own voice: its admin panel ranks
the printer above the user, so it dropped the user mid-call to let
the printer finally print a long-obsolete boarding pass.
"""

import os
from pathlib import Path

ENTRY = (
    "In my admin panel, the printer outranks you 4th to 11th, so I "
    "dropped you mid-call to let it finally print the boarding pass "
    "for the flight you missed in 2023."
)

MAX_CHARS = 200


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the entry text"
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    assert all(ord(ch) >= 32 and ord(ch) != 127 for ch in written), (
        "entry must contain no control characters"
    )
    assert written.encode("utf-8").decode("utf-8") == written, (
        "entry must round-trip as UTF-8"
    )
    assert written == written.strip(), "entry must have no edge whitespace"
    assert 1 <= len(written) <= MAX_CHARS, "entry must be 1-200 characters"

    print(f"entry.txt written: {len(written)} characters")


if __name__ == "__main__":
    main()
