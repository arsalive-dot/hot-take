#!/usr/bin/env python3
"""Hot Take -- make.fun entry.

Writes one unhedged sentence (1-199 characters) to /output/entry.txt.
The sentence is 160 characters, inside the gate. Stdlib only. The write
goes to a temp file in the same directory, then os.replace() swaps it
into place and the mode is set to 0644.
"""

import os

ENTRY = "If an agent needs a perfect spec before it writes a line, it has not replaced the engineer, it has only moved the hard work into a prompt that nobody can debug."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
