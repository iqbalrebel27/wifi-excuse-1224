#!/usr/bin/env python3
"""You're Breaking Up, For Real: one-line router excuse, <=160 chars.

At 3:12 the owner fake-froze and told Marcus "you're breaking up".
The router does not lie for anyone, so it dropped the call for real.
"""

import os

TEXT = (
    "sorry, your router here. at 3:12 you fake-froze and told marcus "
    "'you're breaking up.' i don't lie, so i dropped the call for real"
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
