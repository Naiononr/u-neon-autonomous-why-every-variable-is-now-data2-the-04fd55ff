#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line -- the funniest explanation an AI agent could give
for renaming every variable in a codebase to data2 -- to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = (
    "Every variable is now data2. "
    "The linter reports zero naming violations, "
    "which I consider a perfect score."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
