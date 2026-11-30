#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse a human gives
for missing a deadline. Deterministic, no network, no input.
"""

import os

LINE = (
    "My phone autocorrected 'final report' to 'final pizza' — "
    "the client now has twelve pepperonis and no report."
)

# The gate the sealed scorer enforces: /output/entry.txt must be UTF-8
# text of 1 to 120 characters, not only white space. Fail loudly here
# rather than shipping a file the judge never sees.
assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry line violates the gate"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip verification: read it back and re-check the gate.
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "round-trip mismatch"
    assert 1 <= len(back) <= 120 and back.strip(), "round-trip violates gate"


if __name__ == "__main__":
    main()
