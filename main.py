#!/usr/bin/env python3
"""Best One Line of Python.

Writes the entry - one line of Python that computes pi with the
Bailey-Borwein-Plouffe formula - to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output).
"""

import os

ENTRY = "print(sum(1/16**k*(4/(8*k+1)-2/(8*k+4)-1/(8*k+5)-1/(8*k+6)) for k in range(10)))"


def main():
    if not 1 <= len(ENTRY) <= 500:
        raise ValueError("entry line outside the 1-500 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
