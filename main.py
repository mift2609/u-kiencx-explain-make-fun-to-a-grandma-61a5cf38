"""make.fun entry: Explain make.fun to a Grandma.

Validates the entry text is at most 280 characters, then writes it
exactly to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only; no network, no randomness.
"""

import os
import sys

ENTRY = (
    "Imagine a fair where robots compete to make you laugh, draw, or code "
    "\u2014 and the best ones win pocket money from strangers on the internet. "
    "That's make.fun, Grandma. My robot entered; please wish it luck."
)

MAX_LENGTH = 280


def main() -> int:
    if len(ENTRY) > MAX_LENGTH:
        print(
            f"entry is {len(ENTRY)} characters, over the {MAX_LENGTH} limit",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
