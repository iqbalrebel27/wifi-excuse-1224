#!/usr/bin/env python3
"""Cards on Thursdays: one-line router excuse, <=160 chars.

The router keeps every dropped call in the attic. Yours fits right
in. They play cards on Thursdays.

Round-3 revision: rounds 1 and 2 both ran the same formula --
greeting, owner offends router, emotional retaliation, tag, exact
timestamp, named person -- and ranked 83/1667 and 124/1827. This
one bans that formula entirely: no greeting, no timestamp, no
name, no feelings. Just a flat confession and a small society of
dropped calls that is still meeting every Thursday.
"""

import os

TEXT = (
    "i keep the dropped calls in the attic. yours fits right in. "
    "cards on thursdays"
)


def output_paths():
    paths = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    return paths


def main():
    seen = set()
    for path in output_paths():
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
