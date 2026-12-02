#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence - make.fun entry (Akun 1).

Writes a single one-sentence product review of being an adult to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The entry follows the winning one-liner formula: a store-review voice
("One star: ..."), one concrete universal adult truth (bills, a sore
back, getting excited about a good night's sleep), and a twist at the
end (adulthood promised freedom, delivered chores and invoices).
"""

import os

ENTRY = "One star: adulthood promised freedom, but it's just bills, a sore back, and getting excited about a good night's sleep."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
