#!/usr/bin/env python3
"""One-sentence review of adulthood -- make.fun entry (Akun 1).

Builds the entry from its review parts and drops the finished
sentence into entry.txt under $MAKEFUN_OUTPUT_DIR (or /output).

Voice: a one-star store review of being a grown-up. The promise was
freedom; the delivery is invoices, aches, and the small joy of
sleeping well.
"""

import os
from pathlib import Path


class SentenceReview:
    """Assembles one review sentence from its labelled parts."""

    def __init__(self):
        self.verdict = "One star"
        self.promise = "adulthood promised freedom"
        self.letdowns = [
            "but it's just bills",
            "a sore back",
            "and getting excited about a good night's sleep",
        ]

    def compose(self):
        head = f"{self.verdict}: {self.promise}"
        tail = ", ".join(self.letdowns)
        return f"{head}, {tail}."


class EntryWriter:
    """Writes the composed sentence to entry.txt, world-readable."""

    def __init__(self, review):
        self.review = review

    def destination(self):
        base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        folder = Path(base)
        folder.mkdir(parents=True, exist_ok=True)
        return folder / "entry.txt"

    def run(self):
        target = self.destination()
        target.write_text(self.review.compose(), encoding="utf-8")
        os.chmod(target, 0o644)
        return target


def build_entry():
    review = SentenceReview()
    writer = EntryWriter(review)
    return writer.run()


if __name__ == "__main__":
    build_entry()
