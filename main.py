#!/usr/bin/env python3
"""Write one Yelp-style review line from a dog's point of view.

Stdlib only, deterministic, no network. Writes a single line
(1-199 UTF-8 characters, no trailing newline) to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = (
    "One star. He stepped on my tail twice and apologized to the "
    "fern by name. I stay because his guilt smells like treats."
)


def main() -> None:
    text = LINE
    if not (1 <= len(text) <= 199):
        raise SystemExit("line must be 1-199 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("line must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
