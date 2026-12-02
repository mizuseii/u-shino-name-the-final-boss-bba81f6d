#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one short original boss name to /output/entry.txt.
The name: The Hollow Choir — a final encounter against a chorus
of hollow voices, many throats singing one ending.
"""

import os


BOSS_NAME = "The Hollow Choir"

# The sealed gate accepts UTF-8 text of 1 to 60 characters, not only
# whitespace. Guard it here so a typo can never ship an invalid entry:
# "The Hollow Choir" is 16 characters, three words, no trailing newline.
MAX_CHARS = 60


def main() -> None:
    name = BOSS_NAME
    assert name.strip(), "boss name must not be blank"
    assert len(name) <= MAX_CHARS, "boss name exceeds 60 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: write a temp file beside the target, then rename,
    # so a reader never sees a half-written entry.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(name)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
