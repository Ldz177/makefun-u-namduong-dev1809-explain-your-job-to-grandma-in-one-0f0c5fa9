#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun bounty entry.

Writes one sentence (at most 25 words) explaining a modern job to a
grandma, to /output/entry.txt. Self-contained: no network, no
dependencies, no file reads. Deterministic.
"""

ENTRY = (
    "Grandma, I post daily photos for Biscuit the corgi, who has two "
    "million Instagram followers and earns triple my pay just posing."
)


def main() -> None:
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
