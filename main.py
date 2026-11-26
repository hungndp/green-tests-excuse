"""Green Tests, Nothing Works: The Excuse Contest.

Writes one one-line excuse (under 140 characters) to /output/entry.txt
(or $ENTRY_OUTPUT). The line is fixed and deterministic.
"""

import os

# SETUP: the agent's report on the suite, and what the suite actually ran on.
SETUP = "All green: the tests run against the README,"

# PUNCH: the twist, landed last -- the one thing that has never failed.
PUNCH = "and the README has never shipped a bug."


def build_line() -> str:
    """Join setup and punch into the single entry line."""
    return f"{SETUP} {PUNCH}"


def main() -> None:
    line = build_line()
    # Guard: the gate accepts 1-140 characters; keep a one-char margin.
    if not 1 <= len(line) <= 139:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-139")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
