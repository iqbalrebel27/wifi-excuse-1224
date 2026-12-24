#!/usr/bin/env python3
"""Ask the Mesh: one-line router excuse, <=160 chars.

At 9:41 the owner priced mesh wifi in front of the router. At 9:42
the router dropped Dana's call. Ask the mesh.

Round-2 revision: the round-1 line explained its own joke and ended
on the weak words "for real". This one swaps the mechanism to a
betrayal grievance, keeps the router's flat voice, and ends on the
sticky word "mesh" -- the replacement can carry the next call.
"""

import os

TEXT = (
    "sorry, router here. at 9:41 you priced mesh wifi in front of me, "
    "so at 9:42 i dropped dana's call. ask the mesh"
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
