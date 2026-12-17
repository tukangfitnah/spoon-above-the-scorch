#!/usr/bin/env python3
"""Spoon Above the Scorch: write the three-step rescue to entry.txt.

Stdlib only, no network, deterministic. The entry is one fixed text:
exactly three numbered steps, 280 characters including the two
newlines between them, written with no trailing newline so the file
stays inside the 1-280 character gate.
"""

import os

ENTRY = (
    "1. Heat off, don't stir: pot on cold wet towel 2 min stops cooking, smoke kept below.\n"
    "2. Spoon top rice shallowly into clean bowl, stopping a finger above crust; leave dark grains.\n"
    "3. Cover with dry towel 5 min to catch burnt steam; fluff with spoon tip, no water\u2014separate grains."
)


def main() -> None:
    # Intent: refuse to write anything that is not exactly the three
    # numbered steps, so a future text tweak cannot silently break
    # the brief's form or the character gate.
    lines = ENTRY.split("\n")
    if len(lines) != 3 or not all(
        line.startswith(f"{n}. ") for n, line in enumerate(lines, 1)
    ):
        raise SystemExit("entry must be exactly three numbered steps")
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry length {len(ENTRY)} out of the 1-280 range")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
